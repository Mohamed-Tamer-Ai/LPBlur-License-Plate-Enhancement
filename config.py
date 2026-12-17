"""Central configuration for the LPBlur grayscale license plate enhancement project."""

from pathlib import Path

# ---------------------------------------------------------------------------
# Project & Dataset Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent
DATASET_DIR = PROJECT_ROOT / "LPBlur"
BLUR_DIR = DATASET_DIR / "blur"
SHARP_DIR = DATASET_DIR / "sharp"

OUTPUT_DIR = PROJECT_ROOT / "outputs"
MANIFESTS_DIR = OUTPUT_DIR / "manifests"
TABLES_DIR = OUTPUT_DIR / "tables"
FIGURES_DIR = OUTPUT_DIR / "figures"
ENHANCED_SAMPLES_DIR = OUTPUT_DIR / "enhanced_samples"

DOCS_DIR = PROJECT_ROOT / "docs"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

TUNING_MANIFEST_PATH = MANIFESTS_DIR / "tuning_split.csv"
TEST_MANIFEST_PATH = MANIFESTS_DIR / "test_split.csv"
FULL_INDEX_MANIFEST_PATH = MANIFESTS_DIR / "full_dataset_stats.csv"

# ---------------------------------------------------------------------------
# Reproducibility & Strict Split Sizes (Data Hygiene)
# ---------------------------------------------------------------------------
RANDOM_SEED = 42
TUNING_SIZE = 150   # 50 pairs per lighting condition (strictly for parameter tuning)
TEST_SIZE = 600     # 200 pairs per lighting condition (held out; >= 500 required)

# ---------------------------------------------------------------------------
# Grayscale Conversion Standard (ITU-R BT.601 Luminance Weights)
# Applied identically to both blurred inputs and sharp ground-truth references.
# ---------------------------------------------------------------------------
BT601_WEIGHTS = (0.299, 0.587, 0.114)  # (R, G, B)

# Lighting stratification thresholds on blurred grayscale mean intensity (0..255)
LOW_LIGHT_MAX_MEAN = 65.0
NORMAL_LIGHT_MAX_MEAN = 135.0
CONDITION_LABELS = ("low_light", "normal_light", "bright_glare")

# ---------------------------------------------------------------------------
# Locked Hyperparameters (Tuned ONLY on tuning_split.csv, never on test_split.csv)
# Empirically locked from outputs/tables/locked_params.json (Step 2).
# ---------------------------------------------------------------------------
LOCKED_PARAMS = {
    "clahe": {
        "clip_limit": 1.5,
        "tile_grid_size": (8, 8),
    },
    "gamma": {
        "gamma": 0.55,
    },
    "unsharp": {
        "sigma": 0.8,
        "amount": 0.6,
    },
    "wiener": {
        "blur_type": "motion",
        "length": 5,
        "angle": 0.0,
        "sigma": 1.5,
        "K": 0.02,
    },
    "gaussian": {
        "kernel_size": 5,
        "sigma": 1.0,
    },
    "median": {
        "kernel_size": 5,
    },
    "clahe_unsharp": {
        "clip_limit": 1.5,
        "tile_grid_size": (8, 8),
        "sigma": 1.0,
        "amount": 0.6,
    },
    "wiener_clahe": {
        "blur_type": "motion",
        "length": 5,
        "angle": 0.0,
        "sigma": 1.5,
        "K": 0.02,
        "clip_limit": 1.5,
        "tile_grid_size": (8, 8),
    },
    "median_clahe_unsharp": {
        "median_kernel": 3,
        "clip_limit": 1.5,
        "tile_grid_size": (8, 8),
        "sigma": 1.0,
        "amount": 0.6,
    },
}

# Number of visual comparison plates required (>= 10)
NUM_VISUAL_EXAMPLES = 12
