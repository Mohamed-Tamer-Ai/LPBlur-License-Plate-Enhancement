"""Step 5 (Read-Only Supplementary Analysis): CER/CRR & PSNR/SSIM-vs-OCR Correlation.

Reads ONLY the locked ground-truth CSV tables in outputs/tables/:
  - ocr_per_image.csv
  - overall_metrics.csv
  - metrics_by_condition.csv
  - per_image_test_metrics.csv

Writes two NEW additive supplementary CSVs (does NOT modify any locked files):
  - outputs/tables/ocr_cer_crr_supplementary.csv
  - outputs/tables/psnr_ssim_ocr_correlation.csv
"""

from collections import defaultdict
import csv
from pathlib import Path
import re
from typing import Dict, List, Tuple

from scipy.stats import pearsonr, spearmanr

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TABLES_DIR = PROJECT_ROOT / "outputs" / "tables"

OCR_PER_IMAGE_PATH = TABLES_DIR / "ocr_per_image.csv"
OVERALL_METRICS_PATH = TABLES_DIR / "overall_metrics.csv"
METRICS_BY_CONDITION_PATH = TABLES_DIR / "metrics_by_condition.csv"
PER_IMAGE_TEST_METRICS_PATH = TABLES_DIR / "per_image_test_metrics.csv"

OUT_CER_CRR_PATH = TABLES_DIR / "ocr_cer_crr_supplementary.csv"
OUT_CORR_PATH = TABLES_DIR / "psnr_ssim_ocr_correlation.csv"

SCOPES = ("overall", "low_light", "normal_light", "bright_glare")


def normalize_plate_text(text: str) -> str:
    """Exact match to scripts/04_ocr_evaluation.py full-plate normalization."""
    return re.sub(r"[\s·•.\-:：]+", "", text).upper()


def normalize_alnum_text(text: str) -> str:
    """Exact match to scripts/04_ocr_evaluation.py ASCII alphanumeric normalization."""
    return re.sub(r"[^A-Z0-9]", "", text.upper())


def levenshtein_distance(a: str, b: str) -> int:
    """Compute character-level Levenshtein edit distance."""
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        curr = [i] + [0] * lb
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return prev[lb]


