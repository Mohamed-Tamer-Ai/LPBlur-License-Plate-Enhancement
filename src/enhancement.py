"""Classical grayscale image enhancement and restoration methods (Course Sections 3-6)."""

from typing import Callable, Dict, Tuple

import cv2
import numpy as np

import config


def _to_uint8(img_float: np.ndarray) -> np.ndarray:
    """Safely round and clip floating-point intensities to 8-bit [0, 255]."""
    return np.clip(np.round(img_float), 0, 255).astype(np.uint8)


def histogram_equalization(img_gray: np.ndarray) -> np.ndarray:
    """
    Global Histogram Equalization from scratch using normalized CDF LUT (Section 3):
        s_k = round(255 * sum_{j=0..k} p_r(r_j))
    """
    hist = np.bincount(img_gray.ravel(), minlength=256)
    cdf = np.cumsum(hist) / float(img_gray.size)
    lut = np.floor(255.0 * cdf + 0.5).astype(np.uint8)
    return lut[img_gray]


def apply_clahe(
    img_gray: np.ndarray,
    clip_limit: float = 2.0,
    tile_grid_size: Tuple[int, int] = (8, 8),
) -> np.ndarray:
    """Contrast Limited Adaptive Histogram Equalization (Section 3, Slide 37)."""
    clahe = cv2.createCLAHE(clipLimit=float(clip_limit), tileGridSize=tuple(tile_grid_size))
    return clahe.apply(img_gray)


def gamma_correction(img_gray: np.ndarray, gamma: float = 0.7) -> np.ndarray:
    """
    Power-law (Gamma) intensity transformation (Section 3, Slide 20):
        s = 255 * (r / 255)^gamma
    gamma < 1 brightens low-light images; gamma > 1 darkens overexposed/washed-out images.
    """
    if gamma <= 0:
        raise ValueError(f"gamma must be strictly positive, got {gamma}.")
    r = np.arange(256, dtype=np.float64) / 255.0
    lut = _to_uint8(255.0 * np.power(r, gamma))
    return lut[img_gray]


def unsharp_masking(
    img_gray: np.ndarray,
    sigma: float = 1.2,
    amount: float = 1.2,
) -> np.ndarray:
    """
    Unsharp Masking / High-Boost Filtering (Lecture 3, Slides 30-34; Book §3.2.7):
        g_mask = f - GaussianBlur(f, sigma)
        f_sharp = clip(f + amount * g_mask, 0, 255)
    """
    f = img_gray.astype(np.float64)
    ksize = max(3, int(2 * np.ceil(3.0 * sigma) + 1))
    blurred = cv2.GaussianBlur(f, (ksize, ksize), sigmaX=sigma, borderType=cv2.BORDER_REPLICATE)
    mask = f - blurred
    return _to_uint8(f + amount * mask)


def _build_motion_psf(length: int, angle: float = 0.0) -> np.ndarray:
    """Construct a normalized 2D linear motion blur kernel of given length and angle (deg)."""
    length = max(1, int(round(length)))
    if length == 1:
        return np.array([[1.0]], dtype=np.float64)

    ksize = length if length % 2 == 1 else length + 1
    psf = np.zeros((ksize, ksize), dtype=np.float64)
    center = ksize // 2

    # Sample evenly along the line segment centered at (center, center)
    theta = np.deg2rad(angle)
    dx = np.cos(theta)
    dy = np.sin(theta)
    num_samples = max(length * 8, 64)
    t_vals = np.linspace(-(length - 1) / 2.0, (length - 1) / 2.0, num_samples)

    for t in t_vals:
        x = int(np.round(center + t * dx))
        y = int(np.round(center + t * dy))
        if 0 <= y < ksize and 0 <= x < ksize:
            psf[y, x] += 1.0

    total = psf.sum()
    if total == 0:
        psf[center, center] = 1.0
    else:
        psf /= total
    return psf


