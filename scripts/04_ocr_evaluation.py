"""Step 4 (Optional Extension): OCR character readability evaluation on held-out test split."""

import json
import re
import sys
from pathlib import Path
from typing import Dict, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import cv2
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tqdm import tqdm

import config
from src.data_loader import load_grayscale_pair
from src.enhancement import get_method_registry


OCR_CONF_THRESHOLD = 0.50


def normalize_plate_text(text: str) -> str:
    """Remove whitespace and separator punctuation while preserving alphanumeric & province characters."""
    return re.sub(r"[\s·•.\-:：]+", "", text).upper()


def normalize_alnum_text(text: str) -> str:
    """Keep strictly ASCII alphanumeric characters [A-Z0-9] for core plate code comparison."""
    return re.sub(r"[^A-Z0-9]", "", text.upper())


def char_similarity(pred: str, ref: str, alnum_only: bool = False) -> float:
    """Compute normalized character similarity ratio (1 - normalized Levenshtein distance)."""
    norm_fn = normalize_alnum_text if alnum_only else normalize_plate_text
    p = norm_fn(pred)
    r = norm_fn(ref)
    if not r and not p:
        return 1.0
    if not r or not p:
        return 0.0
    n, m = len(r), len(p)
    dp = list(range(m + 1))
    for i in range(1, n + 1):
        prev, dp[0] = dp[0], i
        for j in range(1, m + 1):
            cost = 0 if r[i - 1] == p[j - 1] else 1
            prev, dp[j] = dp[j], min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
    return 1.0 - (dp[m] / max(n, m))


def load_verified_locked_params() -> Dict[str, dict]:
    """Load locked_params.json and verify exact alignment with config.LOCKED_PARAMS."""
    json_path = config.TABLES_DIR / "locked_params.json"
    if not json_path.is_file():
        return config.LOCKED_PARAMS

    with open(json_path, "r", encoding="utf-8") as f:
        loaded = json.load(f)

    for cfg in loaded.values():
        if isinstance(cfg, dict) and "tile_grid_size" in cfg:
            cfg["tile_grid_size"] = tuple(cfg["tile_grid_size"])

    assert loaded == config.LOCKED_PARAMS, (
        f"Mismatch between {json_path} and config.LOCKED_PARAMS!"
    )
    return loaded


def resolve_dataset_dirs() -> Tuple[Path, Path]:
    """Resolve blur/sharp folders cleanly without modifying config.py."""
    candidates = [config.DATASET_DIR, config.PROJECT_ROOT / "LPBlur Dataset"]
    for cand in candidates:
        blur_d = cand / "blur"
        sharp_d = cand / "sharp"
        if blur_d.is_dir() and sharp_d.is_dir():
            return blur_d, sharp_d
    raise FileNotFoundError(
        f"Could not locate blur/ and sharp/ inside any of: {[str(c) for c in candidates]}"
    )


def create_ocr_engine():
    """Initialize RapidOCR for cropped license plates with bounded ONNX Runtime threads."""
    import rapidocr_onnxruntime.utils as ro_utils
    from rapidocr_onnxruntime import RapidOCR

    # Bound ONNX Runtime thread pools to avoid Windows multi-session thread/memory spikes
    if not getattr(ro_utils.SessionOptions, "_lpblur_bounded", False):
        orig_session_options = ro_utils.SessionOptions

        def _bounded_session_options():
            opt = orig_session_options()
            opt.intra_op_num_threads = 4
            opt.inter_op_num_threads = 1
            opt.enable_mem_pattern = False
            return opt

        _bounded_session_options._lpblur_bounded = True
        ro_utils.SessionOptions = _bounded_session_options

    # Direct cropped-plate recognition (LPBlur strips are already tight license plate crops)
    return RapidOCR(use_angle_cls=False, use_text_det=False, text_score=0.0)


def run_ocr_raw(ocr_engine, gray_img: np.ndarray) -> Tuple[str, float]:
    """Run direct RapidOCR sequence recognition on a grayscale plate image."""
    bgr = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    result, _ = ocr_engine(bgr)
    if not result:
        return "", 0.0
    texts = [str(item[1]) for item in result]
    confs = [float(item[2]) for item in result]
    return "".join(texts), float(np.mean(confs))


