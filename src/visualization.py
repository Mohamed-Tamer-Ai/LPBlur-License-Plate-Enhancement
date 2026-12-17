"""Visualization utilities for dataset diagnostics, plate comparisons, and metric plots."""

from pathlib import Path
from typing import Dict, List, Sequence

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def save_dataset_distribution_figure(
    full_df: pd.DataFrame,
    subset_df: pd.DataFrame,
    out_path: Path,
) -> None:
    """Plot luminance/contrast/sharpness distributions and lighting strata counts."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # 1. Blurred vs Sharp Mean Intensity histogram
    axes[0, 0].hist(
        subset_df["blur_mean"], bins=30, alpha=0.65, label="Blurred Input", color="#1f77b4"
    )
    axes[0, 0].hist(
        subset_df["sharp_mean"], bins=30, alpha=0.55, label="Sharp Reference", color="#ff7f0e"
    )
    axes[0, 0].axvline(65.0, color="red", linestyle="--", linewidth=1.2, label="Low-Light Threshold (65)")
    axes[0, 0].axvline(135.0, color="green", linestyle="--", linewidth=1.2, label="Bright Threshold (135)")
    axes[0, 0].set_title("Grayscale Mean Luminance Distribution (Selected Subset)", fontweight="bold")
    axes[0, 0].set_xlabel("Mean Grayscale Intensity (0-255)")
    axes[0, 0].set_ylabel("Number of Plates")
    axes[0, 0].legend(fontsize=9)
    axes[0, 0].grid(alpha=0.25)

    # 2. Contrast (Std) distribution: Blurred vs Sharp
    axes[0, 1].hist(
        subset_df["blur_std"], bins=30, alpha=0.65, label="Blurred Input", color="#d62728"
    )
    axes[0, 1].hist(
        subset_df["sharp_std"], bins=30, alpha=0.55, label="Sharp Reference", color="#2ca02c"
    )
    axes[0, 1].set_title("Contrast Spread (Std Dev) — Degradation Shift", fontweight="bold")
    axes[0, 1].set_xlabel("Pixel Intensity Standard Deviation")
    axes[0, 1].set_ylabel("Number of Plates")
    axes[0, 1].legend(fontsize=9)
    axes[0, 1].grid(alpha=0.25)

    # 3. Sharpness proxy (Laplacian Variance): Blurred vs Sharp (log10)
    axes[1, 0].hist(
        np.log10(np.maximum(subset_df["blur_lap_var"], 1e-3)),
        bins=30, alpha=0.65, label="Blurred Input", color="#9467bd",
    )
    axes[1, 0].hist(
        np.log10(np.maximum(subset_df["sharp_lap_var"], 1e-3)),
        bins=30, alpha=0.55, label="Sharp Reference", color="#17becf",
    )
    axes[1, 0].set_title("Edge Sharpness Proxy: log10(Laplacian Variance)", fontweight="bold")
    axes[1, 0].set_xlabel("log10(Var(Laplacian))")
    axes[1, 0].set_ylabel("Number of Plates")
    axes[1, 0].legend(fontsize=9)
    axes[1, 0].grid(alpha=0.25)

    # 4. Split Breakdown across Conditions
    counts = (
        subset_df.groupby(["condition", "split"])
        .size()
        .unstack(fill_value=0)
        .reindex(["low_light", "normal_light", "bright_glare"])
    )
    counts.plot(kind="bar", ax=axes[1, 1], color=["#4c72b0", "#dd8452"], edgecolor="black")
    axes[1, 1].set_title(
        f"Stratified Split Breakdown (Total={len(subset_df)} / Full Dataset={len(full_df)})",
        fontweight="bold",
    )
    axes[1, 1].set_xlabel("Lighting Condition Stratum")
    axes[1, 1].set_ylabel("Paired Image Count")
    axes[1, 1].tick_params(axis="x", rotation=0)
    axes[1, 1].grid(axis="y", alpha=0.25)

    plt.suptitle("LPBlur Dataset Preparation & Degradation Analysis", fontsize=14, fontweight="bold")
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def save_blur_vs_sharp_samples_figure(
    samples: List[Dict],
    out_path: Path,
) -> None:
    """Plot blurred grayscale inputs alongside sharp references and intensity histograms."""
    n = len(samples)
    fig, axes = plt.subplots(n, 3, figsize=(15, 2.7 * n))
    if n == 1:
        axes = np.expand_dims(axes, axis=0)

    for i, item in enumerate(samples):
        blur_g = item["blur_gray"]
        sharp_g = item["sharp_gray"]
        cond = item["condition"]
        fn = item["filename"]

        axes[i, 0].imshow(blur_g, cmap="gray", vmin=0, vmax=255)
        axes[i, 0].set_title(f"Blurred [{cond}]: {fn}", fontsize=10, fontweight="bold")
        axes[i, 0].axis("off")

        axes[i, 1].imshow(sharp_g, cmap="gray", vmin=0, vmax=255)
        axes[i, 1].set_title(f"Sharp Ground Truth: {fn}", fontsize=10, fontweight="bold")
        axes[i, 1].axis("off")

        axes[i, 2].hist(blur_g.ravel(), bins=64, range=(0, 256), alpha=0.6, label="Blur", color="#1f77b4")
        axes[i, 2].hist(sharp_g.ravel(), bins=64, range=(0, 256), alpha=0.5, label="Sharp", color="#ff7f0e")
        axes[i, 2].set_title(
            f"Histogram (PSNR={item['psnr']:.2f} dB, SSIM={item['ssim']:.3f})",
            fontsize=10,
        )
        axes[i, 2].set_xlim(0, 255)
        axes[i, 2].legend(fontsize=8)
        axes[i, 2].grid(alpha=0.25)

    plt.suptitle("Sample LPBlur Grayscale Pairs & Intensity Histograms (Task 1)", fontsize=14, fontweight="bold")
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def save_method_comparison_grid(
    plate_records: List[Dict],
    method_names: Sequence[str],
    out_path: Path,
    title: str = "License Plate Enhancement Visual Comparison",
) -> None:
    """
    Save multi-plate comparison grid:
      Columns: Blurred Input | [Enhanced Methods...] | Sharp Ground Truth
      Rows: One per license plate example
    """
    n_rows = len(plate_records)
    cols = list(method_names) + ["Sharp Reference"]
    n_cols = len(cols)

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(2.7 * n_cols, 2.2 * n_rows))
    if n_rows == 1:
        axes = np.expand_dims(axes, axis=0)

    for r, rec in enumerate(plate_records):
        for c, col_name in enumerate(cols):
            ax = axes[r, c]
            if col_name == "Sharp Reference":
                img = rec["sharp_gray"]
                sub_title = f"Sharp GT\n({rec['condition']})"
            else:
                img = rec["outputs"][col_name]
                m = rec["metrics"][col_name]
                if r == 0:
                    sub_title = f"{col_name}\nPSNR:{m['psnr']:.1f} | SSIM:{m['ssim']:.2f}"
                else:
                    sub_title = f"PSNR:{m['psnr']:.1f} | SSIM:{m['ssim']:.2f}"

            ax.imshow(img, cmap="gray", vmin=0, vmax=255)
            ax.set_title(sub_title, fontsize=8.5, fontweight="bold" if r == 0 else "normal")
            ax.set_xticks([])
            ax.set_yticks([])
            if c == 0:
                ax.set_ylabel(rec["filename"], fontsize=8.5, fontweight="bold")

    plt.suptitle(title, fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def save_metrics_summary_chart(
    overall_df: pd.DataFrame,
    by_cond_df: pd.DataFrame,
    out_path: Path,
) -> None:
    """Plot overall PSNR, SSIM, and MSE across methods plus per-condition PSNR."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))

    ordered = overall_df.sort_values("psnr_mean", ascending=True)
    y_pos = np.arange(len(ordered))

    # 1. PSNR Bar Chart
    axes[0, 0].barh(y_pos, ordered["psnr_mean"], color="#4c72b0", edgecolor="black")
    axes[0, 0].set_yticks(y_pos)
    axes[0, 0].set_yticklabels(ordered["method"], fontsize=9)
    axes[0, 0].set_title("Mean PSNR (dB) — Higher is Better", fontweight="bold")
    axes[0, 0].set_xlabel("PSNR (dB)")
    axes[0, 0].grid(axis="x", alpha=0.3)

    # 2. SSIM Bar Chart
    ordered_ssim = overall_df.sort_values("ssim_mean", ascending=True)
    axes[0, 1].barh(np.arange(len(ordered_ssim)), ordered_ssim["ssim_mean"], color="#55a868", edgecolor="black")
    axes[0, 1].set_yticks(np.arange(len(ordered_ssim)))
    axes[0, 1].set_yticklabels(ordered_ssim["method"], fontsize=9)
    axes[0, 1].set_title("Mean SSIM — Higher is Better", fontweight="bold")
    axes[0, 1].set_xlabel("SSIM")
    axes[0, 1].grid(axis="x", alpha=0.3)

    # 3. MSE Bar Chart
    ordered_mse = overall_df.sort_values("mse_mean", ascending=False)
    axes[1, 0].barh(np.arange(len(ordered_mse)), ordered_mse["mse_mean"], color="#c44e52", edgecolor="black")
    axes[1, 0].set_yticks(np.arange(len(ordered_mse)))
    axes[1, 0].set_yticklabels(ordered_mse["method"], fontsize=9)
    axes[1, 0].set_title("Mean Squared Error (MSE) — Lower is Better", fontweight="bold")
    axes[1, 0].set_xlabel("MSE")
    axes[1, 0].grid(axis="x", alpha=0.3)

    # 4. PSNR by Lighting Condition
    pivot_psnr = by_cond_df.pivot(index="method", columns="condition", values="psnr_mean")
    cols_order = [c for c in ["low_light", "normal_light", "bright_glare"] if c in pivot_psnr.columns]
    pivot_psnr[cols_order].plot(kind="barh", ax=axes[1, 1], edgecolor="black")
    axes[1, 1].set_title("Mean PSNR by Lighting Condition", fontweight="bold")
    axes[1, 1].set_xlabel("PSNR (dB)")
    axes[1, 1].set_ylabel("")
    axes[1, 1].set_xlim(0, pivot_psnr[cols_order].to_numpy().max() * 1.18)
    axes[1, 1].legend(title="Condition", loc="lower right", fontsize=8.5, framealpha=0.92)
    axes[1, 1].grid(axis="x", alpha=0.3)

    plt.suptitle("Quantitative Performance Evaluation on Held-Out Test Split", fontsize=15, fontweight="bold")
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
