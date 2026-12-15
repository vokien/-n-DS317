# -*- coding: utf-8 -*-
"""Xuat bo bang tong hop chuan 5 khoang roi, M7+ (12 strata), WAPE/MASE,
do on dinh 9 luot va kiem dinh Wilcoxon-Holm tu nguon CSV Engine v2.1 3-Seed.
"""
from __future__ import annotations

import pathlib
import pandas as pd

REPO = pathlib.Path(__file__).resolve().parents[3]
SUP11 = REPO / "05_Output_Cac_Notebook" / "11_Phan_Tich_Bo_Sung_3Seeds"
BENCH5 = SUP11 / "benchmark_5horizons"
TV06 = REPO / "06_Dong_Gop_Cac_Thanh_Vien" / "Thanh_Vien_06_LeSyLiem"
OUT_TG = TV06 / "time_group_analysis"
OUT_ST = TV06 / "statistical_tests"

HORIZON_ORDER = [
    "All",
    "LE_168h",
    "H1_LE_24h",
    "H2a_24_48h",
    "H2b_48_72h",
    "H3_72_168h",
    "H4_GT_168h",
    "GT_168h",
]
STRATA_CLEAN_ORDER = [
    "All",
    "LE_168h",
    "H1_LE_24h",
    "H2a_24_48h",
    "H2b_48_72h",
    "H3_72_168h",
    "H4_GT_168h",
    "GT_168h",
    "Regime_Active",
    "Regime_Active_LE168",
    "Regime_DwellRisk",
]


def _order_cat(series: pd.Series, order: list[str]) -> pd.Series:
    mapping = {k: i for i, k in enumerate(order)}
    return series.map(lambda x: mapping.get(x, 999))