def load_csv(path: Path) -> List[Dict[str, str]]:
    with open(path, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def aggregate_cer_crr(rows: List[Dict[str, str]]) -> Dict[str, float]:
    """Compute macro/micro CER & CRR for accepted, raw, and alphanumeric OCR."""
    n = len(rows)
    cer_acc_vals: List[float] = []
    crr_acc_vals: List[float] = []
    cer_raw_vals: List[float] = []
    crr_raw_vals: List[float] = []
    cer_acc_alnum_vals: List[float] = []
    crr_acc_alnum_vals: List[float] = []
    cer_raw_alnum_vals: List[float] = []
    crr_raw_alnum_vals: List[float] = []
    det_vals: List[float] = []
    csim_acc_vals: List[float] = []
    csim_raw_vals: List[float] = []

    sum_ref = 0
    sum_ed_acc = 0
    sum_ed_raw = 0

    for r in rows:
        ref = normalize_plate_text(r["sharp_ocr"])
        det = int(r["detected"])
        pred_acc = normalize_plate_text(r["pred_ocr"]) if det == 1 else ""
        pred_raw = normalize_plate_text(r["raw_ocr"])

        ref_len = len(ref)
        if ref_len == 0:
            raise ValueError(f"Empty normalized sharp_ocr for {r['filename']}")

        ed_acc = levenshtein_distance(pred_acc, ref)
        ed_raw = levenshtein_distance(pred_raw, ref)
        sum_ref += ref_len
        sum_ed_acc += ed_acc
        sum_ed_raw += ed_raw

        cer_a = ed_acc / ref_len
        cer_r = ed_raw / ref_len
        cer_acc_vals.append(cer_a)
        crr_acc_vals.append(max(0.0, 1.0 - cer_a))
        cer_raw_vals.append(cer_r)
        crr_raw_vals.append(max(0.0, 1.0 - cer_r))

        det_vals.append(float(det))
        csim_acc_vals.append(float(r["char_sim"]))
        csim_raw_vals.append(float(r["raw_char_sim"]))

        ref_an = normalize_alnum_text(r["sharp_ocr"])
        if ref_an:
            la = len(ref_an)
            pred_acc_an = normalize_alnum_text(r["pred_ocr"]) if det == 1 else ""
            pred_raw_an = normalize_alnum_text(r["raw_ocr"])
            cer_aa = levenshtein_distance(pred_acc_an, ref_an) / la
            cer_ra = levenshtein_distance(pred_raw_an, ref_an) / la
            cer_acc_alnum_vals.append(cer_aa)
            crr_acc_alnum_vals.append(max(0.0, 1.0 - cer_aa))
            cer_raw_alnum_vals.append(cer_ra)
            crr_raw_alnum_vals.append(max(0.0, 1.0 - cer_ra))

    cer_acc_micro = sum_ed_acc / sum_ref
    cer_raw_micro = sum_ed_raw / sum_ref
    return {
        "n_plates": n,
        "detected": sum(det_vals) / n,
        "char_sim_acc": sum(csim_acc_vals) / n,
        "cer_acc": sum(cer_acc_vals) / n,
        "crr_acc": sum(crr_acc_vals) / n,
        "cer_acc_micro": cer_acc_micro,
        "crr_acc_micro": max(0.0, 1.0 - cer_acc_micro),
        "cer_acc_alnum": sum(cer_acc_alnum_vals) / len(cer_acc_alnum_vals),
        "crr_acc_alnum": sum(crr_acc_alnum_vals) / len(crr_acc_alnum_vals),
        "raw_char_sim": sum(csim_raw_vals) / n,
        "cer_raw": sum(cer_raw_vals) / n,
        "crr_raw": sum(crr_raw_vals) / n,
        "cer_raw_micro": cer_raw_micro,
        "crr_raw_micro": max(0.0, 1.0 - cer_raw_micro),
        "cer_raw_alnum": sum(cer_raw_alnum_vals) / len(cer_raw_alnum_vals),
        "crr_raw_alnum": sum(crr_raw_alnum_vals) / len(crr_raw_alnum_vals),
    }


def main() -> None:
    ocr_rows = load_csv(OCR_PER_IMAGE_PATH)
    overall_fr_rows = load_csv(OVERALL_METRICS_PATH)
    cond_fr_rows = load_csv(METRICS_BY_CONDITION_PATH)
    per_img_fr_rows = load_csv(PER_IMAGE_TEST_METRICS_PATH)

    # 1. Verify exact alignment with ocr_per_image.csv char_sim / raw_char_sim
    max_diff_pred = 0.0
    max_diff_raw = 0.0
    for r in ocr_rows:
        ref = normalize_plate_text(r["sharp_ocr"])
        det = int(r["detected"])
        pred_acc = normalize_plate_text(r["pred_ocr"]) if det == 1 else ""
        pred_raw = normalize_plate_text(r["raw_ocr"])

        sim_p = 0.0 if (not pred_acc or det == 0) else 1.0 - (
            levenshtein_distance(pred_acc, ref) / max(len(ref), len(pred_acc))
        )
        sim_r = 0.0 if not pred_raw else 1.0 - (
            levenshtein_distance(pred_raw, ref) / max(len(ref), len(pred_raw))
        )
        max_diff_pred = max(max_diff_pred, abs(sim_p - float(r["char_sim"])))
        max_diff_raw = max(max_diff_raw, abs(sim_r - float(r["raw_char_sim"])))

    assert max_diff_pred < 1e-12, f"char_sim mismatch: {max_diff_pred}"
    assert max_diff_raw < 1e-12, f"raw_char_sim mismatch: {max_diff_raw}"
    print(f"Alignment check OK: max_diff_pred={max_diff_pred:.2e}, max_diff_raw={max_diff_raw:.2e}")

    # 2. Build CER / CRR supplementary table (44 rows = 11 methods x 4 scopes)
    methods_order = [r["method"] for r in overall_fr_rows]
    overall_fr: Dict[str, Dict[str, float]] = {
        r["method"]: {"psnr": float(r["psnr_mean"]), "ssim": float(r["ssim_mean"])}
        for r in overall_fr_rows
    }
    cond_fr: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(dict)
    for r in cond_fr_rows:
        cond_fr[r["condition"]][r["method"]] = {
            "psnr": float(r["psnr_mean"]),
            "ssim": float(r["ssim_mean"]),
        }

    grouped: Dict[Tuple[str, str], List[Dict[str, str]]] = defaultdict(list)
    for r in ocr_rows:
        grouped[("overall", r["method"])].append(r)
        grouped[(r["condition"], r["method"])].append(r)

    cer_crr_fields = [
        "scope",
        "n_plates",
        "method",
        "detected",
        "char_sim_acc",
        "cer_acc",
        "crr_acc",
        "cer_acc_micro",
        "crr_acc_micro",
        "cer_acc_alnum",
        "crr_acc_alnum",
        "raw_char_sim",
        "cer_raw",
        "crr_raw",
        "cer_raw_micro",
        "crr_raw_micro",
        "cer_raw_alnum",
        "crr_raw_alnum",
    ]

    cer_crr_records: List[Dict[str, object]] = []
    agg_lookup: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(dict)
    for scope in SCOPES:
        for method in methods_order:
            stats = aggregate_cer_crr(grouped[(scope, method)])
            agg_lookup[scope][method] = stats
            rec: Dict[str, object] = {"scope": scope, "method": method}
            for col in cer_crr_fields:
                if col in ("scope", "method"):
                    continue
                if col == "n_plates":
                    rec[col] = int(stats[col])
                else:
                    rec[col] = f"{stats[col]:.6f}"
            cer_crr_records.append(rec)

    assert len(cer_crr_records) == 44, f"Expected 44 rows, got {len(cer_crr_records)}"
    with open(OUT_CER_CRR_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cer_crr_fields)
        writer.writeheader()
        writer.writerows(cer_crr_records)
    print(f"Wrote {len(cer_crr_records)} rows -> {OUT_CER_CRR_PATH}")

    # 3. Compute method-level and image-level PSNR/SSIM vs OCR correlations
    ocr_metric_keys = ("detected", "crr_acc", "cer_acc", "crr_raw", "cer_raw", "crr_raw_alnum")
    corr_fields = [
        "level",
        "scope",
        "n_samples",
        "quality_metric",
        "ocr_metric",
        "pearson_r",
        "pearson_p",
        "spearman_rho",
        "spearman_p",
    ]
    corr_records: List[Dict[str, object]] = []

    # Method-level (n = 11 methods per scope)
    for scope in SCOPES:
        fr_map = overall_fr if scope == "overall" else cond_fr[scope]
        ocr_map = agg_lookup[scope]
        for qk in ("psnr", "ssim"):
            xs = [fr_map[m][qk] for m in methods_order]
            for ok in ocr_metric_keys:
                ys = [ocr_map[m][ok] for m in methods_order]
                pr, pp = pearsonr(xs, ys)
                sr, sp = spearmanr(xs, ys)
                corr_records.append(
                    {
                        "level": "method",
                        "scope": scope,
                        "n_samples": len(methods_order),
                        "quality_metric": qk,
                        "ocr_metric": ok,
                        "pearson_r": f"{float(pr):.6f}",
                        "pearson_p": f"{float(pp):.6f}",
                        "spearman_rho": f"{float(sr):.6f}",
                        "spearman_p": f"{float(sp):.6f}",
                    }
                )

    # Image-level (per_image_test_metrics.csv x ocr_per_image.csv)
    fr_per_img: Dict[Tuple[str, str], Tuple[float, float]] = {
        (r["filename"], r["method"]): (float(r["psnr"]), float(r["ssim"]))
        for r in per_img_fr_rows
    }

    for scope in SCOPES:
        psnrs: List[float] = []
        ssims: List[float] = []
        metrics_acc: Dict[str, List[float]] = {k: [] for k in ocr_metric_keys}
        alnum_psnrs: List[float] = []
        alnum_ssims: List[float] = []
        alnum_crr_raw: List[float] = []

        for r in ocr_rows:
            if scope != "overall" and r["condition"] != scope:
                continue
            p_val, s_val = fr_per_img[(r["filename"], r["method"])]
            ref = normalize_plate_text(r["sharp_ocr"])
            det = int(r["detected"])
            pred_acc = normalize_plate_text(r["pred_ocr"]) if det == 1 else ""
            pred_raw = normalize_plate_text(r["raw_ocr"])
            L = len(ref)
            cer_a = levenshtein_distance(pred_acc, ref) / L
            cer_r = levenshtein_distance(pred_raw, ref) / L
            psnrs.append(p_val)
            ssims.append(s_val)
            metrics_acc["detected"].append(float(det))
            metrics_acc["cer_acc"].append(cer_a)
            metrics_acc["crr_acc"].append(max(0.0, 1.0 - cer_a))
            metrics_acc["cer_raw"].append(cer_r)
            metrics_acc["crr_raw"].append(max(0.0, 1.0 - cer_r))

            ref_an = normalize_alnum_text(r["sharp_ocr"])
            if ref_an:
                pred_raw_an = normalize_alnum_text(r["raw_ocr"])
                cer_ra = levenshtein_distance(pred_raw_an, ref_an) / len(ref_an)
                alnum_psnrs.append(p_val)
                alnum_ssims.append(s_val)
                alnum_crr_raw.append(max(0.0, 1.0 - cer_ra))

        for qk, q_vals, q_vals_an in (
            ("psnr", psnrs, alnum_psnrs),
            ("ssim", ssims, alnum_ssims),
        ):
            for ok in ocr_metric_keys:
                if ok == "crr_raw_alnum":
                    xs, ys = q_vals_an, alnum_crr_raw
                else:
                    xs, ys = q_vals, metrics_acc[ok]
                pr, pp = pearsonr(xs, ys)
                sr, sp = spearmanr(xs, ys)
                corr_records.append(
                    {
                        "level": "image",
                        "scope": scope,
                        "n_samples": len(xs),
                        "quality_metric": qk,
                        "ocr_metric": ok,
                        "pearson_r": f"{float(pr):.6f}",
                        "pearson_p": f"{float(pp):.6f}",
                        "spearman_rho": f"{float(sr):.6f}",
                        "spearman_p": f"{float(sp):.6f}",
                    }
                )

    with open(OUT_CORR_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=corr_fields)
        writer.writeheader()
        writer.writerows(corr_records)
    print(f"Wrote {len(corr_records)} rows -> {OUT_CORR_PATH}")

    # 4. Print concise verification summaries
    print("\n=== OVERALL CER / CRR (n=593) ===")
    for m in methods_order:
        s = agg_lookup["overall"][m]
        print(
            f"  {m:25s} | CER_acc={s['cer_acc']:.4f} CRR_acc={s['crr_acc']:.4f} "
            f"| CER_raw={s['cer_raw']:.4f} CRR_raw={s['crr_raw']:.4f} "
            f"| CRR_raw_alnum={s['crr_raw_alnum']:.4f}"
        )

    print("\n=== LOW_LIGHT CER / CRR (n=199) ===")
    for m in methods_order:
        s = agg_lookup["low_light"][m]
        print(
            f"  {m:25s} | CER_acc={s['cer_acc']:.4f} CRR_acc={s['crr_acc']:.4f} "
            f"| CRR_acc_alnum={s['crr_acc_alnum']:.4f} | CER_raw={s['cer_raw']:.4f} "
            f"CRR_raw={s['crr_raw']:.4f} | CRR_raw_alnum={s['crr_raw_alnum']:.4f}"
        )

    print("\n=== KEY CORRELATIONS ===")
    for rec in corr_records:
        if rec["ocr_metric"] in ("detected", "crr_acc", "crr_raw"):
            print(
                f"  [{rec['level']:6s}] {rec['scope']:12s} (n={rec['n_samples']:4d}) "
                f"{rec['quality_metric']:4s} vs {rec['ocr_metric']:7s}: "
                f"r={float(rec['pearson_r']):+.4f} (p={float(rec['pearson_p']):.4f}) | "
                f"rho={float(rec['spearman_rho']):+.4f} (p={float(rec['spearman_p']):.4f})"
            )


if __name__ == "__main__":
    main()
