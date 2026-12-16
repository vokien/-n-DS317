"""Tab 2: Mo phong Kich ban (What-if Simulation), Ban do Tuyen ben & Kiem chung Sai so."""

from __future__ import annotations

from typing import Any, Dict

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import safe_col_scalar
from components.model_inference import apply_training_preprocessing, predict_eta_hours


def render_tab2_simulation_and_tracking(
    df_active: pd.DataFrame,
    df_pred: pd.DataFrame,
    selected_idx: int,
    bundle: Dict[str, Any],
    cfg: Dict[str, Any],
    operational_mode: bool,
    tech_mode: bool = False,
) -> None:
    """Tach rieng phan mo phong kich ban What-if, ban do tuyen ben va sai so thuc te."""
    st.subheader("🗺️ Mô phỏng Kịch bản & Tuyến hành trình")
    st.caption("Kéo các thanh trượt để thử thay đổi vận tốc, cự ly, mớn nước hoặc gió biển — không làm đổi lịch cầu bến chính.")

    row_orig = df_active.iloc[[selected_idx]].copy()
    v_id = str(row_orig["Vessel_Hash_ID"].iloc[0])
    sog_orig = safe_col_scalar(row_orig, "sog", 12.0)
    dist_orig = safe_col_scalar(row_orig, "Dist_To_Berth_NM", 120.0)
    draft_orig = safe_col_scalar(row_orig, "draft", 9.0)
    wind_orig = safe_col_scalar(row_orig, "rtma_WIND_knots", 10.0)
    status_val = safe_col_scalar(row_orig, "status", 0.0)

    # BUOC 1: THU NGHIEM KICH BAN WHAT-IF
    with st.container(border=True):
        st.markdown(f"#### 🎛️ Bước 1: Thử nghiệm kịch bản cho tàu `{v_id}`")
        s1, s2, s3, s4, s5 = st.columns(5, vertical_alignment="bottom")
        sog_new = s1.slider("Vận tốc (hải lý/giờ)", 1.0, 35.0, float(np.clip(sog_orig, 1.0, 35.0)), 0.1, key=f"sim_sog_{selected_idx}")
        dist_new = s2.slider("Cự ly còn lại (hải lý)", 1.0, 2300.0, float(np.clip(dist_orig, 1.0, 2300.0)), 1.0, key=f"sim_dist_{selected_idx}")
        draft_new = s3.slider("Mớn nước (m)", 1.0, 22.0, float(np.clip(draft_orig, 1.0, 22.0)), 0.1, key=f"sim_draft_{selected_idx}")
        wind_new = s4.slider("Tốc độ gió biển (hải lý/giờ)", 0.0, 60.0, float(np.clip(wind_orig, 0.0, 60.0)), 1.0, key=f"sim_wind_{selected_idx}")
        sched_offset = s5.slider("Giả lập lệch lịch (giờ)", -12.0, 18.0, 4.5, 0.5, key=f"sim_off_{selected_idx}")

        row_sim = row_orig.copy()
        row_sim["sog"] = sog_new
        row_sim["Dist_To_Berth_NM"] = dist_new
        row_sim["draft"] = draft_new
        if "rtma_WIND_knots" in row_sim.columns:
            row_sim["rtma_WIND_knots"] = wind_new

        pred_base = df_pred.iloc[selected_idx]
        pred_sim = predict_eta_hours(row_sim, bundle, operational_mode=operational_mode).iloc[0]

        base_h = float(pred_base["Pred_Hours"])
        sim_h = float(pred_sim["Pred_Hours"])
        delta_h = sim_h - base_h
        half_w = float(pred_sim["Conformal_HalfWidth_h"])
        short_horizon = str(pred_sim["Pred_Horizon_Group"]).split(" (")[0]

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("🕒 Thời gian còn lại (Mới)", f"{sim_h:.1f} giờ", f"{delta_h:+.1f} giờ so với hiện tại")
        m2.metric("🛡️ Biên tác nghiệp" if operational_mode else "🛡️ Khoảng dự báo", f"+/- {half_w:.1f} giờ", f"[{pred_sim['Conformal_Lower_h']:.1f}h - {pred_sim['Conformal_Upper_h']:.1f}h]")
        m3.metric("🧭 Nhóm tiếp cận", short_horizon)
        warn_h = float(cfg["business"]["delay_warn_hours"])
        crit_h = float(cfg["business"]["delay_critical_hours"])
        sim_badge = "🔴 TRỄ NHIỀU" if sched_offset > crit_h else ("🟡 LƯU Ý" if abs(sched_offset) > warn_h else "🟢 ĐÚNG LỊCH")
        m4.metric("🚦 Cảnh báo giả lập", sim_badge, f"Lệch {sched_offset:+.1f} giờ")

        fig_cmp = go.Figure(
            data=[
                go.Bar(
                    y=["Hiện tại", "Kịch bản mới"],
                    x=[base_h, sim_h],
                    orientation="h",
                    marker_color=["#64748b", "#0284c7"],
                    text=[f"{base_h:.1f} giờ", f"{sim_h:.1f} giờ ({delta_h:+.1f}h)"],
                    textposition="auto",
                )
            ]
        )
        fig_cmp.update_layout(
            xaxis_title="Thời gian còn lại dự kiến (giờ)",
            height=155,
            margin=dict(l=10, r=20, t=10, b=20),
        )
        st.plotly_chart(fig_cmp, width="stretch")

    proc_row = apply_training_preprocessing(row_orig)
    lat_val = safe_col_scalar(proc_row, "latitude", 0.0)
    lon_val = safe_col_scalar(proc_row, "longitude", 0.0)
    area_val = safe_col_scalar(proc_row, "Area_Proxy", 0.0)

    c1, c2 = st.columns([1.05, 1.15])
    with c1:
        with st.container(border=True):
            st.markdown("#### 📍 Bước 2: Vị trí tàu & Tuyến về bến")
            pts = [{"Điểm": "Vị trí tàu", "lat": lat_val, "lon": lon_val}]
            has_berth = False
            if {"berth_lat", "berth_lon"}.issubset(proc_row.columns):
                blat = proc_row["berth_lat"].iloc[0]
                blon = proc_row["berth_lon"].iloc[0]
                if pd.notna(blat) and pd.notna(blon):
                    pts.append({"Điểm": "Bến đích", "lat": float(blat), "lon": float(blon)})
                    has_berth = True
            pts_df = pd.DataFrame(pts)
            fig_pos = px.scatter_map(
                pts_df,
                lat="lat",
                lon="lon",
                color="Điểm",
                zoom=3.8 if not has_berth else 4.2,
                height=340,
                color_discrete_map={"Vị trí tàu": "#0284c7", "Bến đích": "#ef4444"},
            )
            if has_berth:
                fig_pos.add_traces(
                    px.line_map(pts_df, lat="lat", lon="lon").update_traces(
                        line=dict(width=2, color="#64748b"),
                        showlegend=False,
                    ).data
                )
            fig_pos.update_traces(marker=dict(size=14), selector=dict(mode="markers"))
            fig_pos.update_layout(map_style="open-street-map", margin=dict(l=0, r=0, t=5, b=0))
            st.plotly_chart(fig_pos, width="stretch")

    with c2:
        with st.container(border=True):
            st.markdown("#### 🛡️ Bước 3: Độ tin cậy thực tế theo khung giờ")
            if {"Target_Hours", "Pred_Hours"}.issubset(df_pred.columns):
                eval_df = df_pred.dropna(subset=["Target_Hours", "Pred_Hours"]).copy()
                eval_df["Abs_Err"] = (eval_df["Pred_Hours"] - eval_df["Target_Hours"]).abs()
                eval_df["Covered_90"] = (
                    (eval_df["Target_Hours"] >= eval_df["Conformal_Lower_h"])
                    & (eval_df["Target_Hours"] <= eval_df["Conformal_Upper_h"])
                )
                eval_df["Khung thời gian"] = np.select(
                    [
                        eval_df["Target_Hours"] < 24.0,
                        (eval_df["Target_Hours"] >= 24.0) & (eval_df["Target_Hours"] < 72.0),
                        (eval_df["Target_Hours"] >= 72.0) & (eval_df["Target_Hours"] <= 168.0),
                    ],
                    [
                        "1. Dưới 24 giờ",
                        "2. 24 - 72 giờ",
                        "3. 3 - 7 ngày",
                    ],
                    default="4. Trên 7 ngày",
                )
                agg = (
                    eval_df.groupby("Khung thời gian", as_index=False)
                    .agg(
                        **{
                            "Số mẫu": ("Target_Hours", "count"),
                            "Sai số trung bình (giờ)": ("Abs_Err", "mean"),
                            "Sai số trung vị (giờ)": ("Abs_Err", "median"),
                            "Đúng trong khung an toàn (%)": ("Covered_90", lambda s: float(np.mean(s) * 100.0)),
                        }
                    )
                    .round(2)
                )
                fig_cov = px.bar(
                    agg,
                    x="Đúng trong khung an toàn (%)",
                    y="Khung thời gian",
                    orientation="h",
                    text_auto=".1f",
                    color_discrete_sequence=["#0284c7"],
                    labels={"Đúng trong khung an toàn (%)": "Tỷ lệ nằm đúng khung an toàn 90% (%)", "Khung thời gian": ""},
                )
                fig_cov.add_vline(x=90.0, line_dash="dash", line_color="#22c55e", annotation_text="Mục tiêu 90%")
                fig_cov.update_layout(xaxis=dict(range=[0, 108]), height=260, margin=dict(l=10, r=10, t=10, b=20))
                st.plotly_chart(fig_cov, width="stretch")

                with st.expander("🔍 Chi tiết số liệu kiểm chứng kỹ thuật", expanded=tech_mode):
                    st.dataframe(agg, width="stretch", hide_index=True)
                    le168 = eval_df[eval_df["Target_Hours"] <= 168.0]
                    if not le168.empty:
                        fig_err = px.histogram(
                            le168.head(1000),
                            x="Abs_Err",
                            color="Khung thời gian",
                            nbins=35,
                            labels={"Abs_Err": "Độ lệch tuyệt đối |Dự báo - Thực tế| (giờ)"},
                        )
                        fig_err.update_layout(height=240, margin=dict(l=10, r=10, t=10, b=20))
                        st.plotly_chart(fig_err, width="stretch")
            else:
                st.info("Tệp vừa tải lên chưa có thời điểm cập bến thực tế để đối chiếu độ tin cậy.")

    if tech_mode:
        meta = bundle.get("meta", {})
        fcols = meta.get("feature_cols", [])
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Chuỗi biến đổi Đặc trưng & Vector đầu vào X**")
        steps_tbl = pd.DataFrame([
            {"Bước": "1. Bút danh hóa định danh", "Chi tiết": f"Mã tàu chuẩn hóa -> {v_id} (HMAC/SHA-256, không chứa MMSI gốc)"},
            {"Bước": "2. Kiểm tra hợp lệ vật lý", "Chi tiết": f"sog = {sog_orig:.1f} kn (1..40), status = {status_val:.0f}"},
            {"Bước": "3. Hình học & Lượng giác M2/M3", "Chi tiết": f"Area_Proxy = {area_val:,.0f} m2; cog_sin/cos, heading_sin/cos"},
            {"Bước": "4. Động học hướng cảng & Chuỗi M8", "Chi tiết": "bearing_to_berth, approach_cos/sin, v_closing, eta_kinematic_prior"},
            {"Bước": "5. Vector đầu vào X", "Chi tiết": f"{len(fcols)} đặc trưng khớp cấu hình {bundle['key']}_meta.json"},
        ])
        st.dataframe(steps_tbl, width="stretch", hide_index=True)