def _build_gaussian_psf(sigma: float) -> np.ndarray:
    """Construct a normalized 2D isotropic Gaussian PSF kernel."""
    sigma = max(0.3, float(sigma))
    ksize = max(3, int(2 * np.ceil(3.0 * sigma) + 1))
    ax = np.arange(-(ksize // 2), ksize // 2 + 1, dtype=np.float64)
    xx, yy = np.meshgrid(ax, ax)
    psf = np.exp(-(xx ** 2 + yy ** 2) / (2.0 * sigma ** 2))
    psf /= psf.sum()
    return psf


def wiener_deblurring(
    img_gray: np.ndarray,
    blur_type: str = "motion",
    length: int = 9,
    angle: float = 0.0,
    sigma: float = 1.5,
    K: float = 0.02,
) -> np.ndarray:
    """
    Frequency-domain Wiener Deconvolution Filter (Lecture 7; Book §5.8-5.9):
        F_hat(u,v) = [H*(u,v) / (|H(u,v)|^2 + K)] * G(u,v)
    Uses replicate border padding before FFT to avoid periodic wrap-around artifacts (Section 5, Slide 41).
    """
    if blur_type == "motion":
        psf = _build_motion_psf(length=length, angle=angle)
    elif blur_type == "gaussian":
        psf = _build_gaussian_psf(sigma=sigma)
    else:
        raise ValueError(f"Unsupported blur_type='{blur_type}'. Use 'motion' or 'gaussian'.")

    f = img_gray.astype(np.float64)
    h_img, w_img = f.shape
    kh, kw = psf.shape
    pad = max(16, kh, kw)

    # Replicate padding avoids wrap-around edges in 2D DFT
    padded = np.pad(f, pad_width=pad, mode="edge")
    hp, wp = padded.shape

    # Place PSF centered at (0, 0) via modular indexing (zero-phase shift alignment)
    psf_padded = np.zeros((hp, wp), dtype=np.float64)
    cy, cx = kh // 2, kw // 2
    for r in range(kh):
        for c in range(kw):
            psf_padded[(r - cy) % hp, (c - cx) % wp] = psf[r, c]

    G = np.fft.fft2(padded)
    H = np.fft.fft2(psf_padded)
    H_conj = np.conj(H)
    denom = (np.abs(H) ** 2) + float(K)

    F_hat = (H_conj / denom) * G
    restored_pad = np.real(np.fft.ifft2(F_hat))
    restored = restored_pad[pad : pad + h_img, pad : pad + w_img]
    return _to_uint8(restored)


def gaussian_filter(
    img_gray: np.ndarray,
    kernel_size: int = 3,
    sigma: float = 0.8,
) -> np.ndarray:
    """Spatial Gaussian Smoothing Filter (Section 4; Book §3.2.2)."""
    k = int(kernel_size)
    if k < 3 or k % 2 == 0:
        raise ValueError(f"kernel_size must be an odd integer >= 3, got {k}.")
    blurred = cv2.GaussianBlur(
        img_gray.astype(np.float64),
        (k, k),
        sigmaX=float(sigma),
        borderType=cv2.BORDER_REPLICATE,
    )
    return _to_uint8(blurred)


def median_filter(img_gray: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Spatial Order-Statistic Median Filter (Section 4 & 6; Book §5.6.1)."""
    k = int(kernel_size)
    if k < 3 or k % 2 == 0:
        raise ValueError(f"kernel_size must be an odd integer >= 3, got {k}.")
    return cv2.medianBlur(img_gray, k)


def pipeline_clahe_unsharp(
    img_gray: np.ndarray,
    clip_limit: float = 2.0,
    tile_grid_size: Tuple[int, int] = (8, 8),
    sigma: float = 1.2,
    amount: float = 1.0,
) -> np.ndarray:
    """Hybrid Pipeline: Local Contrast (CLAHE) -> Edge Sharpening (Unsharp Masking)."""
    stage1 = apply_clahe(img_gray, clip_limit=clip_limit, tile_grid_size=tile_grid_size)
    return unsharp_masking(stage1, sigma=sigma, amount=amount)


def pipeline_wiener_clahe(
    img_gray: np.ndarray,
    blur_type: str = "motion",
    length: int = 9,
    angle: float = 0.0,
    sigma: float = 1.5,
    K: float = 0.02,
    clip_limit: float = 2.0,
    tile_grid_size: Tuple[int, int] = (8, 8),
) -> np.ndarray:
    """Hybrid Pipeline: Motion Deblurring (Wiener) -> Local Contrast (CLAHE)."""
    stage1 = wiener_deblurring(
        img_gray,
        blur_type=blur_type,
        length=length,
        angle=angle,
        sigma=sigma,
        K=K,
    )
    return apply_clahe(stage1, clip_limit=clip_limit, tile_grid_size=tile_grid_size)


def pipeline_median_clahe_unsharp(
    img_gray: np.ndarray,
    median_kernel: int = 3,
    clip_limit: float = 2.0,
    tile_grid_size: Tuple[int, int] = (8, 8),
    sigma: float = 1.2,
    amount: float = 1.0,
) -> np.ndarray:
    """Hybrid Pipeline: Denoising (Median) -> Local Contrast (CLAHE) -> Sharpening (Unsharp)."""
    stage1 = median_filter(img_gray, kernel_size=median_kernel)
    stage2 = apply_clahe(stage1, clip_limit=clip_limit, tile_grid_size=tile_grid_size)
    return unsharp_masking(stage2, sigma=sigma, amount=amount)


def get_method_registry(
    params: Dict[str, dict] = None,
) -> Dict[str, Callable[[np.ndarray], np.ndarray]]:
    """Return ordered dictionary mapping method names to single-argument callables."""
    p = params if params is not None else config.LOCKED_PARAMS

    return {
        "Blurred (Baseline)": lambda img: img.copy(),
        "Histogram Equalization": lambda img: histogram_equalization(img),
        "CLAHE": lambda img: apply_clahe(img, **p["clahe"]),
        "Gamma Correction": lambda img: gamma_correction(img, **p["gamma"]),
        "Unsharp Masking": lambda img: unsharp_masking(img, **p["unsharp"]),
        "Wiener Filtering": lambda img: wiener_deblurring(img, **p["wiener"]),
        "Gaussian Filtering": lambda img: gaussian_filter(img, **p["gaussian"]),
        "Median Filtering": lambda img: median_filter(img, **p["median"]),
        "CLAHE + Unsharp": lambda img: pipeline_clahe_unsharp(img, **p["clahe_unsharp"]),
        "Wiener + CLAHE": lambda img: pipeline_wiener_clahe(img, **p["wiener_clahe"]),
        "Median + CLAHE + Unsharp": lambda img: pipeline_median_clahe_unsharp(
            img, **p["median_clahe_unsharp"]
        ),
    }
