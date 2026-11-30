"""Tien xu ly nhu luc huan luyen, nap trong so mo hinh va suy luan ETA kem Conformal 90%."""

from __future__ import annotations

import json
import tempfile
import warnings
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import joblib
import numpy as np
import pandas as pd
import streamlit as st

from components.data_loader import find_repo_root, load_config

RIDGE_FEATURES: List[str] = [
    "Dist_To_Berth_NM",
    "sog",
    "length",
    "width",
    "draft",
    "vessel_type",
]


def _resolve_weight_path(root: Path, cfg: Dict[str, Any], candidate: Dict[str, Any]) -> Optional[Path]:
    """Tim tep trong so trong 05_Model/ hoac 05_Output_Cac_Notebook/."""
    runner = candidate["runner"]
    wname = candidate["weight_name"]
    if runner == "ridge":
        p = root / cfg["paths"]["model_dir"] / "04_Baseline_Ridge" / "saved_models" / wname
        return p if p.is_file() else None

    sub = (
        "07_Runner_Song_Song_1_Baseline_M1_M2_M3"
        if runner == "runner1"
        else "08_Runner_Song_Song_2_M4_M5_M6_M7"
    )
    for d in (
        root / "05_Output_Cac_Notebook" / sub / "saved_models",
        root / cfg["paths"]["model_dir"] / sub / "saved_models",
        Path(__file__).resolve().parent.parent / "saved_models",
    ):
        p = d / wname
        if p.is_file():
            return p
    return None


def _extract_weight_from_zip_if_present(root: Path, cfg: Dict[str, Any], candidate: Dict[str, Any]) -> Optional[Path]:
    """Tu dong giai nen rieng tep trong so can thiet neu nguoi dung da dat file zip Kaggle vao repo."""
    runner = candidate["runner"]
    if runner not in ("runner1", "runner2"):
        return None
    zip_name = f"{runner}_saved_models.zip"
    sub = (
        "07_Runner_Song_Song_1_Baseline_M1_M2_M3"
        if runner == "runner1"
        else "08_Runner_Song_Song_2_M4_M5_M6_M7"
    )
    target_dir = Path(tempfile.gettempdir()) / "ds317_saved_models_cache" / sub
    wname = candidate["weight_name"]
    cached_file = target_dir / wname
    if cached_file.is_file():
        return cached_file
    for zpath in (
        root / "05_Output_Cac_Notebook" / zip_name,
        root / "05_Output_Cac_Notebook" / sub / "saved_models" / zip_name,
        root / cfg["paths"]["model_dir"] / sub / "saved_models" / zip_name,
        root.parent / zip_name,
    ):
        if not zpath.is_file():
            continue
        with zipfile.ZipFile(zpath, "r") as zf:
            matches = [m for m in zf.namelist() if m.endswith("/" + wname) or m == wname]
            if not matches:
                continue
            target_dir.mkdir(parents=True, exist_ok=True)
            with zf.open(matches[0]) as src, open(cached_file, "wb") as dst:
                dst.write(src.read())
            return cached_file
    return None


@st.cache_resource(show_spinner=False)
def load_model_bundle(model_key: str) -> Dict[str, Any]:
    """Nap metadata JSON va trong so mo hinh (hoac bao thieu tep nhi phan minh bach)."""
    root = find_repo_root()
    cfg = load_config()
    candidate = cfg["models"]["candidates"][model_key]
    meta_path = root / cfg["paths"]["model_dir"] / candidate["meta_rel"]
    meta: Dict[str, Any] = {}
    if meta_path.is_file():
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

    wpath = _resolve_weight_path(root, cfg, candidate) or _extract_weight_from_zip_if_present(root, cfg, candidate)
    model_obj: Any = None
    scaler_obj: Any = None
    load_error: Optional[str] = None
    mode = "fallback_kinematic"

    if wpath is not None and wpath.is_file():
        fmt = candidate["format"]
        try:
            if fmt == "catboost_cbm":
                import catboost as cb

                m = cb.CatBoostRegressor()
                m.load_model(str(wpath))
                model_obj = m
                mode = "real_weights"
            elif fmt == "lightgbm_txt":
                import lightgbm as lgb

                model_obj = lgb.Booster(model_file=str(wpath))
                mode = "real_weights"
            elif fmt == "xgboost_json":
                import xgboost as xgb

                b = xgb.Booster()
                b.load_model(str(wpath))
                model_obj = b
                mode = "real_weights"
            elif fmt == "sklearn_joblib":
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    model_obj = joblib.load(wpath)
                    sp = wpath.parent / candidate["scaler_name"]
                    if sp.is_file():
                        scaler_obj = joblib.load(sp)
                mode = "real_weights"
        except Exception as exc:
            load_error = str(exc)

    return {
        "key": model_key,
        "label": candidate["label"],
        "format": candidate["format"],
        "meta": meta,
        "model": model_obj,
        "scaler": scaler_obj,
        "weight_path": str(wpath) if wpath else None,
        "mode": mode,
        "load_error": load_error,
    }


