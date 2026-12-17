"""Dataset discovery, consistent BT.601 grayscale conversion, and split helpers."""

from pathlib import Path
from typing import Dict, List, Tuple

import cv2
import numpy as np
import pandas as pd

import config

VALID_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp"}


def discover_paired_dataset(
    blur_dir: Path = config.BLUR_DIR,
    sharp_dir: Path = config.SHARP_DIR,
) -> List[Tuple[str, Path, Path]]:
    """Return sorted list of 1-to-1 paired (filename, blur_path, sharp_path)."""
    if not blur_dir.is_dir() or not sharp_dir.is_dir():
        raise FileNotFoundError(
            f"Expected both blur ({blur_dir}) and sharp ({sharp_dir}) directories."
        )

    blur_files = {
        p.name: p
        for p in blur_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VALID_IMAGE_EXTS
    }
    sharp_files = {
        p.name: p
        for p in sharp_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VALID_IMAGE_EXTS
    }

    common_names = sorted(set(blur_files.keys()) & set(sharp_files.keys()))
    if not common_names:
        raise RuntimeError("No matching paired filenames found between blur and sharp.")

    return [(name, blur_files[name], sharp_files[name]) for name in common_names]


def to_grayscale_bt601(bgr_image: np.ndarray) -> np.ndarray:
    """
    Convert BGR image to 8-bit grayscale using exact ITU-R BT.601 luminance weights:
        Y = 0.299 * R + 0.587 * G + 0.114 * B
    Computed in float64 to avoid integer truncation/overflow, then rounded and clipped.
    """
    if bgr_image.ndim == 2:
        return bgr_image.astype(np.uint8, copy=True)
    if bgr_image.ndim != 3 or bgr_image.shape[2] < 3:
        raise ValueError(f"Expected 2D or 3-channel image, got shape {bgr_image.shape}.")

    w_r, w_g, w_b = config.BT601_WEIGHTS
    b = bgr_image[:, :, 0].astype(np.float64)
    g = bgr_image[:, :, 1].astype(np.float64)
    r = bgr_image[:, :, 2].astype(np.float64)

    luminance = w_r * r + w_g * g + w_b * b
    return np.clip(np.round(luminance), 0, 255).astype(np.uint8)


def load_grayscale_pair(
    blur_path: Path,
    sharp_path: Path,
) -> Tuple[np.ndarray, np.ndarray]:
    """Load blurred and sharp reference images and convert both identically to grayscale."""
    blur_bgr = cv2.imread(str(blur_path), cv2.IMREAD_COLOR)
    sharp_bgr = cv2.imread(str(sharp_path), cv2.IMREAD_COLOR)

    if blur_bgr is None:
        raise ValueError(f"Failed to read blurred image: {blur_path}")
    if sharp_bgr is None:
        raise ValueError(f"Failed to read sharp image: {sharp_path}")

    blur_gray = to_grayscale_bt601(blur_bgr)
    sharp_gray = to_grayscale_bt601(sharp_bgr)

    if blur_gray.shape != sharp_gray.shape:
        raise ValueError(
            f"Shape mismatch for {blur_path.name}: "
            f"blur={blur_gray.shape} vs sharp={sharp_gray.shape}"
        )

    return blur_gray, sharp_gray


def compute_image_stats(gray_img: np.ndarray) -> Dict[str, float]:
    """
    Compute intensity and sharpness summary statistics (Course Section 3 & 4):
      - mean_intensity (mu)
      - std_intensity (sigma / contrast spread)
      - p5, p95, dynamic_range
      - laplacian_var (edge energy / focus measure)
    """
    img_f = gray_img.astype(np.float64)
    lap = cv2.Laplacian(img_f, cv2.CV_64F)
    p5, p95 = np.percentile(img_f, [5.0, 95.0])
    return {
        "mean_intensity": float(np.mean(img_f)),
        "std_intensity": float(np.std(img_f)),
        "p5": float(p5),
        "p95": float(p95),
        "dynamic_range_p95_p5": float(p95 - p5),
        "laplacian_var": float(np.var(lap)),
    }


def assign_lighting_condition(mean_intensity: float) -> str:
    """Assign lighting stratum based on blurred grayscale mean intensity."""
    if mean_intensity < config.LOW_LIGHT_MAX_MEAN:
        return "low_light"
    if mean_intensity < config.NORMAL_LIGHT_MAX_MEAN:
        return "normal_light"
    return "bright_glare"


def load_split_manifest(manifest_path: Path) -> pd.DataFrame:
    """Load a pre-generated split CSV manifest and resolve absolute paths."""
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Split manifest not found: {manifest_path}. "
            "Run scripts/01_prepare_and_analyze_dataset.py first."
        )
    df = pd.read_csv(manifest_path)
    df["blur_path"] = df["filename"].apply(lambda fn: str(config.BLUR_DIR / fn))
    df["sharp_path"] = df["filename"].apply(lambda fn: str(config.SHARP_DIR / fn))
    return df