def main() -> int:
    OUT_TG.mkdir(parents=True, exist_ok=True)
    OUT_ST.mkdir(parents=True, exist_ok=True)

    b5 = pd.read_csv(BENCH5 / "benchmark_5horizons_mean_std.csv")
    w5 = pd.read_csv(BENCH5 / "benchmark_5horizons_wilcoxon_holm.csv")
    m7p = pd.read_csv(BENCH5 / "m7_plus_summary_12strata.csv")
    m7w = pd.read_csv(BENCH5 / "m7_plus_wilcoxon_holm_12strata.csv")
    wm = pd.read_csv(SUP11 / "wape_mase_summary_3seeds.csv")
    stab = pd.read_csv(SUP11 / "stability_9runs_fold_seed_3seeds.csv")

    # 1. summary_5horizons_best_by_module.csv
    idx_best = b5.groupby(["Experiment", "Variant", "Horizon"], sort=False)["MAE_hours_mean"].idxmin()
    best_df = b5.loc[idx_best, [
        "Experiment", "Variant", "Horizon", "Model", "N_mean", "Share_pct_mean",
        "MAE_hours_mean", "MAE_hours_std", "RMSE_hours_mean", "R2_mean",
        "WAPE_pct_mean", "MASE_vs_NaiveMed_mean", "Within_3h_pct_mean",
        "Underprediction_pct_mean", "AsymCost_w2_5_mean",
        "PICP_90_pct_mean", "MPIW_hours_mean", "Exp_Berth_Cost_USD_mean",
    ]].copy()
    best_df = best_df.rename(columns={"Model": "Best_MAE_Model"})
    best_df["_h_ord"] = _order_cat(best_df["Horizon"], HORIZON_ORDER)
    best_df = best_df.sort_values(["Experiment", "Variant", "_h_ord"]).drop(columns=["_h_ord"])
    best_df.to_csv(OUT_TG / "summary_5horizons_best_by_module.csv", index=False, float_format="%.4f")

    # 2. summary_5horizons_b0_vs_c3_7models.csv (B0, C2_Plus_M4_M8, C3_Full_Log1p across 7 models x 8 horizons)
    focus_vars = ["B0", "C2_Plus_M4_M8", "C3_Full_Log1p"]
    sub_b0c3 = b5[b5["Variant"].isin(focus_vars)][[
        "Experiment", "Variant", "Model", "Horizon", "N_mean", "Share_pct_mean",
        "MAE_hours_mean", "MAE_hours_std", "RMSE_hours_mean", "R2_mean",
        "WAPE_pct_mean", "MASE_vs_NaiveMed_mean", "Within_3h_pct_mean",
        "Underprediction_pct_mean", "AsymCost_w2_5_mean",
    ]].copy()
    sub_b0c3["_h_ord"] = _order_cat(sub_b0c3["Horizon"], HORIZON_ORDER)
    sub_b0c3 = sub_b0c3.sort_values(["Variant", "_h_ord", "MAE_hours_mean"]).drop(columns=["_h_ord"])
    sub_b0c3.to_csv(OUT_TG / "summary_5horizons_b0_vs_c3_7models.csv", index=False, float_format="%.4f")

    # 3. summary_m7_plus_12strata_7models.csv (11 active strata excluding deprecated 3-group horizon)
    m7p_clean = m7p[m7p["Stratum"].isin(STRATA_CLEAN_ORDER)].copy()
    m7_mean = m7p_clean.groupby(["Variant", "Stratum"], as_index=False)[[
        "PICP_pct_mean", "MPIW_hours_mean", "Med_Width_hours_mean",
        "Winkler_Score_mean", "Early_Miss_pct_mean", "Late_Miss_pct_mean",
        "Exp_Berth_Cost_USD_mean", "MAE_hours_mean", "WAPE_pct_mean",
    ]].mean()
    m7_mean["_s_ord"] = _order_cat(m7_mean["Stratum"], STRATA_CLEAN_ORDER)
    m7_mean = m7_mean.sort_values(["_s_ord", "Exp_Berth_Cost_USD_mean"]).drop(columns=["_s_ord"])
    m7_mean.to_csv(OUT_TG / "summary_m7_plus_12strata_7models.csv", index=False, float_format="%.4f")

    # 4. summary_wape_mase_stability_9runs.csv
    merged_ws = pd.merge(
        wm[[
            "Experiment", "Variant", "Model",
            "MAE_All_Mean", "All_WAPE_pct", "All_MASE_vs_NaiveMed_Stratum",
            "LE168_MAE_Mean", "LE168_WAPE_pct", "LE168_MASE_vs_NaiveMed_Stratum",
            "GT168_MAE_Mean", "GT168_WAPE_pct",
        ]],
        stab[[
            "Experiment", "Variant", "Model", "N_Runs", "Ref_Baseline",
            "MAE_All_CV_pct", "LE168_MAE_CV_pct",
            "Delta_vs_Ref_All_Mean", "Delta_vs_Ref_LE168_Mean",
            "Win_Rate_of_9_All", "Win_Rate_of_9_LE168",
        ]],
        on=["Experiment", "Variant", "Model"],
        how="left",
    )
    merged_ws.to_csv(OUT_TG / "summary_wape_mase_stability_9runs.csv", index=False, float_format="%.4f")

    # 5. wilcoxon_5horizons_executive_summary.csv
    w5["_sig9_better"] = w5["All_9_Runs_Sig_Trip_Holm"].astype(bool) & (w5["Delta_Mean"] < 0)
    w5["_sig9_worse"] = w5["All_9_Runs_Sig_Trip_Holm"].astype(bool) & (w5["Delta_Mean"] > 0)
    w_grp = w5.groupby(["Ref_Baseline", "Cand_Variant", "Metric_Mode", "Horizon"], as_index=False).agg(
        Total_Models=("Model", "count"),
        Models_Holm_Sig=("Sig_Trip_Holm_005", lambda s: int((s >= 5).sum())),
        Models_All9_Holm_Sig=("All_9_Runs_Sig_Trip_Holm", lambda s: int(s.sum())),
        Models_All9_Holm_Better=("_sig9_better", "sum"),
        Models_All9_Holm_Worse=("_sig9_worse", "sum"),
        Mean_Delta=("Delta_Mean", "mean"),
        Mean_Trip_Win_Rate_pct=("Trip_Win_Rate_avg_pct", "mean"),
        Max_Median_Holm_p=("Median_Trip_Holm_p", "max"),
    )
    w_grp["_h_ord"] = _order_cat(w_grp["Horizon"], HORIZON_ORDER)
    w_grp = w_grp.sort_values(["Ref_Baseline", "Cand_Variant", "Metric_Mode", "_h_ord"]).drop(columns=["_h_ord"])
    w_grp.to_csv(OUT_ST / "wilcoxon_5horizons_executive_summary.csv", index=False, float_format="%.6g")

    print("=== EXPORT SUMMARY STATS ===")
    print("summary_5horizons_best_by_module:", len(best_df))
    print("summary_5horizons_b0_vs_c3_7models:", len(sub_b0c3))
    print("summary_m7_plus_12strata_7models:", len(m7_mean))
    print("summary_wape_mase_stability_9runs:", len(merged_ws))
    print("wilcoxon_5horizons_executive_summary:", len(w_grp))
    print("\n--- M7+ WILCOXON TOTALS (m7_plus_wilcoxon_holm_12strata.csv) ---")
    m7_sig9 = m7w[m7w["Sig_Holm_p05_Runs"] == 9]
    print("Total rows:", len(m7w), "| All 9/9 Holm sig rows:", int(len(m7_sig9)),
          "| sig9 better (Mean_Diff_9Runs < 0):", int((m7_sig9["Mean_Diff_9Runs"] < 0).sum()),
          "| sig9 worse (Mean_Diff_9Runs > 0):", int((m7_sig9["Mean_Diff_9Runs"] > 0).sum()),
          "| >=5/9 Holm sig rows:", int((m7w["Sig_Holm_p05_Runs"] >= 5).sum()))
    print("\n--- BEST MAE PER HORIZON FOR B0 AND C3 (benchmark_5horizons_mean_std.csv) ---")
    for var in ["B0", "C2_Plus_M4_M8", "C3_Full_Log1p"]:
        print(f"[{var}]")
        sub = best_df[best_df["Variant"] == var]
        for _, r in sub.iterrows():
            print(f"  {r['Horizon']:11s} | share={r['Share_pct_mean']:6.2f}% | best={r['Best_MAE_Model']:8s} | MAE={r['MAE_hours_mean']:8.4f}h | WAPE={r['WAPE_pct_mean']:6.2f}% | Within3h={r['Within_3h_pct_mean']:5.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