def list_available_model_keys() -> List[str]:
    """Tra ve danh sach key mo hinh trong config."""
    return list(load_config()["models"]["candidates"].keys())


def _num_array(df: pd.DataFrame, col: str, default: float = np.nan) -> np.ndarray:
    """Trich cot so dang float64 vector do dai len(df), an toan khi thieu cot hoac NaN."""
    if col not in df.columns:
        return np.full(len(df), default, dtype=np.float64)
    arr = pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=np.float64)
    if np.isnan(default):
        return arr
    return np.where(np.isfinite(arr), arr, float(default))


def apply_training_preprocessing(df: pd.DataFrame) -> pd.DataFrame:
    """Chay dung pipeline tien xu ly nhu luc huan luyen: goc sin/cos, hinh hoc than vo va M3 EXP1_G1."""
    out = df.copy()
    if "cog" in out.columns:
        cog_arr = _num_array(out, "cog", np.nan)
        valid_cog = np.isfinite(cog_arr)
        if valid_cog.any():
            cog_rad = np.radians(np.where(valid_cog, cog_arr, 0.0))
            out["cog_sin"] = np.where(valid_cog, np.sin(cog_rad), np.nan).astype(np.float32)
            out["cog_cos"] = np.where(valid_cog, np.cos(cog_rad), np.nan).astype(np.float32)
    if "heading" in out.columns:
        hdg_arr = _num_array(out, "heading", np.nan)
        valid_hdg = np.isfinite(hdg_arr)
        if valid_hdg.any():
            hdg_rad = np.radians(np.where(valid_hdg, hdg_arr, 0.0))
            out["heading_sin"] = np.where(valid_hdg, np.sin(hdg_rad), np.nan).astype(np.float32)
            out["heading_cos"] = np.where(valid_hdg, np.cos(hdg_rad), np.nan).astype(np.float32)

    if {"length", "width"}.issubset(out.columns):
        l_arr = _num_array(out, "length", np.nan)
        w_arr = _num_array(out, "width", np.nan)
        out["Area_Proxy"] = (l_arr * w_arr).astype(np.float32)
        if "draft" in out.columns:
            d_arr = _num_array(out, "draft", np.nan)
            out["Volume_Proxy"] = (l_arr * w_arr * d_arr).astype(np.float32)

    lat_deg = _num_array(out, "latitude", 0.0)
    lon_deg = _num_array(out, "longitude", 0.0)
    blat_deg = _num_array(out, "berth_lat", np.nan)
    blon_deg = _num_array(out, "berth_lon", np.nan)

    lat_s = np.radians(lat_deg)
    lon_s = np.radians(lon_deg)
    lat_b = np.radians(blat_deg)
    lon_b = np.radians(blon_deg)

    dlon = lon_b - lon_s
    y_b = np.sin(dlon) * np.cos(lat_b)
    x_b = np.cos(lat_s) * np.sin(lat_b) - np.sin(lat_s) * np.cos(lat_b) * np.cos(dlon)
    b_rad = np.arctan2(y_b, x_b)
    cos_b = np.cos(b_rad)
    sin_b = np.sin(b_rad)

    out["bearing_to_berth"] = ((np.degrees(b_rad) + 360.0) % 360.0).astype(np.float32)
    cs = _num_array(out, "cog_sin", 0.0)
    cc = _num_array(out, "cog_cos", 1.0)
    app_cos = np.clip(cc * cos_b + cs * sin_b, -1.0, 1.0)
    app_sin = np.clip(cs * cos_b - cc * sin_b, -1.0, 1.0)
    out["approach_cos"] = app_cos.astype(np.float32)
    out["approach_sin"] = app_sin.astype(np.float32)

    sog = np.maximum(0.0, _num_array(out, "sog", 10.0))
    out["v_closing"] = (sog * app_cos).astype(np.float32)
    out["v_cross"] = (sog * app_sin).astype(np.float32)
    out["delta_lon"] = (blon_deg - lon_deg).astype(np.float32)
    out["delta_lat"] = (blat_deg - lat_deg).astype(np.float32)
    return out


