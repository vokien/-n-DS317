"""Verify SHA-256 and summarize Exp 26 + offline RF/Linear + ref XGB/CatBoost."""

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

SECTION_SPECS = [
    (
        "09_C3 · Hiệu chỉnh phần dư (Val_Cal calibration), Ablation M3 & Objective (Quantile)",
        [
            "c3_mae_log",
            "cal_global_0.25",
            "cal_global_0.5",
            "cal_global_1.0",
            "cal_by_pred_0.25",
            "cal_by_pred_0.5",
            "cal_by_pred_1.0",
            "g1_mae_log",
            "g1_macro_hours",
            "g1_g4",
            "without_g2",
            "quantile_raw",
            "quantile_log",
        ],
    ),
    (
        "11_C3_Structural · Tiếp cận bến 5 bản tin (approach) & Soft-Gate 24h",
        [
            "approach",
            "soft_gate",
        ],
    ),
    (
        "14_C3_Four_Horizons · GPS 60p & Trộn 2 Checkpoint (blend_fixed, global_cal, two_ckpt)",
        [
            "gps_mae_log",
            "gps_macro_hours",
            "gps_two_checkpoint",
            "blend_fixed",
            "blend_global_cal",
            "two_checkpoint",
        ],
    ),
    (
        "17_C3_ETA_Refinement · Chờ gần bến (waiting), 3 Checkpoint & Trộn Random Forest",
        [
            "waiting_mae_log",
            "waiting_macro_hours",
            "waiting_two_checkpoint",
            "c3_short_hours",
            "three_checkpoint",
            "rf_blend_fixed",
            "rf_blend_by_pred",
        ],
    ),
    (
        "18_C3_Pipeline_Upgrade · Trọng số nghịch căn, Chất lượng AIS & Bất đồng Checkpoint",
        [
            "weighted_mae_log",
            "weighted_macro_hours",
            "weighted_two_checkpoint",
            "ais_mae_log",
            "ais_macro_hours",
            "ais_two_checkpoint",
            "disagreement_global_mix",
            "disagreement_grouped_mix",
        ],
    ),
    (
        "19_C3_Linear_Ensemble · Trung bình đều 5 nguồn, OLS Val_Cal & Tổ hợp chọn lọc",
        [
            "eq_1+2+3+4+5",
            "ols_full",
            "ols_drop_1",
            "ols_drop_2",
            "ols_drop_3",
            "ols_drop_4",
            "ols_drop_5",
            "eq_2+3+4",
            "eq_2+3+5",
            "eq_3+5",
        ],
    ),
]


def load_exp26_kaggle_rows() -> tuple[pd.DataFrame, int]:
    """Load all 99 Exp 26 Kaggle metrics.csv files & check Eval SHA-256."""
    state = json.loads(
        (ROOT / "dispatch_state_exp26.json").read_text(encoding="utf8")
    )
    not_done = [j["slug"] for j in state if j.get("status") != "collected"]
    if not_done:
        raise RuntimeError(f"Uncollected Exp 26 jobs: {not_done}")

    frames = [
        pd.read_csv(ROOT / "results" / j["folder"] / "metrics.csv")
        for j in state
    ]
    full_df = pd.concat(frames, ignore_index=True)
    ev = full_df[full_df["split"] == "Eval"].copy()
    mismatches = sum(
        1
        for r in ev.itertuples()
        if REF_EVAL_SHA256[(r.fold, int(r.seed))] != r.eval_sha256
    )
    return ev, mismatches


