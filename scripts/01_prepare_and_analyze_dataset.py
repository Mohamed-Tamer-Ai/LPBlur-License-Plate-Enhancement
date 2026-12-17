"""Step 1: Inspect LPBlur pairs, create deterministic stratified splits, and analyze distributions."""

import sys
from pathlib import Path

# Allow running directly via `python scripts/01_prepare_and_analyze_dataset.py`
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm

import config
from src.data_loader import (
    assign_lighting_condition,
    compute_image_stats,
    discover_paired_dataset,
    load_grayscale_pair,
    to_grayscale_bt601,
)
from src.metrics import evaluate_pair
from src.visualization import (
    save_blur_vs_sharp_samples_figure,
    save_dataset_distribution_figure,
)


def build_full_blur_index(pairs):
    """Compute input-only grayscale statistics across all paired blurred images for stratification."""
    rows = []
    for filename, blur_path, _ in tqdm(pairs, desc="Indexing LPBlur inputs"):
        bgr = cv2.imread(str(blur_path), cv2.IMREAD_COLOR)
        if bgr is None:
            continue
        gray = to_grayscale_bt601(bgr)
        stats = compute_image_stats(gray)
        rows.append(
            {
                "filename": filename,
                "height": int(gray.shape[0]),
                "width": int(gray.shape[1]),
                "blur_mean": stats["mean_intensity"],
                "blur_std": stats["std_intensity"],
                "blur_lap_var": stats["laplacian_var"],
                "condition": assign_lighting_condition(stats["mean_intensity"]),
            }
        )
    return pd.DataFrame(rows)


def create_stratified_splits(full_df: pd.DataFrame):
    """
    Create strictly disjoint Tuning (150) and Held-Out Test (600) splits,
    balanced evenly across lighting conditions.
    """
    rng = np.random.default_rng(config.RANDOM_SEED)
    n_conditions = len(config.CONDITION_LABELS)
    tune_per_cond = config.TUNING_SIZE // n_conditions
    test_per_cond = config.TEST_SIZE // n_conditions

    tuning_parts = []
    test_parts = []

    for cond in config.CONDITION_LABELS:
        cond_df = full_df[full_df["condition"] == cond]
        needed = tune_per_cond + test_per_cond
        if len(cond_df) < needed:
            raise ValueError(
                f"Condition '{cond}' has {len(cond_df)} pairs, fewer than required {needed}."
            )
        chosen_idx = rng.choice(cond_df.index.to_numpy(), size=needed, replace=False)
        tune_idx = chosen_idx[:tune_per_cond]
        test_idx = chosen_idx[tune_per_cond:]

        t_df = cond_df.loc[tune_idx].copy()
        t_df["split"] = "tuning"
        e_df = cond_df.loc[test_idx].copy()
        e_df["split"] = "test"

        tuning_parts.append(t_df)
        test_parts.append(e_df)

    tuning_df = pd.concat(tuning_parts, ignore_index=True)
    test_df = pd.concat(test_parts, ignore_index=True)

    # Strict data-hygiene assertion
    overlap = set(tuning_df["filename"]) & set(test_df["filename"])
    assert not overlap, f"Data leakage detected! Overlapping files: {overlap}"

    return tuning_df, test_df


def enrich_with_sharp_stats(subset_df: pd.DataFrame) -> pd.DataFrame:
    """Load blurred & sharp grayscale pairs for the selected subset and compute reference stats."""
    records = []
    for _, row in tqdm(subset_df.iterrows(), total=len(subset_df), desc="Analyzing subset pairs"):
        fn = row["filename"]
        blur_g, sharp_g = load_grayscale_pair(config.BLUR_DIR / fn, config.SHARP_DIR / fn)
        s_stats = compute_image_stats(sharp_g)
        m = evaluate_pair(sharp_g, blur_g)
        rec = dict(row)
        rec.update(
            {
                "sharp_mean": s_stats["mean_intensity"],
                "sharp_std": s_stats["std_intensity"],
                "sharp_lap_var": s_stats["laplacian_var"],
                "baseline_mse": m["mse"],
                "baseline_psnr": m["psnr"],
                "baseline_ssim": m["ssim"],
            }
        )
        records.append(rec)
    return pd.DataFrame(records)


