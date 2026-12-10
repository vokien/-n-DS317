"""Phan tich bo sung chuan 3-seed tu CSV va Parquet cục bo (DS317 Engine v2.1).

Sinh 4 bang so lieu thuc nghiem nhe (< 5 MB) vao thu muc
05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/:
1. m5_summary_3seeds_tables.csv
2. stability_9runs_fold_seed_3seeds.csv
3. time_group_4horizons_fold3_seed42.csv
4. wilcoxon_trip_fold3_seed42.csv
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = REPO_ROOT / "05_Output_Cac_Notebook"
MOD09_DIR = OUT_ROOT / "09_Notebook_Tach_Le_Tung_Module"
COMB10_DIR = OUT_ROOT / "10_Ket_Hop_Module_Va_Lam_Giau_3Seeds"
DEST_DIR = OUT_ROOT / "11_Phan_Tich_Bo_Sung_3Seeds"

SEEDS = (42, 100, 999)
HORIZONS = (
    "All",
    "LE_168h",
    "H1_LE_24h",
    "H2_24_72h",
    "H3_72_168h",
    "H4_GT_168h",
)


def build_m5_tables() -> pd.DataFrame:
    """Tong hop B0 + 6 bien the M5 chuan 3-seed kem delta vs Baseline B0."""
    b0_p = MOD09_DIR / "00_Baseline/results/baseline_v2_master_summary_mean_std.csv"
    m5_p = MOD09_DIR / "M5_Chon_Loc_Dac_Trung/results/m5_v2_master_summary_mean_std.csv"
    b0_df = pd.read_csv(b0_p).copy()
    m5_df = pd.read_csv(m5_p).copy()
    b0_df["Variant"] = "B0_all20_raw"

    b0_idx = b0_df.set_index("Model")
    merged = pd.concat([b0_df, m5_df], ignore_index=True)

    keep_cols = [
        "Experiment",
        "Variant",
        "Model",
        "Num_Features_mean",
        "MAE_hours_mean",
        "MAE_hours_std",
        "RMSE_hours_mean",
        "R2_mean",
        "Within_3h_pct_mean",
        "AsymCost_w2_5_mean",
        "PICP_90_pct_mean",
        "MPIW_hours_mean",
        "LE168_MAE_hours_mean",
        "LE168_MAE_hours_std",
        "LE168_RMSE_hours_mean",
        "LE168_R2_mean",
        "GT168_MAE_hours_mean",
        "Train_Sec_mean",
    ]
    out_df = merged[[c for c in keep_cols if c in merged.columns]].copy()
    out_df["Delta_MAE_All_vs_B0"] = out_df.apply(
        lambda r: r["MAE_hours_mean"] - b0_idx.loc[r["Model"], "MAE_hours_mean"],
        axis=1,
    )
    out_df["Delta_LE168_MAE_vs_B0"] = out_df.apply(
        lambda r: (
            r["LE168_MAE_hours_mean"]
            - b0_idx.loc[r["Model"], "LE168_MAE_hours_mean"]
        ),
        axis=1,
    )
    out_df["Delta_Within3h_vs_B0"] = out_df.apply(
        lambda r: (
            r["Within_3h_pct_mean"] - b0_idx.loc[r["Model"], "Within_3h_pct_mean"]
        ),
        axis=1,
    )
    out_path = DEST_DIR / "m5_summary_3seeds_tables.csv"
    out_df.to_csv(out_path, index=False, encoding="utf-8-sig")
    return out_df


def _load_09_folds(mod_name: str, run_group: str) -> pd.DataFrame:
    """Doc toan bo file *_folds.csv cua 3 seed trong mot module 09_."""
    frames = []
    res_dir = MOD09_DIR / mod_name / "results"
    for s in SEEDS:
        s_dir = res_dir / f"seed_{s}"
        if not s_dir.is_dir():
            continue
        for csv_p in sorted(s_dir.glob("*_folds.csv")):
            df = pd.read_csv(csv_p)
            df["Seed"] = s
            df["Run_Group"] = run_group
            frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def _compute_ci95_cv(series: pd.Series) -> tuple[float, float, float, float, float]:
    """Tinh Mean, Std, 95% CI (t-dist) va CV (%) cho chuoi N luot."""
    vals = pd.to_numeric(series, errors="coerce").dropna().to_numpy(dtype=float)
    n = len(vals)
    if n == 0:
        return (np.nan,) * 5
    mean_v = float(np.mean(vals))
    if n == 1:
        return mean_v, 0.0, mean_v, mean_v, 0.0
    std_v = float(np.std(vals, ddof=1))
    se_v = std_v / np.sqrt(n)
    t_crit = float(stats.t.ppf(0.975, df=n - 1))
    ci_lo = mean_v - t_crit * se_v
    ci_hi = mean_v + t_crit * se_v
    cv_pct = (std_v / abs(mean_v) * 100.0) if mean_v != 0 else np.nan
    return mean_v, std_v, ci_lo, ci_hi, cv_pct


def build_stability_9runs() -> pd.DataFrame:
    """Thong ke do on dinh 9 luot (3 Seeds x 3 Folds) tren toan bo 11 nhom."""
    frames = []
    for mod_dir in sorted(MOD09_DIR.iterdir()):
        if mod_dir.is_dir():
            df_m = _load_09_folds(mod_dir.name, f"09_Modules/{mod_dir.name}")
            if not df_m.empty:
                frames.append(df_m)

    comb_f = pd.read_csv(
        COMB10_DIR / "Ket_Hop_Module_3Seeds/results/combined_all_seeds_folds.csv"
    )
    comb_f["Run_Group"] = "10_Combined_Enrichment/Ket_Hop_Module_3Seeds"
    frames.append(comb_f)

    enr_f = pd.read_csv(
        COMB10_DIR / "Lam_Giau_3Seeds/results/enrichment_all_seeds_folds.csv"
    )
    enr_f["Run_Group"] = "10_Combined_Enrichment/Lam_Giau_3Seeds"
    frames.append(enr_f)

    all_f = pd.concat(frames, ignore_index=True)

    # Xay bang tham chieu Baseline B0 theo (Seed, Fold, Model)
    b0_f = all_f[all_f["Run_Group"] == "09_Modules/00_Baseline"].set_index(
        ["Seed", "Fold", "Model"]
    )
    ref_maps: dict[tuple[str, str, int, str, str], tuple[float, float]] = {}
    for _, r in all_f.iterrows():
        key = (
            r["Run_Group"],
            r["Variant"],
            int(r["Seed"]),
            r["Fold"],
            r["Model"],
        )
        ref_maps[key] = (float(r["MAE_hours"]), float(r["LE168_MAE_hours"]))

    internal_ref_variant = {
        "09_Modules/M1_Loc_Ngoai_Lai": "baseline",
        "09_Modules/M2_Dien_Khuyet": "V0_Baseline",
        "09_Modules/M6_Mat_Mat_Bat_Doi_Xung": "V0c_a0.0",
        "09_Modules/M7_Gom_Cum_Khoang_Sai_So": "M7_Global",
        "09_Modules/M8_Lam_Giau_Cum_Chuoi_Thoi_Gian": None,
        "10_Combined_Enrichment/Ket_Hop_Module_3Seeds": "C0_Baseline",
        "10_Combined_Enrichment/Lam_Giau_3Seeds": "EXP0_BASELINE",
    }

    rows = []
    grouped = all_f.groupby(["Run_Group", "Experiment", "Variant", "Model"], sort=True)
    for (rg, exp, var, mod), grp in grouped:
        m_all, s_all, lo_all, hi_all, cv_all = _compute_ci95_cv(grp["MAE_hours"])
        m_le, s_le, lo_le, hi_le, cv_le = _compute_ci95_cv(grp["LE168_MAE_hours"])

        deltas_all: list[float] = []
        deltas_le: list[float] = []
        ref_label = "00_Baseline/B0"

        for _, r in grp.iterrows():
            sfm = (int(r["Seed"]), r["Fold"], mod)
            if rg in internal_ref_variant:
                rv = internal_ref_variant[rg]
                if rv is None:
                    # M8 doi chieu voi EXP0_BASELINE trong Lam_Giau_3Seeds
                    r_key = (
                        "10_Combined_Enrichment/Lam_Giau_3Seeds",
                        "EXP0_BASELINE",
                        sfm[0],
                        sfm[1],
                        sfm[2],
                    )
                    ref_label = "Lam_Giau_3Seeds/EXP0_BASELINE"
                else:
                    r_key = (rg, rv, sfm[0], sfm[1], sfm[2])
                    ref_label = rv
                if r_key in ref_maps:
                    b_all, b_le = ref_maps[r_key]
                    deltas_all.append(float(r["MAE_hours"]) - b_all)
                    deltas_le.append(float(r["LE168_MAE_hours"]) - b_le)
            elif rg != "09_Modules/00_Baseline" and sfm in b0_f.index:
                b_row = b0_f.loc[sfm]
                deltas_all.append(float(r["MAE_hours"]) - float(b_row["MAE_hours"]))
                deltas_le.append(
                    float(r["LE168_MAE_hours"]) - float(b_row["LE168_MAE_hours"])
                )

        if rg == "09_Modules/00_Baseline" or (
            rg in internal_ref_variant and var == internal_ref_variant[rg]
        ):
            d_all_m = 0.0
            d_le_m = 0.0
            win_all = np.nan
            win_le = np.nan
            ref_label = "Self_Baseline"
        else:
            d_all_m = float(np.mean(deltas_all)) if deltas_all else np.nan
            d_le_m = float(np.mean(deltas_le)) if deltas_le else np.nan
            win_all = (
                int(sum(1 for d in deltas_all if d < 0.0)) if deltas_all else np.nan
            )
            win_le = int(sum(1 for d in deltas_le if d < 0.0)) if deltas_le else np.nan

        rows.append(
            {
                "Run_Group": rg,
                "Experiment": exp,
                "Variant": var,
                "Model": mod,
                "N_Runs": int(len(grp)),
                "Ref_Baseline": ref_label,
                "MAE_All_Mean": round(m_all, 6),
                "MAE_All_Std": round(s_all, 6),
                "MAE_All_CI95_Low": round(lo_all, 6),
                "MAE_All_CI95_High": round(hi_all, 6),
                "MAE_All_CV_pct": round(cv_all, 4),
                "LE168_MAE_Mean": round(m_le, 6),
                "LE168_MAE_Std": round(s_le, 6),
                "LE168_CI95_Low": round(lo_le, 6),
                "LE168_CI95_High": round(hi_le, 6),
                "LE168_MAE_CV_pct": round(cv_le, 4),
                "Delta_vs_Ref_All_Mean": (
                    round(d_all_m, 6) if pd.notna(d_all_m) else np.nan
                ),
                "Delta_vs_Ref_LE168_Mean": (
                    round(d_le_m, 6) if pd.notna(d_le_m) else np.nan
                ),
                "Win_Rate_of_9_All": win_all,
                "Win_Rate_of_9_LE168": win_le,
            }
        )

    out_df = pd.DataFrame(rows)
    out_path = DEST_DIR / "stability_9runs_fold_seed_3seeds.csv"
    out_df.to_csv(out_path, index=False, encoding="utf-8-sig")
    return out_df


def _slice_mask(y_true: np.ndarray, horizon: str) -> np.ndarray:
    """Tao mat na loc dong theo 6 tang thoi gian."""
    if horizon == "All":
        return np.ones(len(y_true), dtype=bool)
    if horizon == "LE_168h":
        return y_true <= 168.0
    if horizon == "H1_LE_24h":
        return y_true <= 24.0
    if horizon == "H2_24_72h":
        return (y_true > 24.0) & (y_true <= 72.0)
    if horizon == "H3_72_168h":
        return (y_true > 72.0) & (y_true <= 168.0)
    if horizon == "H4_GT_168h":
        return y_true > 168.0
    raise ValueError(f"Unknown horizon: {horizon}")


def _calc_metrics(
    y_t: np.ndarray, y_p: np.ndarray, lo: np.ndarray, hi: np.ndarray, total_n: int
) -> dict:
    """Tinh day du 11 chi so danh gia cho mot phan tang du lieu."""
    err = y_p - y_t
    abs_err = np.abs(err)
    n = len(y_t)
    ss_res = float(np.sum(err * err))
    mean_y = float(np.mean(y_t))
    ss_tot = float(np.sum((y_t - mean_y) ** 2))
    r2 = (1.0 - ss_res / ss_tot) if ss_tot > 0 else np.nan
    return {
        "N": int(n),
        "Share_pct": round(n / max(1, total_n) * 100.0, 4),
        "MAE": round(float(np.mean(abs_err)), 6),
        "RMSE": round(float(np.sqrt(np.mean(err * err))), 6),
        "MedAE": round(float(np.median(abs_err)), 6),
        "R2": round(r2, 6),
        "MBE": round(float(np.mean(err)), 6),
        "Underprediction_pct": round(float(np.mean(err < 0.0) * 100.0), 4),
        "Within_3h_pct": round(float(np.mean(abs_err <= 3.0) * 100.0), 4),
        "PICP_90_pct": round(
            float(np.mean((y_t >= lo) & (y_t <= hi)) * 100.0), 4
        ),
        "MPIW_hours": round(float(np.mean(hi - lo)), 4),
    }


def _holm_bonferroni(p_vals: list[float]) -> list[float]:
    """Hieu chinh Holm-Bonferroni cho danh sach p-value."""
    m = len(p_vals)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_vals), key=lambda x: (np.isnan(x[1]), x[1]))
    adj = [np.nan] * m
    prev = 0.0
    valid_n = sum(1 for _, p in indexed if not np.isnan(p))
    for rank, (orig_i, p) in enumerate(indexed):
        if np.isnan(p):
            adj[orig_i] = np.nan
            continue
        val = min(1.0, max(prev, p * (valid_n - rank)))
        adj[orig_i] = val
        prev = val
    return adj


def build_fold3_horizons_and_wilcoxon() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Phan ra 4 nhom thoi gian va kiem dinh Wilcoxon theo trip (Fold 3 Seed 42)."""
    b0_dir = MOD09_DIR / "00_Baseline/detailed_predictions/seed_42"
    m5_dir = MOD09_DIR / "M5_Chon_Loc_Dac_Trung/detailed_predictions/seed_42"
    m6_dir = MOD09_DIR / "M6_Mat_Mat_Bat_Doi_Xung/detailed_predictions/seed_42"
    c3_dir = COMB10_DIR / "Ket_Hop_Module_3Seeds/detailed_predictions/seed_42"

    b0_meta = pd.read_parquet(
        b0_dir / "eval_meta_00_baseline_b0_Fold_3.parquet",
        columns=["row_id", "trip_id", "base_date_time", "Target_Hours"],
    )
    b0_meta["dt_norm"] = pd.to_datetime(b0_meta["base_date_time"])

    c3_meta = pd.read_parquet(
        c3_dir / "eval_meta_combined_modules_c3_full_log1p_Fold_3.parquet",
        columns=["row_id", "trip_id", "base_date_time", "Target_Hours"],
    )
    c3_meta["dt_norm"] = pd.to_datetime(c3_meta["base_date_time"])

    specs = [
        ("00_Baseline", "CatBoost", b0_meta, b0_dir / "00_baseline_b0_Fold_3_CatBoost.parquet"),
        ("00_Baseline", "XGBoost", b0_meta, b0_dir / "00_baseline_b0_Fold_3_XGBoost.parquet"),
        ("00_Baseline", "LightGBM", b0_meta, b0_dir / "00_baseline_b0_Fold_3_LightGBM.parquet"),
        ("00_Baseline", "TFT", b0_meta, b0_dir / "00_baseline_b0_Fold_3_TFT.parquet"),
        ("M5_T1_all20_log1p", "CatBoost", b0_meta, m5_dir / "m5_selection_t1_all20_log1p_Fold_3_CatBoost.parquet"),
        ("M5_T1_all20_log1p", "XGBoost", b0_meta, m5_dir / "m5_selection_t1_all20_log1p_Fold_3_XGBoost.parquet"),
        ("M6_V3_a2.5", "CatBoost", b0_meta, m6_dir / "m6_asymloss_v3_a2.5_Fold_3_CatBoost.parquet"),
        ("M6_V3_a2.5", "LightGBM", b0_meta, m6_dir / "m6_asymloss_v3_a2.5_Fold_3_LightGBM.parquet"),
        ("C3_Full_Log1p", "XGBoost", c3_meta, c3_dir / "combined_modules_c3_full_log1p_Fold_3_XGBoost.parquet"),
        ("C3_Full_Log1p", "CatBoost", c3_meta, c3_dir / "combined_modules_c3_full_log1p_Fold_3_CatBoost.parquet"),
        ("C3_Full_Log1p", "LightGBM", c3_meta, c3_dir / "combined_modules_c3_full_log1p_Fold_3_LightGBM.parquet"),
    ]

    h_rows = []
    b0_cache: dict[str, pd.DataFrame] = {}
    cand_cache: list[tuple[str, str, pd.DataFrame]] = []

    for var, mod, meta_df, pq_path in specs:
        pred_df = pd.read_parquet(pq_path)
        df = meta_df.merge(pred_df, on="row_id", how="inner")
        y_t = df["y_true"].to_numpy(dtype=np.float64)
        y_p = df["y_pred"].to_numpy(dtype=np.float64)
        lo = df["lower"].to_numpy(dtype=np.float64)
        hi = df["upper"].to_numpy(dtype=np.float64)
        total_n = len(df)

        for hz in HORIZONS:
            mask = _slice_mask(y_t, hz)
            metrics = _calc_metrics(y_t[mask], y_p[mask], lo[mask], hi[mask], total_n)
            h_rows.append({"Variant": var, "Model": mod, "Horizon": hz, **metrics})

        df["abs_err"] = np.abs(y_p - y_t)
        if var == "00_Baseline" and mod in ("CatBoost", "XGBoost", "LightGBM"):
            b0_cache[mod] = df[["row_id", "trip_id", "dt_norm", "y_true", "abs_err"]]
        elif var != "00_Baseline":
            cand_cache.append((var, mod, df[["row_id", "trip_id", "dt_norm", "y_true", "abs_err"]]))

    df_hz = pd.DataFrame(h_rows)
    df_hz.to_csv(DEST_DIR / "time_group_4horizons_fold3_seed42.csv", index=False, encoding="utf-8-sig")

    # Paired Wilcoxon theo trip_id giua M5_T1 / M6_V3 / C3_Full_Log1p voi 00_Baseline
    w_rows = []
    for var, mod, df_c in cand_cache:
        df_b = b0_cache[mod]
        if var == "C3_Full_Log1p":
            paired = df_b.merge(
                df_c[["trip_id", "dt_norm", "abs_err"]],
                on=["trip_id", "dt_norm"],
                suffixes=("_base", "_cand"),
                how="inner",
            )
        else:
            paired = df_b.merge(
                df_c[["row_id", "abs_err"]],
                on="row_id",
                suffixes=("_base", "_cand"),
                how="inner",
            )

        y_arr = paired["y_true"].to_numpy(dtype=np.float64)
        for hz in HORIZONS:
            sub = paired.loc[_slice_mask(y_arr, hz), ["trip_id", "abs_err_base", "abs_err_cand"]]
            tg = sub.groupby("trip_id", as_index=False).mean()
            diff = (tg["abs_err_cand"] - tg["abs_err_base"]).to_numpy(dtype=np.float64)
            nz = diff[diff != 0.0]
            if len(nz) >= 10:
                stat_v, p_raw = stats.wilcoxon(nz, alternative="two-sided")
            else:
                stat_v, p_raw = np.nan, np.nan
            base_mae = float(sub["abs_err_base"].mean())
            cand_mae = float(sub["abs_err_cand"].mean())
            win_pct = float(np.mean(diff < 0.0) * 100.0) if len(diff) else np.nan
            w_rows.append(
                {
                    "Variant": var,
                    "Model": mod,
                    "Horizon": hz,
                    "N_Common_Rows": int(len(sub)),
                    "N_Common_Trips": int(len(tg)),
                    "Base_MAE": round(base_mae, 6),
                    "Cand_MAE": round(cand_mae, 6),
                    "Delta_MAE": round(cand_mae - base_mae, 6),
                    "Trip_Win_Rate_pct": round(win_pct, 4),
                    "Wilcoxon_stat": round(float(stat_v), 2) if pd.notna(stat_v) else np.nan,
                    "p_raw": p_raw,
                }
            )

    df_w = pd.DataFrame(w_rows)
    df_w["p_holm"] = np.nan
    for hz in HORIZONS:
        idx = df_w.index[df_w["Horizon"] == hz].tolist()
        adj = _holm_bonferroni(df_w.loc[idx, "p_raw"].tolist())
        df_w.loc[idx, "p_holm"] = adj
    df_w["Significant_p05"] = df_w["p_holm"] < 0.05
    df_w.to_csv(DEST_DIR / "wilcoxon_trip_fold3_seed42.csv", index=False, encoding="utf-8-sig")
    return df_hz, df_w


def main() -> int:
    """Chay toan bo phan tich bo sung 3-seed va in thong ke kiem chung."""
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    df_m5 = build_m5_tables()
    print(f"[OK] m5_summary_3seeds_tables.csv: {len(df_m5)} rows")
    df_st = build_stability_9runs()
    print(f"[OK] stability_9runs_fold_seed_3seeds.csv: {len(df_st)} rows")
    df_hz, df_w = build_fold3_horizons_and_wilcoxon()
    print(f"[OK] time_group_4horizons_fold3_seed42.csv: {len(df_hz)} rows")
    print(f"[OK] wilcoxon_trip_fold3_seed42.csv: {len(df_w)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
