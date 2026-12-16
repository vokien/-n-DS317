"""Tien xu ly nhu luc huan luyen (57 dac trung + M8), nap trong so 3-seed va Conformal M7+."""

from __future__ import annotations

import json
import warnings
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import joblib
import numpy as np
import pandas as pd
import streamlit as st

from components.data_loader import load_config, resolve_repo_path

RIDGE_FEATURES: List[str] = [
    "Dist_To_Berth_NM",
    "sog",
    "length",
    "width",
    "draft",
    "vessel_type",
]

M8_CLUSTER_INPUT_COLS: List[str] = [
    "sog",
    "Dist_To_Berth_NM",
    "draft",
    "Area_Proxy",
    "cog_sin",
    "cog_cos",
    "abs_delta_heading",
    "sog_roll_mean_5",
]

FORMAT_TO_CAL_MODEL: Dict[str, str] = {
    "catboost_cbm": "CatBoost",
    "xgboost_json": "XGBoost",
    "lightgbm_txt": "LightGBM",
    "sklearn_joblib": "CatBoost",
}


def _resolve_meta_path(cfg: Dict[str, Any], candidate: Dict[str, Any]) -> Optional[Path]:
    """Tim tep metadata JSON trong 05_Model/Engine_v2_1_3Seeds/ hoac 04_Baseline_Ridge/."""
    base_key = "ridge_dir" if candidate["format"] == "sklearn_joblib" else "model_dir"
    base_rel = cfg["paths"][base_key]
    p = resolve_repo_path(f"{base_rel}/{candidate['meta_rel']}")
    return p if p.is_file() else None


def _resolve_weight_path(cfg: Dict[str, Any], candidate: Dict[str, Any]) -> Optional[Path]:
    """Tim tep trong so 3-seed trong 05_Model/Engine_v2_1_3Seeds/ hoac saved_models/ cuc bo."""
    wname = candidate["weight_name"]
    if candidate["format"] == "sklearn_joblib":
        ridge_base = cfg["paths"]["ridge_dir"]
        p = resolve_repo_path(f"{ridge_base}/{candidate['weight_rel']}")
        return p if p.is_file() else None

    model_base = cfg["paths"]["model_dir"]
    p1 = resolve_repo_path(f"{model_base}/{candidate['weight_rel']}")
    if p1.is_file():
        return p1

    p_local = Path(__file__).resolve().parent.parent / "saved_models" / wname
    return p_local if p_local.is_file() else None


def _resolve_preproc_path(cfg: Dict[str, Any], candidate: Dict[str, Any]) -> Optional[Path]:
    """Tim tep preprocessor .joblib (neu mo hinh dung M2/M8 state)."""
    pre_rel = candidate.get("preprocessor_rel")
    pre_name = candidate.get("preprocessor_name")
    if pre_rel:
        model_base = cfg["paths"]["model_dir"]
        p1 = resolve_repo_path(f"{model_base}/{pre_rel}")
        if p1.is_file():
            return p1
    if pre_name:
        p_local = Path(__file__).resolve().parent.parent / "saved_models" / pre_name
        if p_local.is_file():
            return p_local
    return None


