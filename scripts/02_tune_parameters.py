"""Step 2: Tune enhancement hyperparameters strictly on tuning_split.csv (never touching test_split.csv)."""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm

import config
from src.data_loader import load_grayscale_pair, load_split_manifest
from src.enhancement import (
    apply_clahe,
    gamma_correction,
    gaussian_filter,
    median_filter,
    pipeline_clahe_unsharp,
    pipeline_median_clahe_unsharp,
    pipeline_wiener_clahe,
    unsharp_masking,
    wiener_deblurring,
)
from src.metrics import evaluate_pair


def evaluate_config_on_pairs(pairs_cache, fn_callable):
    """Run one configuration across cached (condition, blur, sharp) tuning pairs."""
    psnrs, ssims, mses = [], [], []
    ll_ssims, ll_stds, ll_laps = [], [], []

    for cond, blur_g, sharp_g in pairs_cache:
        out = fn_callable(blur_g)
        m = evaluate_pair(sharp_g, out)
        psnrs.append(m["psnr"])
        ssims.append(m["ssim"])
        mses.append(m["mse"])
        if cond == "low_light":
            out_f = out.astype(np.float64)
            ll_ssims.append(m["ssim"])
            ll_stds.append(float(np.std(out_f)))
            ll_laps.append(float(np.var(cv2.Laplacian(out_f, cv2.CV_64F))))

    return {
        "psnr_mean": float(np.mean(psnrs)),
        "ssim_mean": float(np.mean(ssims)),
        "mse_mean": float(np.mean(mses)),
        "low_light_ssim_mean": float(np.mean(ll_ssims)),
        "low_light_std_mean": float(np.mean(ll_stds)),
        "low_light_lap_var_mean": float(np.mean(ll_laps)),
    }