def main():
    config.MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)
    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    pairs = discover_paired_dataset()
    print(f"Discovered {len(pairs)} matched blur/sharp pairs in {config.DATASET_DIR}")

    full_df = build_full_blur_index(pairs)
    full_df.to_csv(config.FULL_INDEX_MANIFEST_PATH, index=False)

    print("\nFull dataset lighting condition counts:")
    print(full_df["condition"].value_counts().reindex(config.CONDITION_LABELS))

    tuning_raw, test_raw = create_stratified_splits(full_df)
    combined_raw = pd.concat([tuning_raw, test_raw], ignore_index=True)
    enriched_df = enrich_with_sharp_stats(combined_raw)

    tuning_df = enriched_df[enriched_df["split"] == "tuning"].reset_index(drop=True)
    test_df = enriched_df[enriched_df["split"] == "test"].reset_index(drop=True)

    tuning_df.to_csv(config.TUNING_MANIFEST_PATH, index=False)
    test_df.to_csv(config.TEST_MANIFEST_PATH, index=False)

    # Save summary table by condition and split
    summary = (
        enriched_df.groupby(["split", "condition"])[
            [
                "blur_mean",
                "sharp_mean",
                "blur_std",
                "sharp_std",
                "blur_lap_var",
                "sharp_lap_var",
                "baseline_psnr",
                "baseline_ssim",
                "baseline_mse",
            ]
        ]
        .agg(["count", "mean", "std"])
    )
    summary.to_csv(config.TABLES_DIR / "dataset_summary.csv")

    # Compact readable summary for console
    compact = (
        enriched_df.groupby("condition")[
            ["blur_mean", "sharp_mean", "blur_std", "sharp_std", "blur_lap_var", "sharp_lap_var", "baseline_psnr", "baseline_ssim"]
        ]
        .mean()
        .reindex(config.CONDITION_LABELS)
        .round(3)
    )
    print("\nSubset Degradation Summary (Means across 750 pairs: 150 Tuning + 600 Test):")
    print(compact.to_string())

    # Generate Task 1 figures
    save_dataset_distribution_figure(
        full_df, enriched_df, config.FIGURES_DIR / "01_dataset_distributions.png"
    )

    # Pick 6 representative examples (2 per condition from tuning split so test stays visual-clean if preferred,
    # or 2 per condition covering diverse blur levels)
    samples = []
    for cond in config.CONDITION_LABELS:
        c_rows = tuning_df[tuning_df["condition"] == cond].sort_values("baseline_psnr")
        picks = [c_rows.iloc[len(c_rows) // 4], c_rows.iloc[(3 * len(c_rows)) // 4]]
        for p_row in picks:
            fn = p_row["filename"]
            bg, sg = load_grayscale_pair(config.BLUR_DIR / fn, config.SHARP_DIR / fn)
            samples.append(
                {
                    "filename": fn,
                    "condition": cond,
                    "blur_gray": bg,
                    "sharp_gray": sg,
                    "psnr": p_row["baseline_psnr"],
                    "ssim": p_row["baseline_ssim"],
                }
            )
    save_blur_vs_sharp_samples_figure(
        samples, config.FIGURES_DIR / "01_blur_vs_sharp_samples.png"
    )

    print(f"\nSaved tuning manifest ({len(tuning_df)} pairs): {config.TUNING_MANIFEST_PATH}")
    print(f"Saved test manifest   ({len(test_df)} pairs): {config.TEST_MANIFEST_PATH}")
    print(f"Saved figures to: {config.FIGURES_DIR}")


if __name__ == "__main__":
    main()