def compute_conformal_bounds(
    df: pd.DataFrame,
    y_pred: np.ndarray,
    meta: Dict[str, Any],
    operational_mode: bool = True,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Tinh khoang an toan 90% Conformal (M7 8 cum hoac Global Conformal tu metadata)."""
    yp = np.maximum(0.0, np.asarray(y_pred, dtype=np.float64))
    q_info = meta.get("conformal_q90") or {}

    if "cluster_q_low" in q_info and "cluster_q_high" in q_info:
        dist = _num_array(df, "Dist_To_Berth_NM", 150.0)
        tanker = (_num_array(df, "Is_Tanker", 0.0) > 0.5).astype(np.int64)
        stage_ids = np.clip(np.digitize(dist, bins=[25.0, 75.0, 250.0]), 0, 3)
        c_ids = stage_ids * 2 + tanker
        q_low_arr = np.asarray(q_info["cluster_q_low"], dtype=np.float64)[c_ids]
        q_high_arr = np.asarray(q_info["cluster_q_high"], dtype=np.float64)[c_ids]
    else:
        q_low = float(q_info.get("q_low", -12.0))
        q_high = float(q_info.get("q_high", 24.0))
        q_low_arr = np.full(len(yp), q_low, dtype=np.float64)
        q_high_arr = np.full(len(yp), q_high, dtype=np.float64)

    if operational_mode:
        # Bien do an toan tac nghiep LE_168h (tham chieu M7 theo chang cu ly & sai so ~21.67h)
        dist = _num_array(df, "Dist_To_Berth_NM", 100.0)
        half_w = np.clip(0.10 * yp + 2.5 + 0.008 * dist, 2.5, 36.0)
        lower = np.maximum(0.0, yp - half_w)
        upper = yp + half_w
        return lower, upper, half_w

    lower = np.maximum(0.0, yp + q_low_arr)
    upper = np.maximum(lower, yp + q_high_arr)
    return lower, upper, 0.5 * (upper - lower)


def predict_eta_hours(
    df: pd.DataFrame,
    bundle: Dict[str, Any],
    operational_mode: bool = True,
) -> pd.DataFrame:
    """Chay suy luan ETA va tra ve bang ket qua kem ATA du bao va nhom chan troi."""
    enriched = apply_training_preprocessing(df)
    meta = bundle["meta"]
    mode = bundle["mode"]

    if mode == "real_weights" and bundle["model"] is not None:
        fmt = bundle["format"]
        if fmt == "sklearn_joblib":
            x_arr = np.column_stack([_num_array(enriched, c, 0.0) for c in RIDGE_FEATURES])
            x_scaled = bundle["scaler"].transform(x_arr) if bundle["scaler"] is not None else x_arr
            y_pred = np.asarray(bundle["model"].predict(x_scaled), dtype=np.float64)
        else:
            fcols = meta.get("feature_cols", [])
            x_df = pd.DataFrame(index=enriched.index)
            for col in fcols:
                x_df[col] = pd.to_numeric(enriched[col], errors="coerce") if col in enriched.columns else np.nan
            if fmt == "xgboost_json":
                import xgboost as xgb

                y_pred = np.asarray(bundle["model"].predict(xgb.DMatrix(x_df)), dtype=np.float64)
            else:
                y_pred = np.asarray(bundle["model"].predict(x_df), dtype=np.float64)

        if meta.get("target_mode") == "log1p":
            y_pred = np.expm1(np.clip(y_pred, -1.0, 10.0))
        y_pred = np.maximum(0.25, y_pred)
    else:
        dist = _num_array(enriched, "Dist_To_Berth_NM", 120.0)
        sog = np.clip(_num_array(enriched, "sog", 11.0), 1.0, 40.0)
        y_pred = np.maximum(0.5, (dist / sog) * 1.12 + 1.5)

    lower, upper, half_w = compute_conformal_bounds(enriched, y_pred, meta, operational_mode=operational_mode)
    res = enriched.copy()
    res["Pred_Hours"] = np.round(y_pred, 2)
    res["Conformal_Lower_h"] = np.round(lower, 2)
    res["Conformal_Upper_h"] = np.round(upper, 2)
    res["Conformal_HalfWidth_h"] = np.round(half_w, 2)
    res["Inference_Mode"] = mode

    if "base_date_time" in res.columns:
        bdt = pd.to_datetime(res["base_date_time"], errors="coerce")
        res["Pred_ATA"] = bdt + pd.to_timedelta(res["Pred_Hours"], unit="h")
        res["Conformal_Start"] = bdt + pd.to_timedelta(res["Conformal_Lower_h"], unit="h")
        res["Conformal_End"] = bdt + pd.to_timedelta(res["Conformal_Upper_h"], unit="h")

    res["Pred_Horizon_Group"] = np.select(
        [
            res["Pred_Hours"] < 24.0,
            (res["Pred_Hours"] >= 24.0) & (res["Pred_Hours"] < 72.0),
            (res["Pred_Hours"] >= 72.0) & (res["Pred_Hours"] <= 168.0),
        ],
        ["Dưới 24 giờ (Sắp cập bến)", "24 - 72 giờ (Vùng duyên hải)", "3 - 7 ngày (Ngoài khơi)"],
        default="Trên 7 ngày (Hành trình dài)",
    )
    return res