@st.cache_resource(show_spinner=False)
def load_m7_plus_calibrator(
    cal_rel: Optional[str] = None,
    cal_name: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Nap bo hieu chuan M7+ 3-Seed (Aux regime p_dwell, scale sigma & E4_Asym_Norm)."""
    cfg = load_config()
    model_base = cfg["paths"]["model_dir"]
    resolved_rel = cal_rel or cfg["paths"].get(
        "calibrator_rel",
        "09_Modules/M7_Plus_Conformal_3Seeds/parameters/m7_plus_demo_calibrator_seed42_fold3.joblib",
    )
    resolved_name = cal_name or cfg["paths"].get(
        "calibrator_name", "m7_plus_demo_calibrator_seed42_fold3.joblib"
    )

    candidates = [
        resolve_repo_path(f"{model_base}/{resolved_rel}"),
        resolve_repo_path(f"05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/parameters/{resolved_name}"),
        Path(__file__).resolve().parent.parent / "saved_models" / resolved_name,
    ]
    for p in candidates:
        if p.is_file():
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    return joblib.load(p)
            except Exception:
                continue
    return None


@st.cache_resource(show_spinner=False)
def load_model_bundle(model_key: str) -> Dict[str, Any]:
    """Nap metadata JSON, preprocessor state va trong so mo hinh 3-seed."""
    cfg = load_config()
    candidate = cfg["models"]["candidates"][model_key]
    meta_path = _resolve_meta_path(cfg, candidate)
    meta: Dict[str, Any] = {}
    if meta_path is not None:
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

    preproc_state: Optional[Dict[str, Any]] = None
    pre_path = _resolve_preproc_path(cfg, candidate)
    if pre_path is not None:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                preproc_state = joblib.load(pre_path)
        except Exception:
            preproc_state = None

    wpath = _resolve_weight_path(cfg, candidate)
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

                model_str = Path(wpath).read_text(encoding="utf-8")
                model_obj = lgb.Booster(model_str=model_str)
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
        "preproc_state": preproc_state,
        "calibrator_rel": candidate.get("calibrator_rel"),
        "calibrator_name": candidate.get("calibrator_name"),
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


def _fill_m2_hull_and_angles(out: pd.DataFrame, m2_state: Optional[Dict[str, Any]]) -> None:
    """Dien khuyet than vo M2 (cascade_3level median) va chuan hoa sin/cos."""
    g_meds = (m2_state or {}).get("global_medians") or {}
    defaults = {"length": 200.0, "width": 32.0, "draft": 8.9}
    for col, fallback_val in defaults.items():
        fill_v = float(g_meds.get(col, fallback_val))
        arr = _num_array(out, col, np.nan)
        bad = (~np.isfinite(arr)) | (arr <= 0.0)
        if col == "draft":
            bad = bad | (arr > 25.5)
        if bad.any():
            arr[bad] = fill_v
            out[col] = arr.astype(np.float32)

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


def _compute_m3_features(out: pd.DataFrame) -> None:
    """Tinh 20 dac trung Module M3 (Nhom 1..5 nhan qua theo trip_id)."""
    n_rows = len(out)
    lat_s = np.radians(_num_array(out, "latitude", 0.0))
    lon_s = np.radians(_num_array(out, "longitude", 0.0))
    lat_b = np.radians(_num_array(out, "berth_lat", np.nan))
    lon_b = np.radians(_num_array(out, "berth_lon", np.nan))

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
    out["delta_lon"] = (_num_array(out, "berth_lon", np.nan) - _num_array(out, "longitude", 0.0)).astype(np.float32)
    out["delta_lat"] = (_num_array(out, "berth_lat", np.nan) - _num_array(out, "latitude", 0.0)).astype(np.float32)

    hs = _num_array(out, "heading_sin", 0.0)
    hc = _num_array(out, "heading_cos", 1.0)
    out["drift_cos"] = np.clip(cc * hc + cs * hs, -1.0, 1.0).astype(np.float32)
    out["drift_sin"] = np.clip(cs * hc - cc * hs, -1.0, 1.0).astype(np.float32)

    len_a = np.maximum(1.0, _num_array(out, "length", 200.0))
    wid_a = np.maximum(1.0, _num_array(out, "width", 32.0))
    drf_a = np.maximum(0.1, _num_array(out, "draft", 8.9))
    out["Area_Proxy"] = (len_a * wid_a).astype(np.float32)
    out["Volume_Proxy"] = (len_a * wid_a * drf_a).astype(np.float32)
    out["wetted_surface_proxy"] = (len_a * (2.0 * drf_a + wid_a)).astype(np.float32)
    out["slenderness_ratio"] = (len_a / np.sqrt(np.maximum(wid_a * drf_a, 0.1))).astype(np.float32)
    out["block_draft_ratio"] = (drf_a / np.sqrt(np.maximum(len_a * wid_a, 1.0))).astype(np.float32)

    dist = np.maximum(0.0, _num_array(out, "Dist_To_Berth_NM", 120.0))
    out["eta_kinematic_hours"] = np.clip(dist / np.maximum(sog, 0.5), 0.0, 1000.0).astype(np.float32)
    out["eta_closing_hours"] = np.clip(dist / np.maximum(sog * app_cos, 0.5), 0.0, 1000.0).astype(np.float32)
    out["log_dist_to_berth"] = np.log1p(dist).astype(np.float32)

    # Nhom 4 & 5: Vi phan & Rolling 3 buoc nhan qua theo trip_id
    if n_rows > 1 and {"trip_id", "base_date_time"}.issubset(out.columns):
        orig_order = np.arange(n_rows)
        bdt_s = pd.to_datetime(out["base_date_time"], errors="coerce")
        sort_df = pd.DataFrame({
            "trip_id": out["trip_id"].astype(str).values,
            "base_date_time": bdt_s.values,
            "orig_order": orig_order,
        }).sort_values(["trip_id", "base_date_time"], kind="mergesort")
        idx_s = sort_df["orig_order"].to_numpy()
        trip_s = sort_df["trip_id"].values
        sog_s = np.maximum(0.0, _num_array(out.iloc[idx_s], "sog", 0.0))
        t_sec = pd.to_datetime(sort_df["base_date_time"]).to_numpy(dtype="datetime64[ns]").view(np.int64) // 10**9

        same_t = np.zeros(n_rows, dtype=bool)
        same_t[1:] = trip_s[:-1] == trip_s[1:]
        dt_s = np.zeros(n_rows, dtype=np.float64)
        dt_s[1:] = np.where(same_t[1:], np.maximum(0.0, t_sec[1:] - t_sec[:-1]), 0.0)
        dt_h = np.where(same_t, np.clip(dt_s / 3600.0, 1.0 / 60.0, 24.0), 1.0)

        d_sog = np.zeros(n_rows, dtype=np.float64)
        d_sog[1:] = np.where(same_t[1:], sog_s[1:] - sog_s[:-1], 0.0)
        acc = np.where(same_t, d_sog / dt_h, 0.0)

        cs_s = _num_array(out.iloc[idx_s], "cog_sin", 0.0)
        cc_s = _num_array(out.iloc[idx_s], "cog_cos", 1.0)
        d_sin = np.zeros(n_rows, dtype=np.float64)
        d_cos = np.ones(n_rows, dtype=np.float64)
        d_sin[1:] = np.where(same_t[1:], cs_s[1:] * cc_s[:-1] - cc_s[1:] * cs_s[:-1], 0.0)
        d_cos[1:] = np.where(same_t[1:], cc_s[1:] * cc_s[:-1] + cs_s[1:] * cs_s[:-1], 1.0)
        rot = np.where(same_t, np.degrees(np.arctan2(d_sin, d_cos)) / (dt_h * 60.0), 0.0)

        dist_s = _num_array(out.iloc[idx_s], "Dist_To_Berth_NM", 0.0)
        d_dist = np.zeros(n_rows, dtype=np.float64)
        d_dist[1:] = np.where(same_t[1:], dist_s[:-1] - dist_s[1:], 0.0)
        v_dist = np.where(same_t, d_dist / dt_h, 0.0)
        drr = np.where(same_t, np.clip(v_dist / np.maximum(sog_s, 0.5), -5.0, 5.0), 1.0)

        lag1 = np.copy(sog_s)
        lag2 = np.copy(sog_s)
        lag1[1:] = np.where(same_t[1:], sog_s[:-1], sog_s[1:])
        same_2 = np.zeros(n_rows, dtype=bool)
        if n_rows > 2:
            same_2[2:] = same_t[1:-1] & same_t[2:]
            lag2[2:] = np.where(same_2[2:], sog_s[:-2], lag1[2:])
        roll_m3 = (sog_s + lag1 + lag2) / 3.0
        var_m3 = ((sog_s - roll_m3) ** 2 + (lag1 - roll_m3) ** 2 + (lag2 - roll_m3) ** 2) / 3.0
        roll_std3 = np.sqrt(np.maximum(0.0, var_m3))

        for col, vals in (
            ("acc_sog", np.clip(acc, -20.0, 20.0)),
            ("rot_approx", np.clip(rot, -60.0, 60.0)),
            ("dist_rate_ratio", drr),
            ("sog_rolling_mean_3", roll_m3),
            ("sog_rolling_std_3", roll_std3),
        ):
            arr_out = np.zeros(n_rows, dtype=np.float32)
            arr_out[idx_s] = vals.astype(np.float32)
            out[col] = arr_out
    else:
        out["acc_sog"] = np.float32(0.0)
        out["rot_approx"] = np.float32(0.0)
        out["dist_rate_ratio"] = np.float32(1.0)
        out["sog_rolling_mean_3"] = sog.astype(np.float32)
        out["sog_rolling_std_3"] = np.float32(0.0)


def _compute_m8_c10_features(out: pd.DataFrame, m8_state: Optional[Dict[str, Any]]) -> None:
    """Tinh 5 dac trung chuoi qua khu M8_C10 (sog_lag_1, roll5, closing_speed_past, eta_kinematic_prior)."""
    n_rows = len(out)
    sog = np.maximum(0.0, _num_array(out, "sog", 10.0))
    dist = np.maximum(0.0, _num_array(out, "Dist_To_Berth_NM", 120.0))

    if n_rows > 1 and {"trip_id", "base_date_time"}.issubset(out.columns):
        tmp = pd.DataFrame({
            "trip_id": out["trip_id"].astype(str).to_numpy(),
            "bdt": pd.to_datetime(out["base_date_time"], errors="coerce").to_numpy(),
            "sog": sog,
            "dist": dist,
            "pos": np.arange(n_rows, dtype=np.int64),
        }).sort_values(["trip_id", "bdt"], kind="mergesort").reset_index(drop=True)
        grp = tmp.groupby("trip_id", sort=False)

        lag = grp["sog"].shift(1).fillna(tmp["sog"])
        roll = grp["sog"].rolling(5, min_periods=1)
        r_mean = roll.mean().reset_index(level=0, drop=True).reindex(tmp.index)
        r_std = roll.std().reset_index(level=0, drop=True).reindex(tmp.index).fillna(0.0)

        prev_d = grp["dist"].shift(1)
        prev_t = grp["bdt"].shift(1)
        dt_h = (tmp["bdt"] - prev_t).dt.total_seconds() / 3600.0
        valid = prev_d.notna() & (dt_h > 1e-3)
        closing = np.where(valid, (prev_d - tmp["dist"]) / np.maximum(dt_h, 1e-3), tmp["sog"])
        closing = np.clip(closing, -5.0, 30.0)

        pos = tmp["pos"].to_numpy()
        for col, vals in (
            ("sog_lag_1", lag),
            ("sog_roll_mean_5", r_mean),
            ("sog_roll_std_5", r_std),
            ("closing_speed_past", closing),
        ):
            arr = np.full(n_rows, np.nan, dtype=np.float32)
            arr[pos] = np.asarray(vals, dtype=np.float32)
            out[col] = arr
    else:
        out["sog_lag_1"] = sog.astype(np.float32)
        out["sog_roll_mean_5"] = sog.astype(np.float32)
        out["sog_roll_std_5"] = np.float32(0.0)
        out["closing_speed_past"] = sog.astype(np.float32)

    # Tinh eta_kinematic_prior dung K-means cluster v_floor neu co m8_state
    v_floor = np.full(n_rows, 0.5, dtype=np.float64)
    roll5 = _num_array(out, "sog_roll_mean_5", 10.0)
    if m8_state and m8_state.get("_fitted") and m8_state.get("_kmeans") is not None:
        try:
            cog_d = _num_array(out, "cog", np.nan)
            hdg_d = _num_array(out, "heading", np.nan)
            cog_d = np.where((cog_d >= 0.0) & (cog_d <= 360.0), cog_d, np.nan)
            hdg_d = np.where((hdg_d >= 0.0) & (hdg_d <= 360.0), hdg_d, np.nan)
            diff = np.abs(cog_d - hdg_d)
            abs_dh = np.where(diff > 180.0, 360.0 - diff, diff)

            mat_raw = np.column_stack([
                _num_array(out, "sog", np.nan),
                _num_array(out, "Dist_To_Berth_NM", np.nan),
                _num_array(out, "draft", np.nan),
                _num_array(out, "Area_Proxy", np.nan),
                _num_array(out, "cog_sin", np.nan),
                _num_array(out, "cog_cos", np.nan),
                abs_dh,
                roll5,
            ]).astype(np.float64)
            med = np.asarray(m8_state["_med"], dtype=np.float64)
            bad = ~np.isfinite(mat_raw)
            if bad.any():
                mat_raw = np.where(bad, med[None, :], mat_raw)
            roll5_filled = mat_raw[:, 7]
            dist_filled = mat_raw[:, 1]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                x_s = m8_state["_scaler"].transform(mat_raw)
                cid = m8_state["_kmeans"].predict(x_s)
            stats_dict = m8_state["_stats"]
            n_c = int(m8_state.get("n_clusters", len(stats_dict)))
            lut = np.array([float(stats_dict[c]["v_floor"]) for c in range(n_c)], dtype=np.float64)
            v_floor = lut[cid]
            denom = np.maximum(roll5_filled, v_floor)
            out["eta_kinematic_prior"] = np.clip(dist_filled / denom, 0.0, 2500.0).astype(np.float32)
            return
        except Exception:
            pass

    denom = np.maximum(roll5, v_floor)
    out["eta_kinematic_prior"] = np.clip(dist / denom, 0.0, 2500.0).astype(np.float32)


def apply_training_preprocessing(
    df: pd.DataFrame,
    preproc_state: Optional[Dict[str, Any]] = None,
) -> pd.DataFrame:
    """Chay dung pipeline tien xu ly 57 dac trung (M2, M3 G1..G5, M4 RTMA, M8 C10)."""
    out = df.copy()
    m2_state = (preproc_state or {}).get("m2_state")
    m8_state = (preproc_state or {}).get("m8_state")
    _fill_m2_hull_and_angles(out, m2_state=m2_state)
    _compute_m3_features(out)
    _compute_m8_c10_features(out, m8_state=m8_state)
    return out


def compute_conformal_bounds(
    df: pd.DataFrame,
    y_pred: np.ndarray,
    meta: Dict[str, Any],
    model_format: str = "catboost_cbm",
    operational_mode: bool = True,
    interval_method: str = "e0",
    calibrator_rel: Optional[str] = None,
    calibrator_name: Optional[str] = None,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, str]:
    """Return operational bounds or the selected conformal interval."""
    yp = np.maximum(0.0, np.asarray(y_pred, dtype=np.float64))
    if operational_mode:
        distance = _num_array(df, "Dist_To_Berth_NM", 100.0)
        half_width = np.clip(0.10 * yp + 2.5 + 0.008 * distance, 2.5, 36.0)
        lower = np.maximum(0.0, yp - half_width)
        return lower, yp + half_width, half_width, "operational_heuristic"

    cal = load_m7_plus_calibrator(cal_rel=calibrator_rel, cal_name=calibrator_name)
    dist = _num_array(df, "Dist_To_Berth_NM", 150.0)
    stages = np.clip(np.digitize(dist, bins=[25.0, 75.0, 250.0]), 0, 3).astype(np.int64)

    if cal is not None:
        cal_model_name = FORMAT_TO_CAL_MODEL.get(model_format, "CatBoost")
        states = (cal.get("conformal_states") or {}).get(cal_model_name)
        aux = cal.get("aux_bundle")
        fcols = cal.get("feature_cols") or []
        meds = cal.get("fit_medians") or {}

        if states and aux and fcols:
            x_cal = pd.DataFrame(index=df.index)
            for col in fcols:
                vals = _num_array(df, col, float(meds.get(col, 0.0)))
                x_cal[col] = vals
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    clf = aux.get("clf_dwell")
                    if clf is not None:
                        p_dwell = clf.predict_proba(x_cal)[:, 1].astype(np.float64)
                    else:
                        p_dwell = np.full(len(x_cal), float(aux.get("fallback_p", 0.2)), dtype=np.float64)
                    regime_id = (p_dwell >= float(aux["tau_dwell"])).astype(np.int64)
                    sigma = np.maximum(
                        1.5,
                        np.exp(np.clip(aux["scale_reg"].predict(x_cal), 0.0, 7.5)) - 1.0,
                    )
                g_ids = stages * 2 + regime_id

                if interval_method == "e4" and "e4_asym_state" in states:
                    st_e4 = states["e4_asym_state"]
                    ql = np.asarray(st_e4["q_low_group"], dtype=np.float64)[g_ids]
                    qh = np.asarray(st_e4["q_high_group"], dtype=np.float64)[g_ids]
                    lower = np.maximum(0.0, yp - ql * sigma)
                    upper = np.maximum(lower, yp + qh * sigma)
                    half_w = 0.5 * (upper - lower)
                    return lower, upper, half_w, f"M7+ E4_Asym_Norm ({cal_model_name})"

                if "e0_adaptive_state" in states:
                    st_e0 = states["e0_adaptive_state"]
                    tanker = (_num_array(df, "Is_Tanker", 0.0) > 0.5).astype(np.int64)
                    c_ids = stages * 2 + tanker
                    ql = np.asarray(st_e0["clus_low"], dtype=np.float64)[c_ids]
                    qh = np.asarray(st_e0["clus_high"], dtype=np.float64)[c_ids]
                    lower = np.maximum(0.0, yp + ql)
                    upper = np.maximum(lower, yp + qh)
                    half_w = 0.5 * (upper - lower)
                    return lower, upper, half_w, f"E0_M7_Adaptive ({cal_model_name})"
            except Exception:
                pass

    q_info = meta.get("conformal_q90") or {}
    if "cluster_q_low" in q_info and "cluster_q_high" in q_info:
        tanker = (_num_array(df, "Is_Tanker", 0.0) > 0.5).astype(np.int64)
        c_ids = stages * 2 + tanker
        q_low_arr = np.asarray(q_info["cluster_q_low"], dtype=np.float64)[c_ids]
        q_high_arr = np.asarray(q_info["cluster_q_high"], dtype=np.float64)[c_ids]
    else:
        q_low_arr = np.full(len(yp), float(q_info.get("q_low", -12.0)), dtype=np.float64)
        q_high_arr = np.full(len(yp), float(q_info.get("q_high", 24.0)), dtype=np.float64)

    lower = np.maximum(0.0, yp + q_low_arr)
    upper = np.maximum(lower, yp + q_high_arr)
    return lower, upper, 0.5 * (upper - lower), "meta_conformal_q90"


def predict_eta_hours(
    df: pd.DataFrame,
    bundle: Dict[str, Any],
    operational_mode: bool = True,
    interval_method: str = "e0",
) -> pd.DataFrame:
    """Chay suy luan ETA va tra ve bang ket qua kem ATA du bao va Conformal M7+."""
    enriched = apply_training_preprocessing(df, preproc_state=bundle.get("preproc_state"))
    meta = bundle["meta"]
    mode = bundle["mode"]
    fmt = bundle["format"]

    if mode == "real_weights" and bundle["model"] is not None:
        if fmt == "sklearn_joblib":
            x_arr = np.column_stack([_num_array(enriched, c, 0.0) for c in RIDGE_FEATURES])
            x_scaled = bundle["scaler"].transform(x_arr) if bundle["scaler"] is not None else x_arr
            y_pred = np.asarray(bundle["model"].predict(x_scaled), dtype=np.float64)
        else:
            fcols = meta.get("feature_cols") or (
                (bundle.get("preproc_state") or {}).get("feature_cols") or []
            )
            x_df = pd.DataFrame(index=enriched.index)
            for col in fcols:
                x_df[col] = pd.to_numeric(enriched[col], errors="coerce") if col in enriched.columns else np.nan
            if fmt == "xgboost_json":
                import xgboost as xgb

                y_pred = np.asarray(bundle["model"].predict(xgb.DMatrix(x_df)), dtype=np.float64)
            else:
                y_pred = np.asarray(bundle["model"].predict(x_df), dtype=np.float64)

        if meta.get("is_custom_objective"):
            y_pred = y_pred + float(meta.get("init_score_base") or 0.0)
        if meta.get("target_mode") == "log1p":
            smear = float(meta.get("smearing_factor") or 1.0)
            y_pred = np.expm1(np.clip(y_pred, -1.0, 10.0)) * smear
        y_pred = np.maximum(0.25, y_pred)
    else:
        dist = _num_array(enriched, "Dist_To_Berth_NM", 120.0)
        sog = np.clip(_num_array(enriched, "sog", 11.0), 1.0, 40.0)
        y_pred = np.maximum(0.5, (dist / sog) * 1.12 + 1.5)

    lower, upper, half_w, conf_mode = compute_conformal_bounds(
        enriched,
        y_pred,
        meta,
        model_format=fmt,
        operational_mode=operational_mode,
        interval_method=interval_method,
        calibrator_rel=bundle.get("calibrator_rel"),
        calibrator_name=bundle.get("calibrator_name"),
    )
    res = enriched.copy()
    res["Pred_Hours"] = np.round(y_pred, 2)
    res["Conformal_Lower_h"] = np.round(lower, 2)
    res["Conformal_Upper_h"] = np.round(upper, 2)
    res["Conformal_HalfWidth_h"] = np.round(half_w, 2)
    res["Conformal_Mode"] = conf_mode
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
