"""Verify SHA-256 and summarize Exp 27 CatBoost Quantile_Log + M7+ Conformal."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
DOT24_ROOT = ROOT.parent / "24_C3_Baseline7_Upgrades"
sys.path.insert(0, str(DOT24_ROOT))

from summarize_results import REF_EVAL_SHA256, build_markdown, load_stage_rows  # noqa: E402


def load_conformal_rows(results_dir: Path) -> list[dict[str, str]]:
    """Load all strata12_conformal.csv rows across collected seed jobs."""
    rows: list[dict[str, str]] = []
    for path in sorted(results_dir.rglob("strata12_conformal.csv")):
        with path.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                rows.append(dict(row))
    return rows


def summarize_conformal(rows: list[dict[str, str]]) -> list[str]:
    """Summarize 3-seed Eval M7+ Conformal variants per fold."""
    if not rows:
        return ["Chua co du lieu strata12_conformal.csv."]

    lines = [
        "## Tong hop Conformal M7+ (3-Seed Mean theo Fold - Split Eval)",
        "",
        "| Fold | Bien phap | Strata | PICP (%) | MPIW (h) | Winkler (h) |",
        "|---|---|---|---:|---:|---:|",
    ]
    by_key: dict[tuple[str, str, str], list[dict[str, str]]] = {}
    for row in rows:
        key = (row["Fold"], row["Variant"], row["Stratum"])
        by_key.setdefault(key, []).append(row)

    for fold in ("Fold_1", "Fold_2", "Fold_3"):
        for variant in (
            "E0_M7_Global",
            "E0_M7_Adaptive",
            "E1_Norm_Mondrian",
            "E4_Asym_Norm_0.030_0.070",
        ):
            for stratum in ("All", "LE_168h", "H1_LE_24h"):
                grp = by_key.get((fold, variant, stratum), [])
                if len(grp) < 3:
                    lines.append(
                        f"| {fold} | {variant} | {stratum} | thieu ({len(grp)}/3) | - | - |"
                    )
                    continue
                picp = mean(float(r["PICP_pct"]) for r in grp)
                mpiw = mean(float(r["MPIW_hours"]) for r in grp)
                wink = mean(float(r["Winkler_Score"]) for r in grp)
                lines.append(
                    f"| {fold} | {variant} | {stratum} | {picp:.2f}% | {mpiw:.2f} | {wink:.2f} |"
                )
    return lines


def main() -> None:
    """Validate Exp 27 outputs and write EXP27_SUMMARY.md."""
    state_file = ROOT / "dispatch_state_exp27.json"
    state = json.loads(state_file.read_text(encoding="utf-8"))
    results_dir = ROOT / "results"
    rows, sha_mismatches = load_stage_rows([results_dir])
    md_text = build_markdown(
        rows,
        sha_mismatches,
        "Tong hop Thuc nghiem 27 - CatBoost Quantile (alpha=0.5, target=log1p)",
    )
    conf_rows = load_conformal_rows(results_dir)
    conf_lines = summarize_conformal(conf_rows)

    out_path = results_dir / "EXP27_SUMMARY.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        md_text + "\n" + "\n".join(conf_lines) + "\n", encoding="utf-8"
    )
    print(f"WROTE {out_path} (eval_rows={len(rows)}, sha_mismatches={len(sha_mismatches)}, jobs={len(state)})")


if __name__ == "__main__":
    main()
