"""Tien ich nap du lieu AIS, DAMA, experiment_log 3-seed va drift PSI/JSD."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd
import streamlit as st
import yaml

HORIZON_LABELS: Tuple[str, ...] = (
    "Trong 24 giờ (<= 24h)",
    "24 - 48 giờ",
    "48 - 72 giờ",
    "3 - 7 ngày (72h - 168h)",
    "Trên 7 ngày (> 168h)",
)


def classify_horizon_hours(hours: pd.Series) -> np.ndarray:
    """Phan loai thoi gian con lai den ben theo 5 khoang roi dong ben phai: [0,24], (24,48], (48,72], (72,168], >168."""
    h = pd.to_numeric(hours, errors="coerce")
    return np.select(
        [
            h <= 24.0,
            (h > 24.0) & (h <= 48.0),
            (h > 48.0) & (h <= 72.0),
            (h > 72.0) & (h <= 168.0),
        ],
        [
            HORIZON_LABELS[0],
            HORIZON_LABELS[1],
            HORIZON_LABELS[2],
            HORIZON_LABELS[3],
        ],
        default=HORIZON_LABELS[4],
    )


def find_repo_root() -> Path:
    """Xac dinh thu muc goc repo hoac thu muc DS317_R11_Nhom03_HoSoNopDoAn."""
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        if (parent / "DS317_R11_Nhom03_HoSoNopDoAn").is_dir():
            return parent
    for parent in [here.parent, *here.parents]:
        if (parent / "05_Model").is_dir() and (parent / "06_Results").is_dir():
            return parent
    return here.parents[2]


def resolve_repo_path(rel_path: str) -> Path:
    """Phan giai duong dan tuong doi an toan khi chay trong repo hay ho so nop."""
    root = find_repo_root()
    p = root / rel_path
    if p.exists():
        return p
    prefix = "DS317_R11_Nhom03_HoSoNopDoAn/"
    if rel_path.startswith(prefix):
        alt = root / rel_path[len(prefix):]
        if alt.exists():
            return alt
    return p


@st.cache_resource
def load_config() -> Dict[str, Any]:
    """Doc tep config.yaml trong thu muc ung dung."""
    cfg_path = Path(__file__).resolve().parent.parent / "config.yaml"
    with open(cfg_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def anonymize_mmsi(mmsi_val: Any) -> str:
    """An danh MMSI mot chieu sang Vessel_Hash_ID theo Luat 91/2025/QH15."""
    raw = str(mmsi_val).strip()
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:8].upper()
    return f"VSL-{digest}"


def safe_col_scalar(df: pd.DataFrame, col: str, default: float) -> float:
    """Doc gia tri so an toan tu dong dau tien cua DataFrame ma khong loi khi thieu cot."""
    if col not in df.columns or df.empty:
        return float(default)
    val = pd.to_numeric(df[col], errors="coerce").iloc[0]
    return float(default) if pd.isna(val) else float(val)


def prepare_ais_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Chuan hoa kieu du lieu va bo sung cot hien thi cho giao dien dieu do."""
    out = df.copy().reset_index(drop=True)
    for col in ("base_date_time", "ata_time"):
        if col in out.columns:
            out[col] = pd.to_datetime(out[col], errors="coerce", utc=False)

    if "mmsi" in out.columns:
        out["Vessel_Hash_ID"] = out["mmsi"].map(anonymize_mmsi)
    elif "Vessel_Hash_ID" not in out.columns:
        out["Vessel_Hash_ID"] = [f"VSL-{i:06d}" for i in range(len(out))]

    if "Is_Tanker" in out.columns:
        out["Vessel_Group"] = np.where(
            pd.to_numeric(out["Is_Tanker"], errors="coerce").fillna(0) > 0.5,
            "Tàu dầu (80-89)",
            "Tàu hàng (70-79)",
        )
    else:
        out["Vessel_Group"] = "Tàu hàng (70-79)"

    if "Target_Hours" in out.columns:
        out["Horizon_Group"] = classify_horizon_hours(out["Target_Hours"])
    return out


@st.cache_data(show_spinner=False)
def load_demo_dataset() -> Tuple[pd.DataFrame, str]:
    """Nap bo du lieu mau demo_sample_3000 (ban Q4 sach, khong ro ri)."""
    root = find_repo_root()
    app_dir = Path(__file__).resolve().parent.parent
    cfg = load_config()
    candidates = [
        app_dir / cfg["paths"].get("local_demo_parquet", "data/demo_sample_3000.parquet"),
        app_dir / cfg["paths"].get("local_demo_csv", "data/demo_sample_3000.csv"),
        resolve_repo_path(cfg["paths"]["demo_parquet"]),
        resolve_repo_path(cfg["paths"]["demo_csv"]),
    ]
    for fpath in candidates:
        if not fpath.is_file():
            continue
        df = pd.read_parquet(fpath) if fpath.suffix == ".parquet" else pd.read_csv(fpath)
        try:
            rel = str(fpath.relative_to(root))
        except ValueError:
            rel = str(fpath)
        return prepare_ais_dataframe(df), rel
    raise FileNotFoundError("Khong tim thay demo_sample_3000.parquet hoac .csv!")


def load_uploaded_ais(uploaded_file: Any) -> pd.DataFrame:
    """Nap tep CSV hoac Parquet do dieu do vien tai len tu sidebar."""
    name = getattr(uploaded_file, "name", "").lower()
    df = pd.read_parquet(uploaded_file) if name.endswith(".parquet") else pd.read_csv(uploaded_file)
    return prepare_ais_dataframe(df)


