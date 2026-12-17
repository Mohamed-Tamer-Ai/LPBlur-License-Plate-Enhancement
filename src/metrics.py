"""Quantitative image quality evaluation metrics: MSE, PSNR, and SSIM."""

from typing import Dict

import numpy as np
from scipy.ndimage import gaussian_filter


def compute_mse(reference: np.ndarray, prediction: np.ndarray) -> float:
    """Compute Mean Squared Error (MSE) in float64."""
    ref_f = reference.astype(np.float64)
    pred_f = prediction.astype(np.float64)
    return float(np.mean((ref_f - pred_f) ** 2))


def compute_psnr(
    reference: np.ndarray,
    prediction: np.ndarray,
    data_range: float = 255.0,
) -> float:
    """Compute Peak Signal-to-Noise Ratio (PSNR) in decibels (dB)."""
    mse = compute_mse(reference, prediction)
    if mse == 0.0:
        return 100.0
    return float(10.0 * np.log10((data_range ** 2) / mse))


def compute_ssim(
    reference: np.ndarray,
    prediction: np.ndarray,
    data_range: float = 255.0,
    sigma: float = 1.5,
    k1: float = 0.01,
    k2: float = 0.03,
) -> float:
    """
    Compute Structural Similarity Index (SSIM) following Wang et al. (2004),
    matching scikit-image's Gaussian-weighted SSIM (sigma=1.5, truncate=3.5).
    """
    ref_f = reference.astype(np.float64)
    pred_f = prediction.astype(np.float64)

    c1 = (k1 * data_range) ** 2
    c2 = (k2 * data_range) ** 2

    # Gaussian weighting matching an 11x11 window (sigma=1.5, radius=5 -> truncate~3.5)
    filter_kwargs = {"sigma": sigma, "truncate": 3.5, "mode": "reflect"}

    mu1 = gaussian_filter(ref_f, **filter_kwargs)
    mu2 = gaussian_filter(pred_f, **filter_kwargs)

    mu1_sq = mu1 * mu1
    mu2_sq = mu2 * mu2
    mu1_mu2 = mu1 * mu2

    sigma1_sq = gaussian_filter(ref_f * ref_f, **filter_kwargs) - mu1_sq
    sigma2_sq = gaussian_filter(pred_f * pred_f, **filter_kwargs) - mu2_sq
    sigma12 = gaussian_filter(ref_f * pred_f, **filter_kwargs) - mu1_mu2

    # Numerical safety for tiny negative floating-point variance estimates
    sigma1_sq = np.maximum(sigma1_sq, 0.0)
    sigma2_sq = np.maximum(sigma2_sq, 0.0)

    numerator = (2.0 * mu1_mu2 + c1) * (2.0 * sigma12 + c2)
    denominator = (mu1_sq + mu2_sq + c1) * (sigma1_sq + sigma2_sq + c2)
    ssim_map = numerator / denominator

    # Crop border padding (pad=5 for 11x11 support) when image dimensions allow
    pad = 5
    if ssim_map.shape[0] > 2 * pad and ssim_map.shape[1] > 2 * pad:
        ssim_map = ssim_map[pad:-pad, pad:-pad]

    return float(np.mean(ssim_map))


def evaluate_pair(sharp_gray: np.ndarray, enhanced_gray: np.ndarray) -> Dict[str, float]:
    """Return MSE, PSNR, and SSIM comparing enhanced_gray against sharp_gray."""
    return {
        "mse": compute_mse(sharp_gray, enhanced_gray),
        "psnr": compute_psnr(sharp_gray, enhanced_gray),
        "ssim": compute_ssim(sharp_gray, enhanced_gray),
    }