def load_reference_rows() -> pd.DataFrame:
    """Load existing XGBoost / CatBoost reference rows from Exp 09,11,14,17,18,19."""
    frames: list[pd.DataFrame] = []

    def _add(path: Path, model: str, tag_map: dict[str, str]) -> None:
        if not path.is_file():
            return
        df = pd.read_csv(path)
        if "split" in df.columns:
            df = df[df["split"] == "Eval"].copy()
        df = df[df["candidate"].isin(tag_map.keys())].copy()
        if df.empty:
            return
        df["model"] = model
        df["candidate_tag"] = df["candidate"].map(tag_map)
        frames.append(df)

    # 09_C3_XGBoost_Experiments
    _add(
        BASE_DIR / "09_C3_XGBoost_Experiments/results/calibration/metrics.csv",
        "XGBoost",
        {
            "c3_baseline": "c3_mae_log",
            "global_0.25": "cal_global_0.25",
            "global_0.5": "cal_global_0.5",
            "global_1.0": "cal_global_1.0",
            "by_pred_0.25": "cal_by_pred_0.25",
            "by_pred_0.5": "cal_by_pred_0.5",
            "by_pred_1.0": "cal_by_pred_1.0",
        },
    )
    _add(
        BASE_DIR / "09_C3_XGBoost_Experiments/results/g1-g4/metrics.csv",
        "XGBoost",
        {"g1-g4": "g1_g4"},
    )
    _add(
        BASE_DIR / "09_C3_XGBoost_Experiments/results/without-g2/metrics.csv",
        "XGBoost",
        {"without-g2": "without_g2"},
    )

    for seed in (42, 100, 999):
        # 11_C3_Structural
        _add(
            BASE_DIR / f"11_C3_Structural/results/approach-xgb-{seed}/metrics.csv",
            "XGBoost",
            {f"approach-xgb-{seed}": "approach"},
        )
        _add(
            BASE_DIR / f"11_C3_Structural/results/approach-cat-{seed}/metrics.csv",
            "CatBoost",
            {f"approach-cat-{seed}": "approach"},
        )
        _add(
            BASE_DIR / f"11_C3_Structural/results/soft-gate-{seed}/metrics.csv",
            "XGBoost",
            {"soft_gate": "soft_gate"},
        )
        # 14_C3_Four_Horizons
        _add(
            BASE_DIR / f"14_C3_Four_Horizons/results/g1-{seed}/metrics.csv",
            "XGBoost",
            {"g1_mae_log": "g1_mae_log", "g1_macro_hours": "g1_macro_hours"},
        )
        _add(
            BASE_DIR / f"14_C3_Four_Horizons/results/gps-{seed}/metrics.csv",
            "XGBoost",
            {"gps_mae_log": "gps_mae_log", "gps_macro_hours": "gps_macro_hours"},
        )
        _add(
            BASE_DIR / f"14_C3_Four_Horizons/results/blend-{seed}/metrics.csv",
            "XGBoost",
            {
                "blend_macro_hours": "c3_macro_hours",
                "blend_fixed": "blend_fixed",
                "blend_global_cal": "blend_global_cal",
                "blend_by_pred_cal": "two_checkpoint",
            },
        )
        # 17_C3_ETA_Refinement & 18_C3_Pipeline_Upgrade
        for fold in (1, 2, 3):
            _add(
                BASE_DIR
                / f"17_C3_ETA_Refinement/results/waiting-f{fold}-s{seed}/metrics.csv",
                "XGBoost",
                {"waiting_two_checkpoint": "waiting_two_checkpoint"},
            )
            _add(
                BASE_DIR
                / f"17_C3_ETA_Refinement/results/checkpoints-f{fold}-s{seed}/metrics.csv",
                "XGBoost",
                {
                    "short_checkpoint": "c3_short_hours",
                    "three_checkpoint": "three_checkpoint",
                },
            )
            _add(
                BASE_DIR
                / f"17_C3_ETA_Refinement/results/rf-blend-f{fold}-s{seed}.csv",
                "XGBoost",
                {
                    "rf_blend_fixed": "rf_blend_fixed",
                    "rf_blend_by_pred": "rf_blend_by_pred",
                },
            )
            _add(
                BASE_DIR
                / f"18_C3_Pipeline_Upgrade/results/weighted-f{fold}-s{seed}/metrics.csv",
                "XGBoost",
                {"weighted_two_checkpoint": "weighted_two_checkpoint"},
            )
            _add(
                BASE_DIR
                / f"18_C3_Pipeline_Upgrade/results/ais-f{fold}-s{seed}/metrics.csv",
                "XGBoost",
                {"ais_two_checkpoint": "ais_two_checkpoint"},
            )
            _add(
                BASE_DIR
                / f"18_C3_Pipeline_Upgrade/results/disagreement-f{fold}-s{seed}/metrics.csv",
                "XGBoost",
                {
                    "disagreement_global_mix": "disagreement_global_mix",
                    "disagreement_grouped_mix": "disagreement_grouped_mix",
                },
            )

    # 19_C3_Linear_Ensemble
    p19 = BASE_DIR / "19_C3_Linear_Ensemble/results/eval_mae.csv"
    if p19.is_file():
        df19 = pd.read_csv(p19)
        df19["fold"] = df19["fold"].apply(
            lambda x: f"Fold_{int(x)}" if str(x).isdigit() else str(x)
        )
        df19 = df19.rename(columns={
            "0–24h": "mae_h1",
            ">24–48h": "mae_h2",
            ">48–72h": "mae_h3",
            ">72–168h": "mae_h4",
            "Gộp ≤168h": "pooled_mae",
        })
        map19 = {
            "Trung binh deu": "eq_1+2+3+4+5",
            "OLS day du": "ols_full",
            "OLS bo C3 XGB MAE log": "ols_drop_1",
            "OLS bo C3 XGB ngan": "ols_drop_2",
            "OLS bo C3 XGB tron ba": "ols_drop_3",
            "OLS bo G1 XGB MAE log": "ols_drop_4",
            "OLS bo C3 RF 350": "ols_drop_5",
        }
        sub19 = df19[df19["candidate"].isin(map19.keys())].copy()
        sub19["model"] = "XGBoost"
        sub19["candidate_tag"] = sub19["candidate"].map(map19)
        frames.append(sub19)

    p19_eq = BASE_DIR / "19_C3_Linear_Ensemble/results/equal_weight_eval.csv"
    if not p19_eq.is_file():
        p19_eq = BASE_DIR / "19_C3_Linear_Ensemble/results/pairwise_mae_by_seed.csv"

    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def fmt_row(sub: pd.DataFrame, label: str) -> str:
    """Format one 6-column AGENTS.md markdown row across seeds 42, 100, 999."""
    if sub.empty:
        return f"| {label} | Chưa có dữ liệu | - | - | - | - |"
    seeds_present = set(sub["seed"].astype(int).tolist())
    missing = [s for s in (42, 100, 999) if s not in seeds_present]
    if missing:
        return f"| {label} | Chưa đủ dữ liệu (thiếu seed {missing}) | - | - | - | - |"
    vals = sub[["mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae"]].mean()
    return (
        f"| {label} | {vals['mae_h1']:.3f} | {vals['mae_h2']:.3f} | "
        f"{vals['mae_h3']:.3f} | {vals['mae_h4']:.3f} | "
        f"{vals['pooled_mae']:.3f} |"
    )


