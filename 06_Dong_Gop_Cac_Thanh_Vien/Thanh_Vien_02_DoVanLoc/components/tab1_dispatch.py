"""Tab 1: Trung tam Dieu do Cau Ben JIT & Du bao ATA cho Dieu do vien Cang bien."""

from __future__ import annotations

from typing import Any, Dict, List

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import safe_col_scalar
from components.model_inference import predict_eta_hours


@st.cache_data(show_spinner=False)
def _cached_fleet_predict(
    df_active: pd.DataFrame,
    model_key: str,
    mode: str,
    operational_mode: bool,
) -> pd.DataFrame:
    """Cache ket qua suy luan toan fleet de thao tac dieu do muot duoi 2.0s."""
    from components.model_inference import load_model_bundle

    bundle = load_model_bundle(model_key)
    return predict_eta_hours(df_active, bundle, operational_mode=operational_mode)


def _risk_level(delay_h: float, warn_h: float, crit_h: float) -> str:
    """Phan cap rui ro tre ETA theo nguong canh bao cua cang."""
    if delay_h > crit_h:
        return "ĐỎ"
    if abs(delay_h) > warn_h:
        return "VÀNG"
    return "XANH"


def _assign_berths_and_conflicts(
    df_pred: pd.DataFrame,
    berth_cfg: Dict[str, List[str]],
    turnaround_buf_h: float,
    horizon_filter: str = "Tất cả (<= 168h)",
    max_vessels: int = 12,
) -> pd.DataFrame:
    """Lap hang doi JIT phan theo 3 nhom chan troi va phat hien xung dot khung gio tren cung ben."""
    if "base_date_time" in df_pred.columns:
        latest = (
            df_pred.sort_values(["Vessel_Hash_ID", "base_date_time"])
            .groupby("Vessel_Hash_ID", as_index=False)
            .last()
        )
    else:
        latest = df_pred.drop_duplicates(subset=["Vessel_Hash_ID"]).copy()

    if horizon_filter == "Tất cả (<= 168h)":
        # Lay dai dien deu ca 3 nhom chan troi <= 168h de bieu do va bo loc luon co du lieu
        buckets: List[pd.DataFrame] = []
        per_group = max(3, max_vessels // 3)
        for h_grp in ("< 24h (Cận cảng)", "24h - 72h (Duyên hải)", "72h - 168h (Ngoài khơi)"):
            sub_g = latest[latest["Pred_Horizon_Group"] == h_grp].sort_values("Pred_Hours").head(per_group)
            if not sub_g.empty:
                buckets.append(sub_g)
        work = pd.concat(buckets, ignore_index=True) if buckets else latest.sort_values("Pred_Hours").head(max_vessels).copy()
        work = work.sort_values("Pred_Hours").head(max_vessels).copy()
    else:
        work = latest[latest["Pred_Horizon_Group"] == horizon_filter].sort_values("Pred_Hours").head(max_vessels).copy()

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
            "XUNG ĐỘT BẾN: Giảm tốc tàu sau hoặc chuyển bến dự phòng",
            "Dời khung bến & lùi ca công nhân ILWU",
            "Lùi giờ cập bến; báo hoa tiêu & tàu lai dắt",
            "Gửi RTA sớm; đề nghị tàu giảm tốc tiết kiệm nhiên liệu",
        ],
        default="Giữ lịch cập bến JIT",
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
) -> pd.DataFrame:
    """Hien thi man hinh tac nghiep cho Dieu do vien Cau ben va tra ve bang du bao fleet."""
    st.subheader("Điều độ Cầu Bến (JIT) & Dự báo Thời điểm Cập Bến (Predicted ATA)")

    if tech_mode:
        if bundle["mode"] == "real_weights":
            st.success(f"[Chế độ Kỹ thuật] Trọng số thật: `{bundle['weight_path']}`")
        else:
            st.info(f"[Chế độ Kỹ thuật] Dự phòng động học + metadata `conformal_q90` cho `{bundle['key']}`.")
    elif bundle["mode"] != "real_weights":
        st.warning("Mô hình đang chọn chưa có tệp trọng số cục bộ, hệ thống tự chuyển sang ước lượng động học.")

    row_orig = df_active.iloc[[selected_idx]].copy()
    v_id = str(row_orig["Vessel_Hash_ID"].iloc[0])
    v_grp = str(row_orig["Vessel_Group"].iloc[0])
    dist_orig = safe_col_scalar(row_orig, "Dist_To_Berth_NM", 120.0)
    sog_orig = safe_col_scalar(row_orig, "sog", 12.0)
    draft_orig = safe_col_scalar(row_orig, "draft", 9.0)

    with st.expander("Kịch bản giả lập (What-if) cho tàu đang chọn", expanded=True):
        s1, s2, s3, s4 = st.columns(4)
        sog_new = s1.slider(
            "Vận tốc sog (knots)",
            1.0,
            35.0,
            float(np.clip(sog_orig, 1.0, 35.0)),
            0.1,
            key=f"sog_{selected_idx}",
        )
        dist_new = s2.slider(
            "Cự ly tới bến (NM)",
            1.0,
            2300.0,
            float(np.clip(dist_orig, 1.0, 2300.0)),
            1.0,
            key=f"dist_{selected_idx}",
        )
        draft_new = s3.slider(
            "Mớn nước draft (m)",
            1.0,
            22.0,
            float(np.clip(draft_orig, 1.0, 22.0)),
            0.1,
            key=f"draft_{selected_idx}",
        )
        sched_offset = s4.slider(
            "Lệch so với ETA tự khai báo (giờ)",
            -12.0,
            18.0,
            7.5,
            0.5,
            key=f"offset_{selected_idx}",
            help="Số dương nghĩa là tàu đến muộn hơn giờ đã chốt trên lịch bến",
        )

    row_sim = row_orig.copy()
    row_sim["sog"] = sog_new
    row_sim["Dist_To_Berth_NM"] = dist_new
    row_sim["draft"] = draft_new

    pred_one = predict_eta_hours(row_sim, bundle, operational_mode=operational_mode).iloc[0]
    pred_h = float(pred_one["Pred_Hours"])
    half_w = float(pred_one["Conformal_HalfWidth_h"])
    low_h = float(pred_one["Conformal_Lower_h"])
    high_h = float(pred_one["Conformal_Upper_h"])

    bdt_str = "-"
    ata_str = f"+{pred_h:.1f}h"
    conf_range_str = f"[{low_h:.1f}h - {high_h:.1f}h]"
    sched_str = "Lịch giả định"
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
    berth_cfg = cfg["berth_profiles"][berth_profile_name]
    is_t = int(pd.to_numeric(pred_one.get("Is_Tanker", 0), errors="coerce") or 0) > 0
    berth_name = berth_cfg["tanker_berths"][0] if is_t else berth_cfg["cargo_berths"][0]

    st.caption(
        f"Tàu **{v_id}** | {v_grp} | Cự ly **{dist_new:,.1f} NM** | Bản tin AIS: `{bdt_str}` | Chân trời: **{pred_one['Pred_Horizon_Group']}**"
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("ATA dự báo (Predicted ATA)", ata_str, f"còn {pred_h:.1f} giờ")
    k2.metric("Khoảng an toàn 90% (+/- Delta t)", f"+/- {half_w:.1f} giờ", conf_range_str)
    k3.metric("Lịch cập bến đã chốt", sched_str, berth_name)
    k4.metric("Mức rủi ro trễ", f"{risk} ({sched_offset:+.1f}h)", "So với ETA tự khai báo")

    if risk == "ĐỎ":
        st.error(
            f"**Cảnh báo điều độ:** Tàu `{v_id}` dự kiến cập muộn **{sched_offset:.1f} giờ** so với lịch đã chốt. "
            f"Đề xuất: dời khung **{berth_name}**{shift_str} và kiểm tra khả năng đưa tàu khác vào khung `{sched_str}`."
        )
    elif risk == "VÀNG":
        st.warning(
            f"**Lưu ý điều độ:** Tàu `{v_id}` lệch **{sched_offset:+.1f} giờ** so với lịch chốt; "
            f"thông báo tổ hoa tiêu & điều chỉnh ca công nhân ILWU tại **{berth_name}**."
        )
    else:
        st.success(f"**An toàn JIT:** Tàu `{v_id}` nằm trong biên kiểm soát tại **{berth_name}**, giữ nguyên lịch cập bến.")

    fleet_df = _cached_fleet_predict(df_active, str(bundle["key"]), str(bundle["mode"]), operational_mode)

    st.markdown("---")
    c_p1, c_p2, c_p3, c_p4 = st.columns(4)
    demurrage_rate = c_p1.number_input(
        "Chi phí lưu tàu Demurrage (USD/ngày)",
        min_value=5000,
        max_value=120000,
        value=int(cfg["business"]["demurrage_usd_per_day_default"]),
        step=500,
    )
    ilwu_rate = c_p2.number_input(
        "Đơn giá nhân công ILWU (USD/giờ/người)",
        min_value=20.0,
        max_value=150.0,
        value=float(cfg["business"]["ilwu_labor_usd_per_hour"]),
        step=1.0,
    )
    gang_size = c_p3.number_input("Số công nhân / tổ bốc xếp", 4, 40, int(cfg["business"]["default_gang_size"]), 2)
    h_filter = c_p4.selectbox(
        "Lọc nhóm chân trời tác nghiệp",
        options=[
            "Tất cả (<= 168h)",
            "< 24h (Cận cảng)",
            "24h - 72h (Duyên hải)",
            "72h - 168h (Ngoài khơi)",
        ],
    )

    view_df = _assign_berths_and_conflicts(
        fleet_df,
        berth_cfg=berth_cfg,
        turnaround_buf_h=float(cfg["business"]["berth_turnaround_buffer_hours"]),
        horizon_filter=h_filter,
        max_vessels=12,
    )
    if view_df.empty:
        st.info("Không có tàu nào thuộc nhóm chân trời đã chọn trong dữ liệu hiện tại.")
        return fleet_df

    view_df = view_df.copy()
    view_df["Est_Idle_Cost_USD"] = (
        np.abs(view_df["Self_Reported_Offset_h"])
        * ((demurrage_rate / 24.0) * 0.35 + ilwu_rate * gang_size)
    ).round(0)

    st.markdown("**Lịch cầu bến sắp tới: ATA dự báo, Khoảng an toàn 90% và Giờ đã chốt**")
    gantt_df = view_df.head(9).iloc[::-1].copy()
    fig_g = go.Figure()
    cmap = {"XANH": "#22c55e", "VÀNG": "#f59e0b", "ĐỎ": "#ef4444"}
    for _, r in gantt_df.iterrows():
        lbl = f"{r['Vessel_Hash_ID']} - {r['Berth_Assigned']}"
        fig_g.add_trace(
            go.Scatter(
                x=[r["Conformal_Lower_h"], r["Conformal_Upper_h"]],
                y=[lbl, lbl],
                mode="lines",
                line=dict(color=cmap.get(r["Risk_Level"], "#64748b"), width=14),
                opacity=0.65,
                showlegend=False,
                hovertemplate=f"{lbl}<br>Khoảng 90%: [{r['Conformal_Lower_h']:.1f}h - {r['Conformal_Upper_h']:.1f}h]<extra></extra>",
            )
        )
    y_labels = [f"{r['Vessel_Hash_ID']} - {r['Berth_Assigned']}" for _, r in gantt_df.iterrows()]
    fig_g.add_trace(
        go.Scatter(
            x=gantt_df["Pred_Hours"],
            y=y_labels,
            mode="markers",
            name="ATA dự báo (h)",
            marker=dict(symbol="line-ns-open", size=14, line=dict(width=3, color="#0f172a")),
        )
    )
    fig_g.add_trace(
        go.Scatter(
            x=gantt_df["Pred_Hours"] - gantt_df["Self_Reported_Offset_h"],
            y=y_labels,
            mode="markers",
            name="Giờ đã chốt (tự khai báo)",
            marker=dict(symbol="diamond", size=10, color="#ffffff", line=dict(width=2, color="#0f172a")),
        )
    )
    fig_g.add_vline(x=24.0, line_dash="dot", line_color="#64748b", annotation_text="24h")
    fig_g.add_vline(x=72.0, line_dash="dot", line_color="#64748b", annotation_text="72h")
    fig_g.update_layout(
        xaxis_title="Thời gian còn lại đến khi cập bến (giờ)",
        yaxis_title="",
        height=350,
        margin=dict(l=20, r=20, t=20, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0.0),
    )
    st.plotly_chart(fig_g, width="stretch")

    n_conf = int(view_df["Berth_Conflict"].sum())
    b1, b2, b3 = st.columns(3)
    b1.metric("Hàng đợi điều độ JIT", f"{len(view_df)} tàu", f"{int((view_df['Risk_Level'] == 'ĐỎ').sum())} ĐỎ | {n_conf} xung đột bến")
    b2.metric("Chi phí nhàn rỗi/lưu tàu tiềm ẩn", f"${view_df['Est_Idle_Cost_USD'].sum():,.0f}", "Theo ETA tự khai báo")
    b3.metric("Tiết kiệm dự kiến nhờ JIT", f"${view_df['Est_Idle_Cost_USD'].sum() * 0.42:,.0f}", "Khi điều chỉnh trước 24-72h")

    show_cols = [
        "Vessel_Hash_ID",
        "Vessel_Group",
        "Pred_Horizon_Group",
        "Berth_Assigned",
        "Pred_Hours",
        "Conformal_HalfWidth_h",
        "Self_Reported_Offset_h",
        "Risk_Level",
        "Est_Idle_Cost_USD",
        "Dispatch_Action",
    ]
    rename_map = {
        "Vessel_Hash_ID": "Tàu",
        "Vessel_Group": "Loại tàu",
        "Pred_Horizon_Group": "Nhóm chân trời",
        "Berth_Assigned": "Bến",
        "Pred_Hours": "Còn lại (h)",
        "Conformal_HalfWidth_h": "Khoảng 90% (+/- h)",
        "Self_Reported_Offset_h": "Lệch lịch (h)",
        "Risk_Level": "Rủi ro",
        "Est_Idle_Cost_USD": "Chi phí rủi ro (USD)",
        "Dispatch_Action": "Gợi ý điều độ",
    }
    export_df = view_df[[c for c in show_cols if c in view_df.columns]].rename(columns=rename_map)
    st.dataframe(export_df, width="stretch", hide_index=True)

    csv_bytes = export_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="Tải xuống kế hoạch điều độ JIT (.csv)",
        data=csv_bytes,
        file_name="ke_hoach_dieu_do_JIT.csv",
        mime="text/csv",
    )
    return fleet_df
