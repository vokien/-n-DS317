"""Tab 1: Man hinh Dieu do & Lich cau ben cho Dieu do vien."""

from __future__ import annotations

import html
import zlib
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from components.data_loader import HORIZON_LABELS, safe_col_scalar
from components.model_inference import predict_eta_hours

HORIZON_FILTER_ALL: str = "Tất cả trong 7 ngày"
HORIZON_FILTER_OPTIONS: List[str] = [HORIZON_FILTER_ALL, *HORIZON_LABELS]

_CLEAN_HORIZON_DISPLAY: Dict[str, str] = {
    HORIZON_FILTER_ALL: "Tất cả 7 ngày tới",
    HORIZON_LABELS[0]: "Trong 24 giờ",
    HORIZON_LABELS[1]: "24 - 48 giờ",
    HORIZON_LABELS[2]: "48 - 72 giờ",
    HORIZON_LABELS[3]: "3 - 7 ngày",
    HORIZON_LABELS[4]: "Trên 7 ngày",
}


def format_horizon_option(opt: str, tech_mode: bool = False) -> str:
    """Dinh dang ten khung gio gon gang cho dieu do vien."""
    if tech_mode:
        return opt
    return _CLEAN_HORIZON_DISPLAY.get(opt, opt)


def clean_vessel_group(grp: str, tech_mode: bool = False) -> str:
    """An ma nhom tau (70-79)/(80-89) o che do dieu do mac dinh."""
    if tech_mode:
        return grp
    if "Tàu dầu" in grp:
        return "Tàu dầu"
    if "Tàu hàng" in grp:
        return "Tàu hàng"
    return grp


def clean_berth_name(berth: str, tech_mode: bool = False) -> str:
    """Rut gon ten ben tren giao dien dieu do mac dinh."""
    if tech_mode:
        return berth
    return berth.split("(")[0].strip()


def short_vessel_id(vessel_id: str) -> str:
    """Rut gon ma tau dai xuong 12 ky tu dau cho truc Y bieu do Gantt."""
    s = str(vessel_id).strip()
    return s[:12] if len(s) > 12 else s


def short_berth_label(berth: str) -> str:
    """Rut gon ten ben kem loai hang gon gang cho bang hanh dong."""
    b_name = berth.split("(")[0].strip()
    if "Tàu dầu" in berth:
        return f"{b_name} - Dầu"
    if "Tàu hàng" in berth:
        return f"{b_name} - Hàng"
    return b_name


def init_shared_dispatch_state(cfg: Dict[str, Any]) -> None:
    """Khoi tao va dong bo bo loc khung gio + tham so chi phi giua Tab 1 va Tab 2."""
    biz = cfg["business"]
    if st.session_state.get("shared_horizon_filter") not in HORIZON_FILTER_OPTIONS:
        st.session_state["shared_horizon_filter"] = HORIZON_FILTER_ALL
    for wkey in ("tab1_horizon_filter", "tab2_horizon_filter"):
        if st.session_state.get(wkey) not in HORIZON_FILTER_OPTIONS:
            st.session_state[wkey] = st.session_state["shared_horizon_filter"]

    st.session_state.setdefault("shared_demurrage_rate", int(biz["demurrage_usd_per_day_default"]))
    st.session_state.setdefault("tab2_demurrage_rate", int(st.session_state["shared_demurrage_rate"]))
    st.session_state.setdefault("shared_ilwu_rate", float(biz["ilwu_labor_usd_per_hour"]))
    st.session_state.setdefault("tab2_ilwu_rate", float(st.session_state["shared_ilwu_rate"]))
    st.session_state.setdefault("shared_gang_size", int(biz["default_gang_size"]))
    st.session_state.setdefault("tab2_gang_size", int(st.session_state["shared_gang_size"]))


def sync_widget_state(src_key: str, shared_key: str, peer_key: Optional[str] = None) -> None:
    """Dong bo gia tri widget giua cac tab qua st.session_state."""
    val = st.session_state[src_key]
    st.session_state[shared_key] = val
    if peer_key is not None:
        st.session_state[peer_key] = val


@st.cache_data(show_spinner=False)
def _cached_fleet_predict(
    df_active: pd.DataFrame,
    model_key: str,
    mode: str,
    operational_mode: bool,
    interval_method: str = "e0",
) -> pd.DataFrame:
    """Cache ket qua suy luan toan doi tau de thao tac dieu do muot duoi 2.0s."""
    from components.model_inference import load_model_bundle

    bundle = load_model_bundle(model_key)
    return predict_eta_hours(
        df_active,
        bundle,
        operational_mode=operational_mode,
        interval_method=interval_method,
    )


def _risk_level(delay_h: float, warn_h: float, crit_h: float) -> str:
    """Phan cap muc canh bao lech lich cap ben."""
    if delay_h > crit_h:
        return "ĐỎ"
    if abs(delay_h) > warn_h:
        return "VÀNG"
    return "XANH"