def summarize() -> None:
    """Generate results/tong_hop_mae_exp26.md and results/exp26_all_eval.csv."""
    ev_kag, sha_mismatches = load_exp26_kaggle_rows()
    if sha_mismatches != 0:
        raise RuntimeError(f"Found {sha_mismatches} eval_sha256 mismatches!")

    ev_off = pd.read_csv(ROOT / "results/exp26_offline_rf_linear.csv")
    ev_ref = load_reference_rows()

    all_new = pd.concat([ev_kag, ev_off], ignore_index=True)
    res_dir = ROOT / "results"
    all_new.to_csv(res_dir / "exp26_all_eval.csv", index=False)

    combined = pd.concat([all_new, ev_ref], ignore_index=True)
    # Deduplicate on (model, candidate_tag, fold, seed) preferring Exp 26
    combined = combined.drop_duplicates(
        subset=["model", "candidate_tag", "fold", "seed"], keep="first"
    )

    lines: list[str] = [
        "# Tổng hợp MAE Đợt 26 · Toàn bộ Thực nghiệm còn lại (`09, 11, 14, 17, 18, 19`) cho 7 Mô hình Baseline",
        "",
        f"- Kết quả chạy mới trên Kaggle (`99/99` notebook, `0` lỗi): **{len(ev_kag)}** dòng Eval (`0` sai lệch `eval_sha256` trên cả `9/9` cặp `fold x seed`).",
        f"- Kết quả tính offline từ `.npz` (`17/rf_blend_*` & `19_C3_Linear_Ensemble` với `33` shard `rf_refine.npz` khớp `cal_hash` & `eval_hash`): **{len(ev_off)}** dòng Eval.",
        "- Các ô đối chứng `XGBoost` (và `CatBoost | approach`) được đọc trực tiếp từ kết quả gốc Đợt `09, 11, 14, 17, 18, 19`; riêng nhánh `objective (quantile)` của `XGBoost` chạy mới bổ sung trong Đợt 26.",
        "",
    ]

    for fold_idx in (1, 2, 3):
        fold_name = f"Fold_{fold_idx}"
        f_df = combined[combined["fold"] == fold_name]
        lines.append(f"## Fold {fold_idx}")
        lines.append("")
        for sec_title, tags in SECTION_SPECS:
            lines.append(f"### Fold {fold_idx} · {sec_title}")
            lines.append("")
            lines.append(
                "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |"
            )
            lines.append("|---|---:|---:|---:|---:|---:|")
            for tag in tags:
                for model in MODELS_ORDER:
                    sub = f_df[
                        (f_df["model"] == model) & (f_df["candidate_tag"] == tag)
                    ]
                    if sub.empty and model == "XGBoost":
                        # Some 09/14/17/18 sub-variants had different XGB coverage
                        continue
                    lines.append(fmt_row(sub, f"`{model} | {tag}`"))
            lines.append("")

    # Compact summary of best equal-weight Exp 19 subset per model
    lines.extend([
        "## Tổng hợp nhanh nhóm 19 · Tổ hợp trung bình đều tốt nhất mỗi mô hình (`eq_*`, trung bình 3 seeds)",
        "",
        "| Model | Fold | Tổ hợp `eq_*` tốt nhất | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ])
    eq_sub = ev_off[ev_off["variant"] == "linear_ensemble"].copy()
    eq_only = eq_sub[eq_sub["candidate_tag"].str.startswith("eq_")].copy()
    for fold_idx in (1, 2, 3):
        fn = f"Fold_{fold_idx}"
        for model in ("LightGBM", "CatBoost", "Bi-LSTM", "PatchTST", "TFT", "ST-GNN"):
            m_df = eq_only[(eq_only["fold"] == fn) & (eq_only["model"] == model)]
            grp = m_df.groupby("candidate_tag")[
                ["mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae"]
            ].mean()
            best_tag = grp["pooled_mae"].idxmin()
            row = grp.loc[best_tag]
            lines.append(
                f"| `{model}` | {fn} | `{best_tag}` | "
                f"{row['mae_h1']:.3f} | {row['mae_h2']:.3f} | "
                f"{row['mae_h3']:.3f} | {row['mae_h4']:.3f} | "
                f"{row['pooled_mae']:.3f} |"
            )

    out_md = res_dir / "tong_hop_mae_exp26.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf8")
    print(f"Wrote {out_md} (sha_mismatches={sha_mismatches}, new_eval={len(all_new)})")


if __name__ == "__main__":
    summarize()
