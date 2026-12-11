"""Tien ich nap du lieu AIS, so lieu DAMA, bang ket qua Engine v2 va an danh MMSI."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd
import streamlit as st
import yaml

HORIZON_LABELS: Tuple[str, ...] = (
    "Dưới 24 giờ (< 24h)",
    "24 - 48 giờ",
    "48 - 72 giờ",
    "3 - 7 ngày (72h - 168h)",
    "Trên 7 ngày (> 168h)",
)


def classify_horizon_hours(hours: pd.Series) -> np.ndarray:
    """Phan loai thoi gian con lai den ben theo 5 khung gio chi tiet (gom moc 24h va 48h)."""
    h = pd.to_numeric(hours, errors="coerce")
    return np.select(
        [
            h < 24.0,
            (h >= 24.0) & (h < 48.0),
            (h >= 48.0) & (h < 72.0),
            (h >= 72.0) & (h <= 168.0),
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
    """Xac dinh thu muc goc repo DS317 dua tren DS317_R11_Nhom03_HoSoNopDoAn."""
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        if (parent / "DS317_R11_Nhom03_HoSoNopDoAn").is_dir():
            return parent
    return here.parents[2]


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
    out = df.copy()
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
    """Nap bo du lieu mau demo_sample_3000 (uu tien ban moi nhat trong Thanh_Vien_02_DoVanLoc/data/)."""
    root = find_repo_root()
    app_dir = Path(__file__).resolve().parent.parent
    cfg = load_config()
    candidates = [
        app_dir / cfg["paths"].get("local_demo_parquet", "data/demo_sample_3000.parquet"),
        app_dir / cfg["paths"].get("local_demo_csv", "data/demo_sample_3000.csv"),
        root / cfg["paths"]["demo_parquet"],
        root / cfg["paths"]["demo_csv"],
    ]
    for fpath in candidates:
        if not fpath.is_file():
            continue
        df = pd.read_parquet(fpath) if fpath.suffix == ".parquet" else pd.read_csv(fpath)
        return prepare_ais_dataframe(df), str(fpath.relative_to(root))
    raise FileNotFoundError("Khong tim thay demo_sample_3000.parquet hoac .csv!")


def load_uploaded_ais(uploaded_file: Any) -> pd.DataFrame:
    """Nap tep CSV hoac Parquet do dieu do vien tai len tu sidebar."""
    name = getattr(uploaded_file, "name", "").lower()
    df = pd.read_parquet(uploaded_file) if name.endswith(".parquet") else pd.read_csv(uploaded_file)
    return prepare_ais_dataframe(df)


@st.cache_data(show_spinner=False)
def load_dama_tables() -> Dict[str, pd.DataFrame]:
    """Nap toan bo bang so lieu DAMA 6 chieu, tuong quan va EDA da chuan hoa."""
    root = find_repo_root()
    dama_root = root / load_config()["paths"]["dama_dir"]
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
    """Nap bang tong hop ket qua thuc nghiem Runner 1 va Runner 2 trong Runner_v2."""
    root = find_repo_root()
    v2_dir = root / load_config()["paths"]["results_v2_dir"]
    r1 = v2_dir / "runner1_master_summary.csv"
    r2 = v2_dir / "runner2_master_summary.csv"
    return {
        "runner1": pd.read_csv(r1) if r1.is_file() else pd.DataFrame(),
        "runner2": pd.read_csv(r2) if r2.is_file() else pd.DataFrame(),
    }

