# -*- coding: utf-8 -*-
"""Bo sung chinh xac 49 dong M7+ Safe Conformal (7 bien the x 7 mo hinh)
tu m7_plus_summary_12strata.csv vao experiment_log.csv (303 -> 352 dong du lieu),
dong bo giong het nhau giua DS317_R11_Nhom03_HoSoNopDoAn/06_Results va 05_Output_Cac_Notebook.
"""
from __future__ import annotations

import hashlib
import pathlib
import shutil
import pandas as pd

REPO = pathlib.Path(__file__).resolve().parents[3]
SRC_M7P = (
    REPO
    / "05_Output_Cac_Notebook"
    / "11_Phan_Tich_Bo_Sung_3Seeds"
    / "benchmark_5horizons"
    / "m7_plus_summary_12strata.csv"
)
LOG_RESULTS = REPO / "DS317_R11_Nhom03_HoSoNopDoAn" / "06_Results" / "experiment_log.csv"
LOG_NOTEBOOK = REPO / "05_Output_Cac_Notebook" / "experiment_log.csv"

VARIANT_ORDER = [
    "E0_M7_Global",
    "E0_M7_Adaptive",
    "E1_Norm_Mondrian",
    "E3_CQR_Mondrian_TripWt",
    "E4_Asym_CQR_0.030_0.070",
    "E4_Asym_Norm_0.030_0.070",
    "E5_Delayed_ACI_g0.005",
]
MODEL_ORDER = [
    "Bi-LSTM",
    "CatBoost",
    "LightGBM",
    "PatchTST",
    "ST-GNN",
    "TFT",
    "XGBoost",
]


def _sha256(fp: pathlib.Path) -> str:
    return hashlib.sha256(fp.read_bytes()).hexdigest()


def main() -> int:
    log_df = pd.read_csv(LOG_RESULTS)
    cols = list(log_df.columns)
    assert len(cols) == 21, f"Expected 21 columns, got {len(cols)}"

    # Idempotent: xoa cac dong M7_Plus_Conformal cu neu da ton tai
    base_df = log_df[log_df["Experiment"] != "M7_Plus_Conformal"].copy()
    assert len(base_df) == 303, f"Expected 303 base rows, got {len(base_df)}"

    m7p = pd.read_csv(SRC_M7P)
    m7p_idx = m7p.set_index(["Variant", "Model", "Stratum"])

    new_rows: list[dict[str, object]] = []
    for var in VARIANT_ORDER:
        for mod in MODEL_ORDER:
            r_all = m7p_idx.loc[(var, mod, "All")]
            r_le = m7p_idx.loc[(var, mod, "LE_168h")]
            r_gt = m7p_idx.loc[(var, mod, "GT_168h")]
            new_rows.append({
                "Run_Group": "11_Phan_Tich_Bo_Sung_3Seeds/M7_Plus_Safe_Conformal",
                "Experiment": "M7_Plus_Conformal",
                "Variant": var,
                "Model": mod,
                "Seeds": "42,100,999",
                "Num_Features": 20,
                "MAE_All_Mean": float(r_all["MAE_hours_mean"]),
                "MAE_All_Std": float(r_all["MAE_hours_std"]),
                "RMSE_All_Mean": float(r_all["RMSE_hours_mean"]),
                "R2_All_Mean": float(r_all["R2_mean"]),
                "AsymCost_w2_5_Mean": float(r_all["AsymCost_w2_5_mean"]),
                "Underprediction_pct_Mean": float(r_all["Underprediction_pct_mean"]),
                "Within_3h_pct_Mean": float(r_all["Within_3h_pct_mean"]),
                "PICP_90_All_Mean": float(r_all["PICP_pct_mean"]),
                "MPIW_All_Mean": float(r_all["MPIW_hours_mean"]),
                "LE168_MAE_Mean": float(r_le["MAE_hours_mean"]),
                "LE168_MAE_Std": float(r_le["MAE_hours_std"]),
                "LE168_R2_Mean": float(r_le["R2_mean"]),
                "GT168_MAE_Mean": float(r_gt["MAE_hours_mean"]),
                "Train_Sec_Mean": None,
                "Source_CSV": "11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/m7_plus_summary_12strata.csv",
            })

    assert len(new_rows) == 49, f"Expected 49 new rows, got {len(new_rows)}"
    out_df = pd.concat([base_df, pd.DataFrame(new_rows, columns=cols)], ignore_index=True)
    assert len(out_df) == 352, f"Expected 352 total rows, got {len(out_df)}"

    out_df.to_csv(LOG_RESULTS, index=False, lineterminator="\n")
    shutil.copy2(LOG_RESULTS, LOG_NOTEBOOK)

    h1 = _sha256(LOG_RESULTS)
    h2 = _sha256(LOG_NOTEBOOK)
    assert h1 == h2, "SHA-256 mismatch between experiment_log.csv copies!"

    print(f"[OK] Updated experiment_log.csv: {len(base_df)} + {len(new_rows)} = {len(out_df)} data rows")
    print(f"[OK] Identical SHA-256 across both paths: {h1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