def main():
    tuning_df = load_split_manifest(config.TUNING_MANIFEST_PATH)
    assert (tuning_df["split"] == "tuning").all(), "Only tuning split rows may be used here."
    print(f"Loaded {len(tuning_df)} tuning pairs (held-out test split is untouched).")

    pairs_cache = []
    for _, row in tqdm(tuning_df.iterrows(), total=len(tuning_df), desc="Loading tuning pairs"):
        bg, sg = load_grayscale_pair(Path(row["blur_path"]), Path(row["sharp_path"]))
        pairs_cache.append((row["condition"], bg, sg))

    records = []

    def record_sweep(method_key, param_dict, fn_callable):
        stats = evaluate_config_on_pairs(pairs_cache, fn_callable)
        records.append({"method": method_key, "params": json.dumps(param_dict), **stats})

    # 1. CLAHE sweep
    for clip in [1.5, 2.0, 2.5, 3.0]:
        for grid in [(4, 4), (8, 8)]:
            p = {"clip_limit": clip, "tile_grid_size": list(grid)}
            record_sweep("clahe", p, lambda img, c=clip, g=grid: apply_clahe(img, c, g))

    # 2. Gamma sweep (gamma < 1 only, tuned on low-light SSIM + character contrast/edge clarity)
    for g_val in [0.45, 0.55, 0.65, 0.75, 0.85]:
        p = {"gamma": g_val}
        record_sweep("gamma", p, lambda img, gv=g_val: gamma_correction(img, gv))

    # 3. Unsharp Masking sweep
    for sig in [0.8, 1.2, 1.8]:
        for amt in [0.6, 1.0, 1.4, 1.8]:
            p = {"sigma": sig, "amount": amt}
            record_sweep("unsharp", p, lambda img, s=sig, a=amt: unsharp_masking(img, s, a))

    # 4. Wiener Filtering sweep (Motion & Gaussian PSF)
    for length in [5, 9, 13, 17]:
        for K in [0.005, 0.01, 0.02, 0.05, 0.1]:
            p = {"blur_type": "motion", "length": length, "angle": 0.0, "sigma": 1.5, "K": K}
            record_sweep(
                "wiener",
                p,
                lambda img, l=length, k=K: wiener_deblurring(
                    img, blur_type="motion", length=l, angle=0.0, K=k
                ),
            )
    for sig in [1.0, 1.5, 2.0]:
        for K in [0.01, 0.03, 0.08]:
            p = {"blur_type": "gaussian", "length": 9, "angle": 0.0, "sigma": sig, "K": K}
            record_sweep(
                "wiener",
                p,
                lambda img, s=sig, k=K: wiener_deblurring(
                    img, blur_type="gaussian", sigma=s, K=k
                ),
            )

    # 5. Gaussian Filtering sweep
    for ksize, sig in [(3, 0.6), (3, 0.8), (3, 1.0), (5, 1.0)]:
        p = {"kernel_size": ksize, "sigma": sig}
        record_sweep("gaussian", p, lambda img, k=ksize, s=sig: gaussian_filter(img, k, s))

    # 6. Median Filtering sweep
    for ksize in [3, 5]:
        p = {"kernel_size": ksize}
        record_sweep("median", p, lambda img, k=ksize: median_filter(img, k))

    results_df = pd.DataFrame(records)

    # Select best single-method parameters:
    # - Gamma: Option (A) — maximize low-light SSIM (2x weight) + low-light contrast/edge clarity
    # - Other methods: SSIM + PSNR rank across full tuning_split
    locked = {}
    for m_key in ["clahe", "gamma", "unsharp", "wiener", "gaussian", "median"]:
        sub = results_df[results_df["method"] == m_key].copy()
        if m_key == "gamma":
            sub["score"] = (
                2.0 * sub["low_light_ssim_mean"].rank()
                + sub["low_light_std_mean"].rank()
                + sub["low_light_lap_var_mean"].rank()
            )
            print("\n=== Gamma Tuning Sweep (Option A: Low-Light SSIM + Character Contrast) ===")
            print(
                sub[
                    [
                        "params",
                        "low_light_ssim_mean",
                        "low_light_std_mean",
                        "low_light_lap_var_mean",
                        "ssim_mean",
                        "psnr_mean",
                        "score",
                    ]
                ]
                .sort_values("score", ascending=False)
                .round(4)
                .to_string(index=False)
            )
        else:
            sub["score"] = sub["ssim_mean"].rank() + sub["psnr_mean"].rank()

        best_row = sub.sort_values(["score", "ssim_mean"], ascending=False).iloc[0]
        best_params = json.loads(best_row["params"])
        if "tile_grid_size" in best_params:
            best_params["tile_grid_size"] = tuple(best_params["tile_grid_size"])
        locked[m_key] = best_params

    # 7. Hybrid Pipelines tuned around best single-stage components
    best_clahe = locked["clahe"]
    best_wiener = locked["wiener"]
    for amt in [0.6, 1.0, 1.4]:
        for sig in [1.0, 1.2, 1.6]:
            p = {
                "clip_limit": best_clahe["clip_limit"],
                "tile_grid_size": list(best_clahe["tile_grid_size"]),
                "sigma": sig,
                "amount": amt,
            }
            record_sweep(
                "clahe_unsharp",
                p,
                lambda img, cfg=p: pipeline_clahe_unsharp(
                    img,
                    clip_limit=cfg["clip_limit"],
                    tile_grid_size=tuple(cfg["tile_grid_size"]),
                    sigma=cfg["sigma"],
                    amount=cfg["amount"],
                ),
            )
            p_med = {"median_kernel": 3, **p}
            record_sweep(
                "median_clahe_unsharp",
                p_med,
                lambda img, cfg=p_med: pipeline_median_clahe_unsharp(
                    img,
                    median_kernel=cfg["median_kernel"],
                    clip_limit=cfg["clip_limit"],
                    tile_grid_size=tuple(cfg["tile_grid_size"]),
                    sigma=cfg["sigma"],
                    amount=cfg["amount"],
                ),
            )

    for clip in [1.5, 2.0, 2.5]:
        p_wc = {
            **best_wiener,
            "clip_limit": clip,
            "tile_grid_size": list(best_clahe["tile_grid_size"]),
        }
        record_sweep(
            "wiener_clahe",
            p_wc,
            lambda img, cfg=p_wc: pipeline_wiener_clahe(
                img,
                blur_type=cfg["blur_type"],
                length=cfg["length"],
                angle=cfg["angle"],
                sigma=cfg["sigma"],
                K=cfg["K"],
                clip_limit=cfg["clip_limit"],
                tile_grid_size=tuple(cfg["tile_grid_size"]),
            ),
        )

    results_df = pd.DataFrame(records)
    for m_key in ["clahe_unsharp", "wiener_clahe", "median_clahe_unsharp"]:
        sub = results_df[results_df["method"] == m_key].copy()
        sub["score"] = sub["ssim_mean"].rank() + sub["psnr_mean"].rank()
        best_row = sub.sort_values(["score", "ssim_mean"], ascending=False).iloc[0]
        best_params = json.loads(best_row["params"])
        if "tile_grid_size" in best_params:
            best_params["tile_grid_size"] = tuple(best_params["tile_grid_size"])
        locked[m_key] = best_params

    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    results_df.to_csv(config.TABLES_DIR / "tuning_results.csv", index=False)
    with open(config.TABLES_DIR / "locked_params.json", "w", encoding="utf-8") as f:
        json.dump(locked, f, indent=2)

    print("\nBest hyperparameters found strictly on tuning_split.csv:")
    print(json.dumps(locked, indent=2))
    print(f"\nSaved full sweep table to: {config.TABLES_DIR / 'tuning_results.csv'}")
    print(f"Saved locked JSON to      : {config.TABLES_DIR / 'locked_params.json'}")


if __name__ == "__main__":
    main()