def _assign_berths_and_conflicts(
    df_pred: pd.DataFrame,
    berth_cfg: Dict[str, List[str]],
    turnaround_buf_h: float,
    horizon_filter: str = HORIZON_FILTER_ALL,
    max_vessels: int = 12,
    selected_vessel_id: Optional[str] = None,
) -> pd.DataFrame:
    """Lap hang doi cap ben JIT theo 4 khung thoi gian trong 7 ngay va phat hien trung lich tren cung ben."""
    if "base_date_time" in df_pred.columns:
        latest = (
            df_pred.sort_values(["Vessel_Hash_ID", "base_date_time"])
            .groupby("Vessel_Hash_ID", as_index=False)
            .last()
        )
    else:
        latest = df_pred.drop_duplicates(subset=["Vessel_Hash_ID"]).copy()

    if horizon_filter == HORIZON_FILTER_ALL:
        within_7d_groups = HORIZON_LABELS[:4]
        per_group = max(2, max_vessels // len(within_7d_groups))
        buckets: List[pd.DataFrame] = []
        chosen_ids: set[str] = set()
        for h_grp in within_7d_groups:
            sub_g = latest[latest["Pred_Horizon_Group"] == h_grp].sort_values("Pred_Hours").head(per_group)
            if not sub_g.empty:
                buckets.append(sub_g)
                chosen_ids.update(sub_g["Vessel_Hash_ID"].astype(str).tolist())
        work = pd.concat(buckets, ignore_index=True) if buckets else pd.DataFrame()
        if len(work) < max_vessels:
            rem_7d = latest[
                latest["Pred_Horizon_Group"].isin(within_7d_groups)
                & (~latest["Vessel_Hash_ID"].astype(str).isin(chosen_ids))
            ].sort_values("Pred_Hours")
            if not rem_7d.empty:
                work = pd.concat([work, rem_7d.head(max_vessels - len(work))], ignore_index=True)
        if work.empty:
            work = latest.sort_values("Pred_Hours").head(max_vessels).copy()
        else:
            work = work.sort_values("Pred_Hours").head(max_vessels).copy()
        if selected_vessel_id:
            sel_row = latest[
                (latest["Vessel_Hash_ID"].astype(str) == str(selected_vessel_id))
                & (pd.to_numeric(latest["Pred_Hours"], errors="coerce") <= 168.0)
            ]
            if not sel_row.empty and str(selected_vessel_id) not in set(work["Vessel_Hash_ID"].astype(str)):
                if len(work) >= max_vessels:
                    work = work.iloc[:-1].copy()
                work = pd.concat([work, sel_row.head(1)], ignore_index=True).sort_values("Pred_Hours")
    else:
        work = latest[latest["Pred_Horizon_Group"] == horizon_filter].sort_values("Pred_Hours").head(max_vessels).copy()
        if selected_vessel_id:
            sel_row = latest[
                (latest["Vessel_Hash_ID"].astype(str) == str(selected_vessel_id))
                & (latest["Pred_Horizon_Group"] == horizon_filter)
            ]
            if not sel_row.empty and str(selected_vessel_id) not in set(work["Vessel_Hash_ID"].astype(str)):
                if len(work) >= max_vessels:
                    work = work.iloc[:-1].copy()
                work = pd.concat([work, sel_row.head(1)], ignore_index=True).sort_values("Pred_Hours")

    if work.empty:
        return work

    rng = np.random.default_rng(42)
    work["Self_Reported_Offset_h"] = rng.choice([-1.5, 0.5, 1.8, 3.5, 7.2, -3.0, 8.5], size=len(work))

    cargo_b = berth_cfg["cargo_berths"]
    tanker_b = berth_cfg["tanker_berths"]
    berths: List[str] = []
    c_idx, t_idx = 0, 0
    for _, r in work.iterrows():
        is_t = int(pd.to_numeric(r.get("Is_Tanker", 0), errors="coerce") or 0) > 0
        if is_t:
            berths.append(tanker_b[t_idx % len(tanker_b)])
            t_idx += 1
        else:
            berths.append(cargo_b[c_idx % len(cargo_b)])
            c_idx += 1
    work["Berth_Assigned"] = berths

    if "Pred_ATA" in work.columns:
        work["Scheduled_ATA"] = pd.to_datetime(work["Pred_ATA"]) - pd.to_timedelta(
            work["Self_Reported_Offset_h"], unit="h"
        )
    else:
        work["Scheduled_ATA"] = pd.NaT

    work["Risk_Level"] = np.select(
        [work["Self_Reported_Offset_h"] > 6.0, work["Self_Reported_Offset_h"].abs() > 2.0],
        ["ĐỎ", "VÀNG"],
        default="XANH",
    )

    conflicts = np.zeros(len(work), dtype=bool)
    work = work.reset_index(drop=True)
    for _, grp in work.groupby("Berth_Assigned"):
        idxs = grp.index.tolist()
        for i in range(len(idxs) - 1):
            a_i, b_i = idxs[i], idxs[i + 1]
            if abs(float(work.loc[b_i, "Pred_Hours"]) - float(work.loc[a_i, "Pred_Hours"])) < turnaround_buf_h:
                conflicts[a_i] = True
                conflicts[b_i] = True
    work["Berth_Conflict"] = conflicts

    work["Dispatch_Action"] = np.select(
        [
            work["Berth_Conflict"],
            work["Risk_Level"] == "ĐỎ",
            (work["Risk_Level"] == "VÀNG") & (work["Self_Reported_Offset_h"] > 0),
            (work["Risk_Level"] == "VÀNG") & (work["Self_Reported_Offset_h"] < 0),
        ],
        [
            "⚠️ Chuyển bến / Giảm tốc",
            "🔴 Dời khung & lùi ca",
            "🟡 Lùi đón hoa tiêu",
            "🟡 Giảm tốc tiết kiệm dầu",
        ],
        default="✅ Giữ nguyên lịch",
    )
    return work


def render_tab1_dispatch(
    df_active: pd.DataFrame,
    selected_idx: int,
    bundle: Dict[str, Any],
    cfg: Dict[str, Any],
    berth_profile_name: str,
    operational_mode: bool,
    tech_mode: bool = False,
    interval_method: str = "e0",
    df_pred: Optional[pd.DataFrame] = None,
) -> pd.DataFrame:
    """Hien thi Tab 1: Dieu do & Lich cau ben toan chieu rong."""
    init_shared_dispatch_state(cfg)

    if tech_mode:
        if bundle["mode"] == "real_weights":
            st.success(f"[Chế độ Kỹ thuật] Đang suy luận bằng trọng số thật: `{bundle['weight_path']}`")
        else:
            st.info(f"[Chế độ Kỹ thuật] Đang dùng dự phòng động học + `conformal_q90` cho `{bundle['key']}`.")
    elif bundle["mode"] != "real_weights":
        st.info("ℹ️ Đang dùng chế độ ước lượng hành trình tiêu chuẩn cho tàu này.")

    if tech_mode:
        notice_html = (
            '<div class="z-notice-strip">'
            'ℹ️ <strong>Minh bạch số liệu:</strong> <code>Pred_Hours</code> và khoảng an toàn 90% được tính từ '
            '<strong>mô hình AI thật</strong> trên dữ liệu AIS; <em>Lịch tàu đã đăng ký</em> là tham số mô phỏng minh họa '
            '(<code>Self_Reported_Offset_h</code>, <code>rng(42)</code>).'
            "</div>"
        )
    else:
        notice_html = (
            '<div class="z-notice-strip">'
            'ℹ️ <strong>Minh bạch số liệu:</strong> Giờ dự kiến cập bến và biên an toàn được tính từ dữ liệu hành hải; '
            '<em>Lịch tàu đã đăng ký</em> là mốc giả định minh họa do dữ liệu công khai không kèm lịch tàu tự báo.'
            "</div>"
        )
    st.markdown(notice_html, unsafe_allow_html=True)

    fleet_df = (
        df_pred
        if (df_pred is not None and not df_pred.empty)
        else _cached_fleet_predict(
            df_active,
            str(bundle["key"]),
            str(bundle["mode"]),
            operational_mode,
            interval_method,
        )
    )
    pred_one = fleet_df.iloc[selected_idx]

    v_id = str(pred_one["Vessel_Hash_ID"])
    st.session_state["selected_vessel_id"] = v_id
    v_grp = clean_vessel_group(str(pred_one["Vessel_Group"]), tech_mode=tech_mode)
    dist_val = safe_col_scalar(fleet_df.iloc[[selected_idx]], "Dist_To_Berth_NM", 0.0)
    sog_val = safe_col_scalar(fleet_df.iloc[[selected_idx]], "sog", 0.0)
    pred_h = float(pred_one["Pred_Hours"])
    conf_mode = str(pred_one["Conformal_Mode"])
    interval_label = "Biên an toàn" if conf_mode == "operational_heuristic" else "Khoảng dự báo"
    low_h = float(pred_one["Conformal_Lower_h"])
    high_h = float(pred_one["Conformal_Upper_h"])
    half_w = float(pred_one.get("Conformal_HalfWidth_h", (high_h - low_h) / 2.0))

    rng_v = np.random.default_rng(zlib.crc32(v_id.encode("utf-8")))
    sched_offset = float(rng_v.choice([0.8, 1.5, 3.8, 7.2, -2.5]))

    bdt_str = "-"
    ata_str = f"+{pred_h:.1f} giờ"
    conf_range_str = f"[{low_h:.1f}h - {high_h:.1f}h]"
    sched_str = "Lịch đăng ký"
    shift_str = ""

    if "base_date_time" in pred_one.index and pd.notna(pred_one["base_date_time"]):
        bdt = pd.to_datetime(pred_one["base_date_time"])
        bdt_str = bdt.strftime("%d/%m/%Y %H:%M")
        ata_dt = pd.to_datetime(pred_one["Pred_ATA"])
        ata_str = ata_dt.strftime("%d/%m %H:%M")
        c_start = pd.to_datetime(pred_one["Conformal_Start"]).strftime("%d/%m %H:%M")
        c_end = pd.to_datetime(pred_one["Conformal_End"]).strftime("%d/%m %H:%M")
        conf_range_str = f"{c_start} - {c_end}"
        sched_dt = ata_dt - pd.to_timedelta(sched_offset, unit="h")
        sched_str = sched_dt.strftime("%d/%m %H:%M")
        rec_dt = (ata_dt + pd.to_timedelta(1.5, unit="h")).strftime("%d/%m %H:%M")
        shift_str = f" sang `{rec_dt}`"

    risk = _risk_level(
        sched_offset,
        warn_h=float(cfg["business"]["delay_warn_hours"]),
        crit_h=float(cfg["business"]["delay_critical_hours"]),
    )
    risk_badge = {"ĐỎ": "🔴 TRỄ NHIỀU", "VÀNG": "🟡 LƯU Ý", "XANH": "🟢 ĐÚNG LỊCH"}.get(risk, risk)
    berth_cfg = cfg["berth_profiles"][berth_profile_name]
    is_t = int(pd.to_numeric(pred_one.get("Is_Tanker", 0), errors="coerce") or 0) > 0
    berth_raw = berth_cfg["tanker_berths"][0] if is_t else berth_cfg["cargo_berths"][0]
    berth_disp = clean_berth_name(berth_raw, tech_mode=tech_mode)

    # =========================================================================
    # Z-TOP: TINH TRANG TAU DANG CHON & QUYET DINH DIEU DO
    # =========================================================================
    with st.container(border=True):
        st.markdown("#### 📌 Tình trạng tàu đang chọn & Quyết định điều độ")
        v_disp_bar = v_id if tech_mode else short_vessel_id(v_id)
        telemetry_html = "".join(
            [
                '<div class="z-telemetry-bar">',
                f'<span class="z-telemetry-item">🚢 Mã tàu: <strong title="{html.escape(v_id)}">{html.escape(v_disp_bar)}</strong></span>',
                f'<span class="z-telemetry-item">🏷️ Loại tàu: <strong>{html.escape(v_grp)}</strong></span>',
                f'<span class="z-telemetry-item">⏱️ Vận tốc: <strong>{sog_val:.1f} hải lý/giờ</strong></span>',
                f'<span class="z-telemetry-item">📍 Cách bến: <strong>{dist_val:,.0f} hải lý</strong></span>',
                f'<span class="z-telemetry-item">🕒 Cập nhật: <strong>{html.escape(bdt_str)}</strong></span>',
                "</div>",
            ]
        )
        st.markdown(telemetry_html, unsafe_allow_html=True)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("🕒 Dự kiến cập bến", ata_str, f"còn {pred_h:.1f} giờ")
        bound_delta = (
            f"Biên +/- {half_w:.1f} giờ"
            if conf_mode == "operational_heuristic"
            else f"Độ rộng {max(0.0, high_h - low_h):.1f} giờ"
        )
        k2.metric(f"🛡️ {interval_label}", conf_range_str, bound_delta, delta_color="off")
        k3.metric("📋 Lịch tàu đã đăng ký", sched_str, berth_disp, delta_color="off")
        k4.metric("🚦 Trạng thái lịch", risk_badge, f"Lệch {sched_offset:+.1f} giờ")

        if tech_mode:
            st.caption(f"Phương pháp tính biên: `{conf_mode}` | Tổ hợp: `{bundle.get('key', '')}`")

        if risk == "ĐỎ":
            st.error(
                f"🔴 **Hành động ngay:** Dời khung **{berth_disp}**{shift_str} do trễ **{sched_offset:.1f} giờ**; "
                f"xếp tàu khác vào khung `{sched_str}`."
            )
        elif risk == "VÀNG":
            st.warning(
                f"🟡 **Cần lưu ý:** Báo hoa tiêu & tổ bốc xếp tại **{berth_disp}** điều chỉnh lệch **{sched_offset:+.1f} giờ**."
            )
        else:
            st.success(f"🟢 **Đúng kế hoạch:** Giữ nguyên lịch tại **{berth_disp}**.")

    # =========================================================================
    # Z-MIDDLE (2 COLUMNS): HO SO THONG SO & BAN DO TAU DANG CHON
    # =========================================================================
    c_left, c_right = st.columns([1.1, 1.2], gap="medium")
    with c_left:
        _render_selected_vessel_profile(
            fleet_df=fleet_df,
            pred_one=pred_one,
            selected_idx=selected_idx,
            v_id=v_id,
        )
    with c_right:
        _render_selected_vessel_map(
            fleet_df=fleet_df,
            pred_one=pred_one,
            v_id=v_id,
            tech_mode=tech_mode,
        )

    return fleet_df


def _row_float(row: pd.Series, col: str) -> Optional[float]:
    """Doc gia tri so huu han an toan tu 1 dong Series."""
    if col not in row.index:
        return None
    val = pd.to_numeric(row[col], errors="coerce")
    if pd.isna(val):
        return None
    fval = float(val)
    return fval if np.isfinite(fval) else None


def _sorted_vessel_history(
    fleet_df: pd.DataFrame,
    pred_one: pd.Series,
    v_id: str,
) -> pd.DataFrame:
    """Loc theo cung chuyen (Trip_Hash_ID) neu co >= 2 diem, fallback ve Vessel_Hash_ID va sap xep tang dan theo thoi gian."""
    if (
        "Trip_Hash_ID" in pred_one.index
        and "Trip_Hash_ID" in fleet_df.columns
        and pd.notna(pred_one["Trip_Hash_ID"])
    ):
        trip_id = str(pred_one["Trip_Hash_ID"])
        trip_rows = fleet_df[fleet_df["Trip_Hash_ID"].astype(str) == trip_id].copy()
        vh = trip_rows if len(trip_rows) >= 2 else fleet_df[fleet_df["Vessel_Hash_ID"].astype(str) == str(v_id)].copy()
    else:
        vh = fleet_df[fleet_df["Vessel_Hash_ID"].astype(str) == str(v_id)].copy()

    if vh.empty or "base_date_time" not in vh.columns:
        return vh
    bdt = pd.to_datetime(vh["base_date_time"], errors="coerce")
    if bdt.notna().sum() >= 2:
        vh["_sort_bdt"] = bdt
        vh = vh.sort_values("_sort_bdt", kind="mergesort").drop(columns=["_sort_bdt"])
    return vh


def _render_selected_vessel_profile(
    fleet_df: pd.DataFrame,
    pred_one: pd.Series,
    selected_idx: int,
    v_id: str,
) -> None:
    """Hien thi ho so thong so ky thuat, thoi tiet va bieu do hanh trinh cua tau dang chon."""
    with st.container(border=True):
        st.markdown("#### 📊 Hồ sơ thông số & Hành trình tàu đang chọn")

        wind_v = _row_float(pred_one, "rtma_WIND_knots")
        gust_v = _row_float(pred_one, "rtma_GUST_knots")
        if wind_v is not None and gust_v is not None:
            wind_txt = f"{wind_v:.1f} kn · giật {gust_v:.1f}"
        elif wind_v is not None:
            wind_txt = f"{wind_v:.1f} kn"
        elif gust_v is not None:
            wind_txt = f"giật {gust_v:.1f} kn"
        else:
            wind_txt = "-"

        len_v = _row_float(pred_one, "length")
        wid_v = _row_float(pred_one, "width")
        drf_v = _row_float(pred_one, "draft")
        vis_v = _row_float(pred_one, "rtma_VIS_nm")
        tmp_v = _row_float(pred_one, "rtma_TMP_C")

        spec_cards = [
            ("📏 Chiều dài", f"{len_v:.0f} m" if len_v is not None else "-"),
            ("↔️ Chiều rộng", f"{wid_v:.0f} m" if wid_v is not None else "-"),
            ("⚓ Mớn nước", f"{drf_v:.1f} m" if drf_v is not None else "-"),
            ("💨 Gió & Gió giật", wind_txt),
            ("👁️ Tầm nhìn", f"{vis_v:.1f} hải lý" if vis_v is not None else "-"),
            ("🌡️ Nhiệt độ", f"{tmp_v:.1f} °C" if tmp_v is not None else "-"),
        ]
        cards_html: List[str] = ['<div class="vessel-spec-grid">']
        for lbl, val_txt in spec_cards:
            cards_html.append(
                f'<div class="vessel-spec-card">'
                f'<div class="vessel-spec-lbl">{html.escape(lbl)}</div>'
                f'<div class="vessel-spec-val">{html.escape(val_txt)}</div>'
                f"</div>"
            )
        cards_html.append("</div>")
        st.markdown("".join(cards_html), unsafe_allow_html=True)

        vessel_history = _sorted_vessel_history(fleet_df, pred_one, v_id)
        if len(vessel_history) >= 2:
            bdt_vals = (
                pd.to_datetime(vessel_history["base_date_time"], errors="coerce")
                if "base_date_time" in vessel_history.columns
                else pd.Series(pd.NaT, index=vessel_history.index)
            )
            has_ts = bool(bdt_vals.notna().all())
            x_vals = bdt_vals if has_ts else list(range(1, len(vessel_history) + 1))
            x_fmt = "%{x|%d/%m %H:%M}" if has_ts else "Điểm #%{x}"
            sog_vals = pd.to_numeric(vessel_history.get("sog"), errors="coerce")
            dist_vals = pd.to_numeric(vessel_history.get("Dist_To_Berth_NM"), errors="coerce")
            sel_mask = vessel_history.index == selected_idx

            fig = make_subplots(
                rows=2,
                cols=1,
                shared_xaxes=True,
                vertical_spacing=0.14,
                subplot_titles=("Vận tốc hành trình - hải lý/giờ", "Cự ly còn lại tới bến - hải lý"),
            )
            fig.add_trace(
                go.Scatter(
                    x=x_vals,
                    y=sog_vals,
                    mode="lines+markers",
                    name="Vận tốc",
                    line=dict(color="#0284c7", width=2.5),
                    marker=dict(size=7, color="#0284c7"),
                    hovertemplate=f"<b>{x_fmt}</b><br>Vận tốc: %{{y:.1f}} hải lý/giờ<extra></extra>",
                ),
                row=1,
                col=1,
            )
            fig.add_trace(
                go.Scatter(
                    x=x_vals,
                    y=dist_vals,
                    mode="lines+markers",
                    name="Cự ly tới bến",
                    line=dict(color="#0d9488", width=2.5),
                    marker=dict(size=7, color="#0d9488"),
                    fill="tozeroy",
                    fillcolor="rgba(13, 148, 136, 0.12)",
                    hovertemplate=f"<b>{x_fmt}</b><br>Cự ly: %{{y:,.1f}} hải lý<extra></extra>",
                ),
                row=2,
                col=1,
            )
            if bool(sel_mask.any()):
                sel_x = x_vals[sel_mask] if has_ts else [x_vals[i] for i, m in enumerate(sel_mask) if m]
                fig.add_trace(
                    go.Scatter(
                        x=sel_x,
                        y=sog_vals[sel_mask],
                        mode="markers",
                        name="★ Điểm đang chọn",
                        legendgroup="selected_pt",
                        marker=dict(symbol="star", size=14, color="#f59e0b", line=dict(width=1.5, color="#0f172a")),
                        hovertemplate=f"<b>★ Đang chọn - {x_fmt}</b><br>Vận tốc: %{{y:.1f}} hải lý/giờ<extra></extra>",
                    ),
                    row=1,
                    col=1,
                )
                fig.add_trace(
                    go.Scatter(
                        x=sel_x,
                        y=dist_vals[sel_mask],
                        mode="markers",
                        name="★ Điểm đang chọn",
                        legendgroup="selected_pt",
                        showlegend=False,
                        marker=dict(symbol="star", size=14, color="#f59e0b", line=dict(width=1.5, color="#0f172a")),
                        hovertemplate=f"<b>★ Đang chọn - {x_fmt}</b><br>Cự ly: %{{y:,.1f}} hải lý<extra></extra>",
                    ),
                    row=2,
                    col=1,
                )
            fig.update_yaxes(title_text="hải lý/giờ", row=1, col=1)
            fig.update_yaxes(title_text="hải lý", row=2, col=1)
            if not has_ts:
                fig.update_xaxes(title_text="Thứ tự bản tin quan sát", row=2, col=1)
            fig.update_layout(
                height=355,
                margin=dict(l=12, r=14, t=58, b=22),
                legend=dict(orientation="h", yanchor="bottom", y=1.11, x=0.0),
                hovermode="x unified",
            )
            st.plotly_chart(fig, width="stretch")
            st.caption(
                f"Đang hiển thị {len(vessel_history)} bản tin hành trình của tàu - ngôi sao vàng là điểm đang chọn."
            )
        else:
            bench_specs = [
                ("Vận tốc", "sog", "hải lý/giờ", ".1f"),
                ("Mớn nước", "draft", "m", ".1f"),
                ("Chiều dài", "length", "m", ".0f"),
                ("Tốc độ gió", "rtma_WIND_knots", "kn", ".1f"),
                ("Gió giật", "rtma_GUST_knots", "kn", ".1f"),
                ("Tầm nhìn", "rtma_VIS_nm", "hải lý", ".1f"),
            ]
            labels: List[str] = []
            ratios: List[float] = []
            bar_texts: List[str] = []
            hovers: List[str] = []
            colors: List[str] = []
            for lbl, col, unit, fmt in bench_specs:
                v_num = _row_float(pred_one, col)
                med_series = (
                    pd.to_numeric(fleet_df[col], errors="coerce").dropna()
                    if col in fleet_df.columns
                    else pd.Series(dtype=float)
                )
                med_val = float(med_series.median()) if not med_series.empty else None
                if v_num is None or med_val is None:
                    continue
                ratio = (v_num / med_val) * 100.0 if med_val > 1e-6 else 100.0
                labels.append(lbl)
                ratios.append(ratio)
                bar_texts.append(f"{format(v_num, fmt)} {unit} | TV: {format(med_val, fmt)}")
                colors.append("#f59e0b" if ratio > 125.0 else "#0284c7")
                hovers.append(
                    f"<b>{lbl}</b><br>"
                    f"Tàu đang chọn: <b>{format(v_num, fmt)} {unit}</b><br>"
                    f"Trung vị đội tàu: <b>{format(med_val, fmt)} {unit}</b><br>"
                    f"So với trung vị: <b>{ratio:.1f}%</b><extra></extra>"
                )

            if ratios:
                max_x = max(165.0, float(max(ratios)) * 1.42)
                fig_b = go.Figure(
                    data=[
                        go.Bar(
                            x=ratios[::-1],
                            y=labels[::-1],
                            orientation="h",
                            marker_color=colors[::-1],
                            text=bar_texts[::-1],
                            textposition="outside",
                            cliponaxis=False,
                            hovertemplate=hovers[::-1],
                        )
                    ]
                )
                fig_b.add_vline(
                    x=100.0,
                    line_dash="dash",
                    line_color="#64748b",
                    line_width=1.5,
                    annotation_text="Trung vị = 100%",
                    annotation_position="top",
                )
                fig_b.update_layout(
                    title="So sánh thông số tàu với trung vị đội tàu",
                    xaxis=dict(title="Tỷ lệ so với trung vị đội tàu - %", range=[0, max_x], zeroline=False),
                    yaxis=dict(title="", automargin=True),
                    height=355,
                    margin=dict(l=10, r=24, t=46, b=26),
                    showlegend=False,
                )
                st.plotly_chart(fig_b, width="stretch")
                st.caption("Tàu hiện có 1 bản tin AIS - đối chiếu 6 thông số chính với trung vị toàn đội tàu.")
            else:
                st.info("Chưa đủ thông số kỹ thuật để so sánh với trung vị đội tàu.")


def _compute_single_vessel_viewport(
    lats: List[float],
    lons: List[float],
) -> Tuple[Dict[str, float], float]:
    """Tinh tam ban do va muc zoom tu dong de bao tron tau, hai trinh va cang dich."""
    min_lat, max_lat = float(min(lats)), float(max(lats))
    min_lon, max_lon = float(min(lons)), float(max(lons))
    c_lat = 0.5 * (min_lat + max_lat)
    c_lon = 0.5 * (min_lon + max_lon)
    lat_span = max(0.06, max_lat - min_lat)
    lon_span = max(0.06, (max_lon - min_lon) * max(0.25, float(np.cos(np.radians(c_lat)))))
    span = max(lat_span, lon_span) * 1.48
    zoom = float(np.clip(np.log2(360.0 / max(span, 0.04)) - 0.35, 2.6, 11.8))
    return {"lat": c_lat, "lon": c_lon}, round(zoom, 2)


def _render_selected_vessel_map(
    fleet_df: pd.DataFrame,
    pred_one: pd.Series,
    v_id: str,
    tech_mode: bool = False,
) -> None:
    """Hien thi ban do Scattermap cho tau dang chon, hai trinh va huong ve cang dich."""
    with st.container(border=True):
        st.markdown("#### 🗺️ Vị trí tàu đang chọn & Hướng về cảng đích")

        v_lat = _row_float(pred_one, "latitude")
        v_lon = _row_float(pred_one, "longitude")
        b_lat = _row_float(pred_one, "berth_lat")
        b_lon = _row_float(pred_one, "berth_lon")
        sog_val = _row_float(pred_one, "sog")
        dist_val = _row_float(pred_one, "Dist_To_Berth_NM")
        wind_val = _row_float(pred_one, "rtma_WIND_knots")
        vis_val = _row_float(pred_one, "rtma_VIS_nm")

        if v_lat is None or v_lon is None:
            st.info("Tàu đang chọn chưa có tọa độ vị trí hợp lệ để hiển thị bản đồ.")
            return

        fig_m = go.Figure()
        all_lats: List[float] = [v_lat]
        all_lons: List[float] = [v_lon]

        vessel_history = _sorted_vessel_history(fleet_df, pred_one, v_id)
        if len(vessel_history) >= 2 and {"latitude", "longitude"}.issubset(vessel_history.columns):
            hist_geo = vessel_history.dropna(subset=["latitude", "longitude"]).copy()
            hist_lats = pd.to_numeric(hist_geo["latitude"], errors="coerce")
            hist_lons = pd.to_numeric(hist_geo["longitude"], errors="coerce")
            valid_h = hist_lats.notna() & hist_lons.notna()
            hist_geo = hist_geo[valid_h]
            if len(hist_geo) >= 2:
                h_lats = hist_lats[valid_h].astype(float).tolist()
                h_lons = hist_lons[valid_h].astype(float).tolist()
                all_lats.extend(h_lats)
                all_lons.extend(h_lons)
                hist_hovers: List[str] = []
                for _, hr in hist_geo.iterrows():
                    t_s = (
                        pd.to_datetime(hr["base_date_time"]).strftime("%d/%m %H:%M")
                        if "base_date_time" in hr.index and pd.notna(hr["base_date_time"])
                        else "Bản tin AIS"
                    )
                    s_v = pd.to_numeric(hr.get("sog"), errors="coerce")
                    d_v = pd.to_numeric(hr.get("Dist_To_Berth_NM"), errors="coerce")
                    hist_hovers.append(
                        f"<b>Hải trình ghi nhận - {t_s}</b><br>"
                        f"Vận tốc: {s_v:.1f} hải lý/giờ<br>"
                        f"Cách bến: {d_v:,.1f} hải lý"
                        if pd.notna(s_v) and pd.notna(d_v)
                        else f"<b>Hải trình ghi nhận - {t_s}</b>"
                    )
                fig_m.add_trace(
                    go.Scattermap(
                        lat=h_lats,
                        lon=h_lons,
                        mode="lines+markers",
                        line=dict(width=3, color="#38bdf8"),
                        marker=dict(size=6, color="#0ea5e9"),
                        hovertext=hist_hovers,
                        hoverinfo="text",
                        name="Hải trình ghi nhận",
                    )
                )

        has_berth = b_lat is not None and b_lon is not None
        if has_berth:
            assert b_lat is not None and b_lon is not None
            all_lats.append(b_lat)
            all_lons.append(b_lon)
            ts = np.linspace(0.0, 1.0, 24)
            dash_lats: List[Optional[float]] = []
            dash_lons: List[Optional[float]] = []
            for idx in range(0, len(ts) - 1, 2):
                t0, t1 = float(ts[idx]), float(ts[idx + 1])
                dash_lats.extend([v_lat + (b_lat - v_lat) * t0, v_lat + (b_lat - v_lat) * t1, None])
                dash_lons.extend([v_lon + (b_lon - v_lon) * t0, v_lon + (b_lon - v_lon) * t1, None])

            fig_m.add_trace(
                go.Scattermap(
                    lat=dash_lats,
                    lon=dash_lons,
                    mode="lines",
                    line=dict(width=2.5, color="#f59e0b"),
                    hoverinfo="skip",
                    name="Tuyến hướng về bến",
                )
            )
            b_hover = (
                f"<b>⚓ Cảng đích</b><br>"
                + (f"Cự ly còn lại: <b>{dist_val:,.1f} hải lý</b>" if dist_val is not None else "")
                + (f"<br>Tọa độ: {b_lat:.4f}, {b_lon:.4f}" if tech_mode else "")
            )
            fig_m.add_trace(
                go.Scattermap(
                    lat=[b_lat],
                    lon=[b_lon],
                    mode="markers",
                    marker=dict(size=16, color="#dc2626"),
                    hovertext=[b_hover],
                    hoverinfo="text",
                    name="Cảng đích",
                )
            )

        v_hover_parts = [f"<b>🚢 Tàu đang chọn: {html.escape(short_vessel_id(v_id))}</b>"]
        if sog_val is not None:
            v_hover_parts.append(f"Vận tốc: <b>{sog_val:.1f} hải lý/giờ</b>")
        if dist_val is not None:
            v_hover_parts.append(f"Cách cảng đích: <b>{dist_val:,.1f} hải lý</b>")
        if wind_val is not None:
            v_hover_parts.append(f"Gió: <b>{wind_val:.1f} kn</b>")
        if tech_mode:
            v_hover_parts.append(f"Tọa độ: {v_lat:.4f}, {v_lon:.4f}")

        fig_m.add_trace(
            go.Scattermap(
                lat=[v_lat],
                lon=[v_lon],
                mode="markers",
                marker=dict(size=24, color="rgba(2, 132, 199, 0.28)"),
                hoverinfo="skip",
                showlegend=False,
            )
        )
        fig_m.add_trace(
            go.Scattermap(
                lat=[v_lat],
                lon=[v_lon],
                mode="markers",
                marker=dict(size=14, color="#0284c7"),
                hovertext=["<br>".join(v_hover_parts)],
                hoverinfo="text",
                name="Tàu đang chọn",
            )
        )

        center, zoom = _compute_single_vessel_viewport(all_lats, all_lons)
        fig_m.update_layout(
            map=dict(style="open-street-map", center=center, zoom=zoom),
            height=440,
            margin=dict(l=0, r=0, t=34, b=0),
            legend=dict(orientation="h", yanchor="bottom", y=1.01, x=0.0),
        )
        st.plotly_chart(fig_m, width="stretch")

        status_parts: List[str] = []
        if dist_val is not None:
            status_parts.append(f"📍 Cách cảng đích **{dist_val:,.1f} hải lý**")
        if sog_val is not None:
            status_parts.append(f"Vận tốc **{sog_val:.1f} hải lý/giờ**")
        if wind_val is not None and vis_val is not None:
            status_parts.append(f"Gió **{wind_val:.1f} kn**, tầm nhìn **{vis_val:.1f} hải lý**")
        elif wind_val is not None:
            status_parts.append(f"Gió **{wind_val:.1f} kn**")
        if tech_mode:
            status_parts.append(f"Tọa độ tàu `{v_lat:.4f}, {v_lon:.4f}`")
            if has_berth:
                status_parts.append(f"Cảng `{b_lat:.4f}, {b_lon:.4f}`")
        st.caption(" | ".join(status_parts) if status_parts else "Vị trí tàu đang chọn trên tuyến hải trình.")
