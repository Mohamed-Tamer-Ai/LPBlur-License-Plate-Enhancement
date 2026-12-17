"""Step 3: Evaluate locked classical & hybrid methods on the held-out test split."""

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
from src.enhancement import get_method_registry
from src.metrics import evaluate_pair
from src.visualization import save_method_comparison_grid, save_metrics_summary_chart


def main():
    test_df = load_split_manifest(config.TEST_MANIFEST_PATH)
    assert (test_df["split"] == "test").all(), "Expected held-out test split rows."
    assert len(test_df) >= 500, f"Test split must have >= 500 pairs, found {len(test_df)}."

    methods = get_method_registry(config.LOCKED_PARAMS)
    method_names = list(methods.keys())
    print(f"Evaluating {len(method_names)} methods on {len(test_df)} held-out test pairs...")

    per_image_rows = []

    # Select 12 diverse visual examples (4 per lighting condition: 2 severe blur, 2 moderate)
    visual_targets = {}
    for cond in config.CONDITION_LABELS:
        sub = test_df[test_df["condition"] == cond].sort_values("baseline_psnr")
        picks = [
            sub.iloc[int(0.10 * len(sub))]["filename"],
            sub.iloc[int(0.35 * len(sub))]["filename"],
            sub.iloc[int(0.65 * len(sub))]["filename"],
            sub.iloc[int(0.85 * len(sub))]["filename"],
        ]
        for fn in picks:
            visual_targets[fn] = None

    for _, row in tqdm(test_df.iterrows(), total=len(test_df), desc="Running test evaluation"):
        fn = row["filename"]
        cond = row["condition"]
        blur_g, sharp_g = load_grayscale_pair(Path(row["blur_path"]), Path(row["sharp_path"]))

        outputs = {}
        metrics_map = {}

        for m_name, m_fn in methods.items():
            enhanced = m_fn(blur_g)
            m = evaluate_pair(sharp_g, enhanced)
            outputs[m_name] = enhanced
            metrics_map[m_name] = m
            per_image_rows.append(
                {
                    "filename": fn,
                    "condition": cond,
                    "method": m_name,
                    "psnr": m["psnr"],
                    "ssim": m["ssim"],
                    "mse": m["mse"],
                }
            )

        if fn in visual_targets:
            visual_targets[fn] = {
                "filename": fn,
                "condition": cond,
                "sharp_gray": sharp_g,
                "outputs": outputs,
                "metrics": metrics_map,
            }
            # Also save individual sample images for report/presentation use
            sample_dir = config.ENHANCED_SAMPLES_DIR / Path(fn).stem
            sample_dir.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(sample_dir / "sharp_reference.png"), sharp_g)
            for m_name, enh_img in outputs.items():
                safe_name = (
                    m_name.lower()
                    .replace(" ", "_")
                    .replace("+", "plus")
                    .replace("(", "")
                    .replace(")", "")
                )
                cv2.imwrite(str(sample_dir / f"{safe_name}.png"), enh_img)

    results_df = pd.DataFrame(per_image_rows)

    # Overall summary table
    overall_df = (
        results_df.groupby("method", sort=False)[["psnr", "ssim", "mse"]]
        .agg(["mean", "std"])
    )
    overall_df.columns = [f"{col}_{stat}" for col, stat in overall_df.columns]
    overall_df = overall_df.reset_index()

    # Condition-stratified summary table
    by_cond_df = (
        results_df.groupby(["condition", "method"], sort=False)[["psnr", "ssim", "mse"]]
        .agg(["mean", "std"])
    )
    by_cond_df.columns = [f"{col}_{stat}" for col, stat in by_cond_df.columns]
    by_cond_df = by_cond_df.reset_index()

    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    results_df.to_csv(config.TABLES_DIR / "per_image_test_metrics.csv", index=False)
    overall_df.to_csv(config.TABLES_DIR / "overall_metrics.csv", index=False)
    by_cond_df.to_csv(config.TABLES_DIR / "metrics_by_condition.csv", index=False)

    print("\n=== Overall Held-Out Test Results (n=600) ===")
    print(overall_df.round(4).to_string(index=False))

    # Save 12-plate visual comparison grids (split into two 6-plate figures + two method groups for readability)
    visual_list = [v for v in visual_targets.values() if v is not None]
    classical_cols = [
        "Blurred (Baseline)",
        "Histogram Equalization",
        "CLAHE",
        "Gamma Correction",
        "Unsharp Masking",
        "Wiener Filtering",
        "Gaussian Filtering",
        "Median Filtering",
    ]
    hybrid_cols = [
        "Blurred (Baseline)",
        "CLAHE",
        "Unsharp Masking",
        "Wiener Filtering",
        "CLAHE + Unsharp",
        "Wiener + CLAHE",
        "Median + CLAHE + Unsharp",
    ]

    save_method_comparison_grid(
        visual_list[:6],
        classical_cols,
        config.FIGURES_DIR / "03_visual_comparison_classical_part1.png",
        title="Visual Comparison (Plates 1-6): Classical Enhancement Methods",
    )
    save_method_comparison_grid(
        visual_list[6:12],
        classical_cols,
        config.FIGURES_DIR / "03_visual_comparison_classical_part2.png",
        title="Visual Comparison (Plates 7-12): Classical Enhancement Methods",
    )
    save_method_comparison_grid(
        visual_list[:6],
        hybrid_cols,
        config.FIGURES_DIR / "03_visual_comparison_hybrid_part1.png",
        title="Visual Comparison (Plates 1-6): Best Classical vs. Hybrid Pipelines",
    )
    save_method_comparison_grid(
        visual_list[6:12],
        hybrid_cols,
        config.FIGURES_DIR / "03_visual_comparison_hybrid_part2.png",
        title="Visual Comparison (Plates 7-12): Best Classical vs. Hybrid Pipelines",
    )

    save_metrics_summary_chart(
        overall_df, by_cond_df, config.FIGURES_DIR / "03_metrics_summary_chart.png"
    )
    print(f"\nSaved all tables and 12 visual plate comparisons to {config.OUTPUT_DIR}")


if __name__ == "__main__":
    main()
