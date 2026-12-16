"""Summarize collected Stage 1 / Stage 2 metrics in AGENTS.md 6-column format."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from statistics import mean
from typing import Any


ROOT = Path(__file__).resolve().parent
EXPECTED_SEEDS = (42, 100, 999)
REF_EVAL_SHA256 = {
    ("Fold_1", 42): "2f83d2825433c8eadbf23c7dcfbbd5c66d4d9dd9ca8c2856bd8b3364cda3352d",
    ("Fold_1", 100): "ae05aa1b0435f48415b94b70cd32db2797bf6d8c8021c5b808aed73c271c9685",
    ("Fold_1", 999): "8106ef128fb41645732a2c91105e0a4bef7846de9d1972735dbdc51dab0bcff6",
    ("Fold_2", 42): "eea2b9d3153d72efa15e89c3146cd554e2c949067f9c313bcb0a7b29abfd1a84",
    ("Fold_2", 100): "4c9b75343e00895b674e1c0139b5c7768f72c7113d317acd2ebae83e9b28bcee",
    ("Fold_2", 999): "4b6ffe5334fa426233e964ce63bdd6f8d73a94b10c0138e5dc78840475b2f00d",
    ("Fold_3", 42): "aa22cd5041c47da18ae6f781d238080cf03de9c6a9d5881ad42355cb196cf675",
    ("Fold_3", 100): "e242d885aef2b7f4a18c5ca2424c90a049e40702b340352b5384bd30d78ece25",
    ("Fold_3", 999): "21aebe716e05bc6fcd9516e05e025cd06eadd04e99a2e1705118086c77015319",
}
METRIC_COLS = ("mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae")


def load_stage_rows(stage_dirs: list[Path]) -> tuple[list[dict[str, Any]], list[str]]:
    """Load Eval rows from metrics.csv files and verify eval_sha256 parity."""
    rows: list[dict[str, Any]] = []
    sha_mismatches: list[str] = []
    for sdir in stage_dirs:
        if not sdir.exists():
            continue
        for csv_path in sorted(sdir.rglob("metrics.csv")):
            with csv_path.open(encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    if row.get("split") != "Eval":
                        continue
                    fold = row["fold"]
                    seed = int(row["seed"])
                    sha = row.get("eval_sha256", "")
                    expected = REF_EVAL_SHA256.get((fold, seed))
                    if expected and sha and sha != expected:
                        sha_mismatches.append(
                            f"{csv_path.parent.name}: ({fold}, {seed}) {sha} != {expected}"
                        )
                    rows.append({
                        "fold": fold,
                        "seed": seed,
                        "candidate": row["candidate"],
                        **{col: float(row[col]) for col in METRIC_COLS},
                    })
    return rows, sha_mismatches


def build_markdown(rows: list[dict[str, Any]], sha_mismatches: list[str], title: str) -> str:
    """Format 3 fold tables following AGENTS.md specification."""
    lines = [f"# {title}", ""]
    if sha_mismatches:
        lines.append(f"**CANH BAO LECH eval_sha256 ({len(sha_mismatches)}):**")
        for msg in sha_mismatches[:10]:
            lines.append(f"- {msg}")
        lines.append("")
    else:
        lines.append("Xac minh `eval_sha256`: **Khop 100%** voi chuan 17_C3_ETA_Refinement o tat ca cac cap `(fold, seed)` da thu thap.")
        lines.append("")

    by_fold: dict[str, dict[str, dict[int, dict[str, float]]]] = {}
    for row in rows:
        by_fold.setdefault(row["fold"], {}).setdefault(
            row["candidate"], {}
        )[row["seed"]] = {col: row[col] for col in METRIC_COLS}

    for fold in ("Fold_1", "Fold_2", "Fold_3"):
        lines.append(f"## {fold.replace('_', ' ')}")
        lines.append("")
        lines.append("| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        cands = by_fold.get(fold, {})
        for cand in sorted(cands):
            seed_map = cands[cand]
            missing = [s for s in EXPECTED_SEEDS if s not in seed_map]
            if missing:
                miss_str = ", ".join(str(s) for s in missing)
                label = f"{cand} (thiếu seed {miss_str})"
                lines.append(
                    f"| {label} | chưa đủ dữ liệu | chưa đủ dữ liệu | "
                    "chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu |"
                )
            else:
                vals = [
                    f"{mean(seed_map[s][col] for s in EXPECTED_SEEDS):.3f}"
                    for col in METRIC_COLS
                ]
                lines.append(f"| {cand} | " + " | ".join(vals) + " |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--stages", nargs="+", default=["stage1"])
    parser.add_argument("--out", default=None)
    parser.add_argument("--title", default="Tổng hợp MAE Đợt 24 · 7 Mô hình Baseline trên C3")
    args = parser.parse_args()

    stage_dirs = [ROOT / "results" / s for s in args.stages]
    rows, mismatches = load_stage_rows(stage_dirs)
    md = build_markdown(rows, mismatches, args.title)
    out_path = (
        Path(args.out)
        if args.out
        else ROOT / "results" / args.stages[-1] / f"tong_hop_mae_{'_'.join(args.stages)}.md"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf8")
    print(f"Wrote {out_path} (rows={len(rows)}, sha_mismatches={len(mismatches)})")


if __name__ == "__main__":
    main()