@st.cache_data(show_spinner=False)
def load_dama_tables() -> Dict[str, pd.DataFrame]:
    """Nap toan bo bang so lieu DAMA 6 chieu, tuong quan va EDA da chuan hoa."""
    dama_root = resolve_repo_path(load_config()["paths"]["dama_dir"])
    files = {
        "dama_comp": dama_root / "DAMA" / "dama_comparison_raw_vs_prep27.csv",
        "dama_prep_q": dama_root / "DAMA" / "dama_prep27_by_quarter.csv",
        "dama_raw_q": dama_root / "DAMA" / "dama_raw_by_quarter.csv",
        "corr": dama_root / "CORRELATION" / "target_correlations_raw_vs_prep27.csv",
        "horizon": dama_root / "EDA" / "target_horizon_breakdown_raw_vs_prep27.csv",
        "dist_sample": dama_root / "EDA" / "sample_target_by_distance_prep27.csv",
        "missing": dama_root / "DICTIONARY" / "missing_comparison_raw_vs_prep27.csv",
    }
    return {k: (pd.read_csv(p) if p.is_file() else pd.DataFrame()) for k, p in files.items()}


@st.cache_data(show_spinner=False)
def load_ablation_summaries() -> Dict[str, pd.DataFrame]:
    """Nap nhat ky thuc nghiem chuan 3-seed tu 06_Results/experiment_log.csv."""
    cfg = load_config()
    exp_p = resolve_repo_path(
        cfg["paths"].get("experiment_log_csv", "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/experiment_log.csv")
    )
    if exp_p.is_file():
        return {"experiment_log": pd.read_csv(exp_p)}
    return {"experiment_log": pd.DataFrame()}


@st.cache_data(show_spinner=False)
def load_drift_table() -> pd.DataFrame:
    """Nap bang giam sat troi phan phoi PSI & JSD (Q1 vs Q4)."""
    cfg = load_config()
    p = resolve_repo_path(
        cfg["paths"].get(
            "drift_csv",
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/drift_monitoring_psi_jsd_3seeds.csv",
        )
    )
    return pd.read_csv(p) if p.is_file() else pd.DataFrame()


@st.cache_data(show_spinner=False)
def load_wilcoxon_summary() -> pd.DataFrame:
    """Nap bang tong hop kiem dinh Wilcoxon 35 cap x 7 mo hinh x 9 luot x 6 tang."""
    candidates = [
        resolve_repo_path(
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv"
        ),
        resolve_repo_path(
            "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv"
        ),
    ]
    for p in candidates:
        if p.is_file():
            return pd.read_csv(p)
    return pd.DataFrame()


@st.cache_data(show_spinner=False)
def load_shap_3m_tables() -> Dict[str, pd.DataFrame]:
    """Nap bang kiem dinh cong tinh va xep hang SHAP toan tap Eval Fold 3 (~3.48M dong)."""
    roots = [
        resolve_repo_path(
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m"
        ),
        resolve_repo_path(
            "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m"
        ),
    ]
    base_dir = next((r for r in roots if r.is_dir()), None)
    if base_dir is None:
        return {"additivity": pd.DataFrame(), "ranking": pd.DataFrame()}
    add_p = base_dir / "shap_additivity_check_all12_2models.csv"
    rank_p = base_dir / "shap_feature_ranking_all12_2models.csv"
    return {
        "additivity": pd.read_csv(add_p) if add_p.is_file() else pd.DataFrame(),
        "ranking": pd.read_csv(rank_p) if rank_p.is_file() else pd.DataFrame(),
    }


def _load_first_existing_csv(rel_candidates: list[str]) -> pd.DataFrame:
    """Doc CSV dau tien ton tai trong danh sach duong dan tuong doi."""
    for rel in rel_candidates:
        p = resolve_repo_path(rel)
        if p.is_file():
            return pd.read_csv(p)
    return pd.DataFrame()


@st.cache_data(show_spinner=False)
def load_m7_plus_tables() -> Dict[str, pd.DataFrame]:
    """Nap bang tong hop 7 mo hinh M7+ 3-Seed va bang kiem dinh Wilcoxon Holm."""
    cfg = load_config()
    return {
        "summary": _load_first_existing_csv([
            cfg["paths"].get("m7_plus_summary_csv", ""),
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_summary_mean_std.csv",
            "05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_summary_mean_std.csv",
        ]),
        "evidence": _load_first_existing_csv([
            "05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/m7_plus_bang_chung_cai_thien.csv",
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/results/m7_plus_bang_chung_cai_thien_7models_3seeds.csv",
        ]),
        "wilcoxon": _load_first_existing_csv([
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_wilcoxon_summary.csv",
            "05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_wilcoxon_summary.csv",
        ]),
    }


@st.cache_data(show_spinner=False)
def load_acctempo_and_wape_tables() -> Dict[str, pd.DataFrame]:
    """Nap bang AccTEMPO (4 lop <24h..>168h) va WAPE/MASE 303 dong Engine v2.1."""
    cfg = load_config()
    return {
        "acctempo": _load_first_existing_csv([
            cfg["paths"].get("acctempo_summary_csv", ""),
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/acctempo_diagnostic_summary.csv",
            "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/acctempo_diagnostic_summary.csv",
        ]),
        "wape_mase": _load_first_existing_csv([
            cfg["paths"].get("wape_mase_csv", ""),
            "DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/wape_mase_summary_3seeds.csv",
            "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wape_mase_summary_3seeds.csv",
        ]),
    }