def save_ocr_summary_chart(
    summary_df: pd.DataFrame,
    by_cond_df: pd.DataFrame,
    overall_fr_path: Path,
    out_path: Path,
) -> None:
    """Plot OCR readability rates, confidence, by-condition scores, and PSNR vs. OCR trade-off."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))

    # 1. Thresholded Character Similarity (score >= 0.50) & Alnum Similarity
    ordered = summary_df.sort_values("char_sim", ascending=True)
    y = np.arange(len(ordered))
    h = 0.38
    axes[0, 0].barh(y - h / 2, ordered["char_sim"], height=h, label="Full Char Sim (conf >= 0.5)", color="#4c72b0", edgecolor="black")
    axes[0, 0].barh(y + h / 2, ordered["alnum_char_sim"], height=h, label="Alnum Char Sim (conf >= 0.5)", color="#55a868", edgecolor="black")
    axes[0, 0].set_yticks(y)
    axes[0, 0].set_yticklabels(ordered["method"], fontsize=9)
    axes[0, 0].set_title("Accepted OCR Character Similarity (conf >= 0.50)", fontweight="bold")
    axes[0, 0].set_xlabel("Mean Character Similarity")
    axes[0, 0].set_xlim(0, max(ordered["char_sim"].max(), ordered["alnum_char_sim"].max()) * 1.42)
    axes[0, 0].legend(loc="lower right", fontsize=8.2, framealpha=0.95)
    axes[0, 0].grid(axis="x", alpha=0.3)

    # 2. Continuous Raw Recognizer Similarity & Confidence
    ordered_raw = summary_df.sort_values("raw_char_sim", ascending=True)
    y2 = np.arange(len(ordered_raw))
    axes[0, 1].barh(y2 - h / 2, ordered_raw["raw_char_sim"], height=h, label="Raw Char Sim", color="#8172b3", edgecolor="black")
    axes[0, 1].barh(y2 + h / 2, ordered_raw["raw_conf"], height=h, label="Mean Raw Confidence", color="#ccb974", edgecolor="black")
    axes[0, 1].set_yticks(y2)
    axes[0, 1].set_yticklabels(ordered_raw["method"], fontsize=9)
    axes[0, 1].set_title("Unthresholded OCR Signal (Raw Similarity & Confidence)", fontweight="bold")
    axes[0, 1].set_xlabel("Score (0.0 - 1.0)")
    axes[0, 1].set_xlim(0, max(ordered_raw["raw_char_sim"].max(), ordered_raw["raw_conf"].max()) * 1.38)
    axes[0, 1].legend(loc="lower right", fontsize=8.2, framealpha=0.95)
    axes[0, 1].grid(axis="x", alpha=0.3)

    # 3. Alphanumeric Similarity by Lighting Condition
    pivot_cond = by_cond_df.pivot(index="method", columns="condition", values="raw_alnum_sim")
    cols_order = [c for c in ["low_light", "normal_light", "bright_glare"] if c in pivot_cond.columns]
    pivot_cond = pivot_cond.loc[ordered_raw["method"], cols_order]
    pivot_cond.plot(kind="barh", ax=axes[1, 0], edgecolor="black")
    axes[1, 0].set_title("Raw Alphanumeric Similarity by Lighting Condition", fontweight="bold")
    axes[1, 0].set_xlabel("Mean Alphanumeric Similarity")
    axes[1, 0].set_ylabel("")
    axes[1, 0].set_xlim(0, pivot_cond.to_numpy().max() * 1.28)
    axes[1, 0].legend(title="Condition", loc="lower right", fontsize=8.2, framealpha=0.95)
    axes[1, 0].grid(axis="x", alpha=0.3)

    # 4. Full-Reference PSNR vs. Raw OCR Character Similarity Trade-Off
    if overall_fr_path.is_file():
        fr_df = pd.read_csv(overall_fr_path)
        merged = summary_df.merge(fr_df, on="method", how="inner")
        axes[1, 1].scatter(merged["psnr_mean"], merged["raw_char_sim"], s=110, color="#c44e52", edgecolor="black", zorder=3)
        # Explicit non-overlapping label positions around clustered PSNR regimes (20.4 dB and 23.0 dB)
        label_coords = {
            "Histogram Equalization": (11.5, 0.1835, "left"),
            "Gamma Correction": (14.4, 0.1758, "center"),
            "CLAHE": (19.6, 0.1932, "right"),
            "CLAHE + Unsharp": (19.3, 0.1888, "right"),
            "Median + CLAHE + Unsharp": (19.3, 0.1842, "right"),
            "Wiener + CLAHE": (20.8, 0.1758, "left"),
            "Median Filtering": (24.0, 0.1926, "left"),
            "Blurred (Baseline)": (24.0, 0.1888, "left"),
            "Gaussian Filtering": (24.0, 0.1852, "left"),
            "Unsharp Masking": (24.0, 0.1816, "left"),
            "Wiener Filtering": (23.8, 0.1715, "left"),
        }
        for _, row in merged.iterrows():
            m = row["method"]
            tx, ty, ha = label_coords.get(m, (row["psnr_mean"] + 0.4, row["raw_char_sim"], "left"))
            axes[1, 1].annotate(
                m,
                xy=(row["psnr_mean"], row["raw_char_sim"]),
                xytext=(tx, ty),
                ha=ha,
                va="center",
                fontsize=8.2,
                arrowprops={"arrowstyle": "-", "color": "#555555", "lw": 0.7},
            )
        axes[1, 1].set_xlim(10.5, 29.2)
        axes[1, 1].set_ylim(0.168, 0.1955)
        axes[1, 1].set_title("Full-Reference PSNR vs. OCR Readability Trade-Off", fontweight="bold")
        axes[1, 1].set_xlabel("Mean PSNR (dB)")
        axes[1, 1].set_ylabel("Raw OCR Character Similarity")
        axes[1, 1].grid(alpha=0.3)
    else:
        axes[1, 1].axis("off")

    plt.suptitle("LPBlur Held-Out Test OCR Readability Evaluation (n=600 Pairs)", fontsize=15, fontweight="bold")
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    try:
        from rapidocr_onnxruntime import RapidOCR  # noqa: F401
    except ImportError:
        print(
            "Optional OCR dependency 'rapidocr_onnxruntime' is not installed.\n"
            "Install it with: pip install rapidocr-onnxruntime\n"
            "Then re-run: python scripts/04_ocr_evaluation.py"
        )
        return

    locked_params = load_verified_locked_params()
    blur_dir, sharp_dir = resolve_dataset_dirs()

    test_df = pd.read_csv(config.TEST_MANIFEST_PATH, engine="python")
    assert (test_df["split"] == "test").all(), "Expected held-out test split rows."
    assert len(test_df) == config.TEST_SIZE, f"Expected {config.TEST_SIZE} rows, got {len(test_df)}."

    ocr = create_ocr_engine()
    methods = get_method_registry(locked_params)
    eval_methods = list(methods.keys())

    rows = []
    skipped_sharp = 0
    for _, row in tqdm(test_df.iterrows(), total=len(test_df), desc="OCR evaluation on test split"):
        fn = row["filename"]
        cond = row["condition"]
        blur_g, sharp_g = load_grayscale_pair(blur_dir / fn, sharp_dir / fn)

        sharp_text, sharp_conf = run_ocr_raw(ocr, sharp_g)
        sharp_norm = normalize_plate_text(sharp_text)
        if not sharp_norm or sharp_conf < OCR_CONF_THRESHOLD:
            skipped_sharp += 1
            continue
        sharp_alnum = normalize_alnum_text(sharp_text)

        for m_name in eval_methods:
            enh = methods[m_name](blur_g)
            raw_text, raw_conf = run_ocr_raw(ocr, enh)
            accepted = int((raw_conf >= OCR_CONF_THRESHOLD) and bool(normalize_plate_text(raw_text)))
            acc_text = raw_text if accepted else ""
            acc_conf = raw_conf if accepted else 0.0

            rows.append(
                {
                    "filename": fn,
                    "condition": cond,
                    "method": m_name,
                    "sharp_ocr": sharp_text,
                    "sharp_conf": sharp_conf,
                    "pred_ocr": acc_text,
                    "pred_conf": acc_conf,
                    "detected": accepted,
                    "exact_match": int(bool(accepted) and normalize_plate_text(acc_text) == sharp_norm),
                    "char_sim": char_similarity(acc_text, sharp_text, alnum_only=False) if accepted else 0.0,
                    "alnum_exact_match": int(bool(accepted) and bool(sharp_alnum) and normalize_alnum_text(acc_text) == sharp_alnum),
                    "alnum_char_sim": char_similarity(acc_text, sharp_text, alnum_only=True) if accepted else 0.0,
                    "raw_ocr": raw_text,
                    "raw_conf": raw_conf,
                    "raw_char_sim": char_similarity(raw_text, sharp_text, alnum_only=False),
                    "raw_alnum_sim": char_similarity(raw_text, sharp_text, alnum_only=True),
                }
            )

    ocr_df = pd.DataFrame(rows)
    if ocr_df.empty:
        print("No sharp plates yielded readable OCR strings.")
        return

    n_valid = ocr_df["filename"].nunique()
    print(f"\nEvaluated {n_valid}/{len(test_df)} readable sharp-reference plates (skipped {skipped_sharp} sharp plates with conf < {OCR_CONF_THRESHOLD}).")

    metric_cols = [
        "detected",
        "exact_match",
        "char_sim",
        "alnum_exact_match",
        "alnum_char_sim",
        "pred_conf",
        "raw_char_sim",
        "raw_alnum_sim",
        "raw_conf",
    ]

    summary = (
        ocr_df.groupby("method", sort=False)[metric_cols]
        .mean()
        .reset_index()
    )
    by_cond = (
        ocr_df.groupby(["condition", "method"], sort=False)[metric_cols]
        .mean()
        .reset_index()
    )

    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    per_img_path = config.TABLES_DIR / "ocr_per_image.csv"
    summary_path = config.TABLES_DIR / "ocr_summary.csv"
    by_cond_path = config.TABLES_DIR / "ocr_by_condition.csv"
    chart_path = config.FIGURES_DIR / "04_ocr_comparison.png"

    ocr_df.to_csv(per_img_path, index=False)
    summary.to_csv(summary_path, index=False)
    by_cond.to_csv(by_cond_path, index=False)

    save_ocr_summary_chart(
        summary,
        by_cond,
        config.TABLES_DIR / "overall_metrics.csv",
        chart_path,
    )

    print("\n=== Overall Held-Out Test OCR Summary ===")
    print(summary.round(4).to_string(index=False))
    print("\n=== OCR Summary by Lighting Condition ===")
    print(by_cond.round(4).to_string(index=False))
    print(f"\nSaved OCR tables & chart to:\n  - {per_img_path}\n  - {summary_path}\n  - {by_cond_path}\n  - {chart_path}")


if __name__ == "__main__":
    main()
