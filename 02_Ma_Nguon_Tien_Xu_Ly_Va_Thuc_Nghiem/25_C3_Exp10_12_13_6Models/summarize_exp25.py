"""Verify SHA-256 and summarize Exp 25 (Dot 25) + XGBoost 10/12/13 tables."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd


ROOT = Path(__file__).resolve().parent
BASE_DIR = ROOT.parent
DOT24_ROOT = BASE_DIR / "24_C3_Baseline7_Upgrades"
sys.path.insert(0, str(DOT24_ROOT))

from summarize_results import REF_EVAL_SHA256  # noqa: E402


MODELS_ORDER = [
    "LightGBM",
    "CatBoost",
    "XGBoost",
    "Bi-LSTM",
    "PatchTST",
    "TFT",
    "ST-GNN",
]

VARIANT_GROUPS = [
    (
        "10_C3_Parallel (Ablation M8 & Stopping Curve)",
        [
            ("m8_off", "mae_log"),
            ("m8_c10", "mae_log"),
            ("m8_full", "mae_log"),
            ("m8_c10", "macro_hours"),
            ("m8_c10", "pooled_hours"),
        ],
    ),
    (
        "12_C3_ETA (Physical Residual, AIS 60m & Ordinal)",
        [
            ("physical", "mae_log"),
            ("hist1h", "mae_log"),
            ("ordinal", "mae_log"),
        ],
    ),
    (
        "13_C3_History (Causal AIS Windows 3h, 6h, 12h)",
        [
            ("hist3h", "mae_log"),
            ("hist6h", "mae_log"),
            ("hist12h", "mae_log"),
        ],
    ),
]


def load_exp25_eval_rows() -> tuple[pd.DataFrame, int]:
    """Load all 87 Exp 25 metrics.csv files and verify Eval SHA-256."""
    state = json.loads(
        (ROOT / "dispatch_state_exp25.json").read_text(encoding="utf8")
    )
    not_done = [j["slug"] for j in state if j.get("status") != "collected"]
    if not_done:
        raise RuntimeError(f"Uncollected Exp 25 jobs: {not_done}")

    frames = []
    for job in state:
        csv_path = ROOT / "results" / job["folder"] / "metrics.csv"
        frames.append(pd.read_csv(csv_path))
    full_df = pd.concat(frames, ignore_index=True)
    ev = full_df[full_df["split"] == "Eval"].copy()
    if len(ev) != 594:
        raise RuntimeError(f"Expected 594 Eval rows, got {len(ev)}")

    mismatches = 0
    for row in ev.itertuples():
        expected_sha = REF_EVAL_SHA256[(row.fold, int(row.seed))]
        if row.eval_sha256 != expected_sha:
            mismatches += 1
    return ev, mismatches


def load_xgboost_reference_rows() -> pd.DataFrame:
    """Load original XGBoost Eval rows from Exp 10, 12, and 13."""
    rows: list[pd.DataFrame] = []

    def _add(path: Path, variant: str, stop_map: dict[str, str]) -> None:
        df = pd.read_csv(path)
        ev = df[df["split"] == "Eval"].copy()
        ev = ev[ev["candidate"].isin(stop_map.keys())].copy()
        ev["model"] = "XGBoost"
        ev["variant"] = variant
        ev["stop_metric"] = ev["candidate"].map(stop_map)
        rows.append(ev)

    for seed in (42, 100, 999):
        _add(
            BASE_DIR / "10_C3_Parallel" / "results" / f"off-{seed}" / "metrics.csv",
            "m8_off",
            {f"off-{seed}": "mae_log"},
        )
        _add(
            BASE_DIR / "10_C3_Parallel" / "results" / f"full-{seed}" / "metrics.csv",
            "m8_full",
            {f"full-{seed}": "mae_log"},
        )
        _add(
            BASE_DIR / "10_C3_Parallel" / "results" / f"c10-{seed}" / "metrics.csv",
            "m8_c10",
            {
                "mae_log": "mae_log",
                "macro_hours": "macro_hours",
                "pooled_hours": "pooled_hours",
            },
        )
        _add(
            BASE_DIR / "12_C3_ETA" / "results" / f"physical-{seed}" / "metrics.csv",
            "physical",
            {"physical_residual": "mae_log"},
        )
        _add(
            BASE_DIR / "12_C3_ETA" / "results" / f"history-hour-{seed}" / "metrics.csv",
            "hist1h",
            {f"approach-xgb-{seed}": "mae_log"},
        )
        _add(
            BASE_DIR / "12_C3_ETA" / "results" / f"ordinal-{seed}" / "metrics.csv",
            "ordinal",
            {"ordinal_soft_gate": "mae_log"},
        )
        for hours in (3, 6, 12):
            _add(
                BASE_DIR
                / "13_C3_History"
                / "results"
                / f"history-{hours}h-{seed}"
                / "metrics.csv",
                f"hist{hours}h",
                {f"approach-xgb-{seed}": "mae_log"},
            )

    return pd.concat(rows, ignore_index=True)


def fmt_row(sub: pd.DataFrame, label: str) -> str:
    """Format one 6-column AGENTS.md markdown table row across seeds 42/100/999."""
    seeds_present = set(sub["seed"].astype(int).tolist())
    missing = [s for s in (42, 100, 999) if s not in seeds_present]
    if missing:
        miss_txt = f"Chưa đủ dữ liệu (thiếu seed {missing})"
        return f"| {label} | {miss_txt} | - | - | - | - |"
    vals = sub[["mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae"]].mean()
    return (
        f"| {label} | {vals['mae_h1']:.3f} | {vals['mae_h2']:.3f} | "
        f"{vals['mae_h3']:.3f} | {vals['mae_h4']:.3f} | "
        f"{vals['pooled_mae']:.3f} |"
    )


def summarize() -> None:
    """Write aggregated Markdown report and unified CSV under results/."""
    ev25, sha_mismatches = load_exp25_eval_rows()
    if sha_mismatches != 0:
        raise RuntimeError(f"Found {sha_mismatches} eval_sha256 mismatches!")

    ev_xgb = load_xgboost_reference_rows()
    combined = pd.concat([ev25, ev_xgb], ignore_index=True)

    res_dir = ROOT / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    ev25.to_csv(res_dir / "exp25_6models_eval.csv", index=False)

    lines: list[str] = [
        "# Tổng hợp MAE Đợt 25 · Mở rộng Thực nghiệm 10, 12, 13 cho 6 Mô hình Baseline (kèm đối chứng XGBoost)",
        "",
        f"- Tổng số dòng Eval Đợt 25 (`6` model x `9` biến thể x `3` fold x `3` seed, cộng `m8_c10` theo dõi `3` curve): **{len(ev25)}** dòng (`87/87` notebook thu thập đủ).",
        f"- Kiểm tra toàn vẹn tập Eval (`eval_sha256` so với Đợt 17 ở cả `9/9` cặp `fold x seed`): **Khớp 100% ({sha_mismatches} sai lệch)**.",
        "- Các hàng `XGBoost` được đọc trực tiếp từ `10_C3_Parallel`, `12_C3_ETA` và `13_C3_History` để đối chiếu đầy đủ cả 7 mô hình Baseline (`Engine v2.1 · C3 · 3 seeds 42, 100, 999`).",
        "",
    ]

    for fold_idx in (1, 2, 3):
        fold_name = f"Fold_{fold_idx}"
        f_df = combined[combined["fold"] == fold_name]
        lines.append(f"## Fold {fold_idx}")
        lines.append("")
        for group_title, pairs in VARIANT_GROUPS:
            lines.append(f"### Fold {fold_idx} · {group_title}")
            lines.append("")
            lines.append(
                "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |"
            )
            lines.append("|---|---:|---:|---:|---:|---:|")
            for variant, stop_metric in pairs:
                for model in MODELS_ORDER:
                    sub = f_df[
                        (f_df["model"] == model)
                        & (f_df["variant"] == variant)
                        & (f_df["stop_metric"] == stop_metric)
                    ]
                    tag = (
                        f"`{model} | {variant} ({stop_metric})`"
                        if variant == "m8_c10"
                        else f"`{model} | {variant}`"
                    )
                    lines.append(fmt_row(sub, tag))
            lines.append("")

    # Diagnostics table: physical fallback % & ordinal CDF crossing / Brier
    lines.extend([
        "## Chỉ số chẩn đoán bổ sung (`physical` & `ordinal`, trung bình 3 seeds)",
        "",
        "| Model | Fold | Variant | reference_rows | fallback_rows | cdf_crossing_pct | brier_24h | brier_48h | brier_72h | brier_168h |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for fold_name in ("Fold_1", "Fold_2", "Fold_3"):
        for model in ("LightGBM", "CatBoost", "Bi-LSTM", "PatchTST", "TFT", "ST-GNN"):
            p_sub = ev25[
                (ev25["fold"] == fold_name)
                & (ev25["model"] == model)
                & (ev25["variant"] == "physical")
            ]
            o_sub = ev25[
                (ev25["fold"] == fold_name)
                & (ev25["model"] == model)
                & (ev25["variant"] == "ordinal")
            ]
            lines.append(
                f"| `{model}` | {fold_name} | `physical` | "
                f"{p_sub['reference_rows'].mean():.1f} | "
                f"{p_sub['fallback_rows'].mean():.1f} | - | - | - | - | - |"
            )
            lines.append(
                f"| `{model}` | {fold_name} | `ordinal` | - | - | "
                f"{o_sub['cdf_crossing_pct'].mean():.2f}% | "
                f"{o_sub['brier_24h'].mean():.4f} | "
                f"{o_sub['brier_48h'].mean():.4f} | "
                f"{o_sub['brier_72h'].mean():.4f} | "
                f"{o_sub['brier_168h'].mean():.4f} |"
            )

    out_md = res_dir / "tong_hop_mae_exp25.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf8")
    print(f"Wrote {out_md} (sha_mismatches={sha_mismatches}, exp25_eval_rows={len(ev25)})")


if __name__ == "__main__":
    summarize()
