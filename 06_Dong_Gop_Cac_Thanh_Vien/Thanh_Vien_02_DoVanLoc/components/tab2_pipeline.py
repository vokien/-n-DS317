"""Tab 2: Theo doi Hanh trinh tau & Kiem chung Do chinh xac theo Chan troi."""

from __future__ import annotations

from typing import Any, Dict

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from components.data_loader import safe_col_scalar
from components.model_inference import apply_training_preprocessing


def render_tab2_pipeline(
    df_active: pd.DataFrame,
    df_pred: pd.DataFrame,
    selected_idx: int,
    bundle: Dict[str, Any],
    tech_mode: bool = False,
) -> None:
    """Hien thi vi tri hanh trinh tau, do chinh xac thuc te va tuy chon doi soat ky thuat."""
    st.subheader("Theo dõi Hành trình & Độ chính xác Dự báo theo Nhóm Chân trời")
    st.caption("Giám sát vị trí tàu đang chọn trên bản đồ và đánh giá sai số thực tế theo 3 mốc tiếp cận cảng.")

    raw_row = df_active.iloc[[selected_idx]]
    proc_row = apply_training_preprocessing(raw_row)
    meta = bundle.get("meta", {})
    fcols = meta.get("feature_cols", [])

    sog_val = safe_col_scalar(raw_row, "sog", 0.0)
    dist_val = safe_col_scalar(raw_row, "Dist_To_Berth_NM", 0.0)
    draft_val = safe_col_scalar(raw_row, "draft", 0.0)
    status_val = safe_col_scalar(raw_row, "status", 0.0)
    area_val = safe_col_scalar(proc_row, "Area_Proxy", 0.0)
    lat_val = safe_col_scalar(proc_row, "latitude", 0.0)
    lon_val = safe_col_scalar(proc_row, "longitude", 0.0)

    c1, c2 = st.columns([1.05, 1.15])
    with c1:
        st.markdown("**1. Thông số hành hải tàu đang chọn & Bản đồ vị trí**")
        k1, k2, k3 = st.columns(3)
        k1.metric("Vận tốc (SOG)", f"{sog_val:.1f} kn")
        k2.metric("Cự ly tới bến", f"{dist_val:,.0f} NM")
        k3.metric("Mớn nước (Draft)", f"{draft_val:.1f} m")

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
            height=330,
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
        st.markdown("**2. Đánh giá độ chính xác theo 3 nhóm chân trời (<= 168h)**")
        if {"Target_Hours", "Pred_Hours"}.issubset(df_pred.columns):
            eval_df = df_pred.dropna(subset=["Target_Hours", "Pred_Hours"]).copy()
            eval_df["Abs_Err"] = (eval_df["Pred_Hours"] - eval_df["Target_Hours"]).abs()
            eval_df["Covered_90"] = (
                (eval_df["Target_Hours"] >= eval_df["Conformal_Lower_h"])
                & (eval_df["Target_Hours"] <= eval_df["Conformal_Upper_h"])
            )
            eval_df["Nhóm chân trời"] = np.select(
                [
                    eval_df["Target_Hours"] < 24.0,
                    (eval_df["Target_Hours"] >= 24.0) & (eval_df["Target_Hours"] < 72.0),
                    (eval_df["Target_Hours"] >= 72.0) & (eval_df["Target_Hours"] <= 168.0),
                ],
                ["1. < 24h (Cận cảng)", "2. 24h - 72h (Duyên hải)", "3. 72h - 168h (Ngoài khơi)"],
                default="4. > 168h (Đuôi dài)",
            )
            agg = (
                eval_df.groupby("Nhóm chân trời", as_index=False)
                .agg(
                    **{
                        "Số chuyến/bản tin": ("Target_Hours", "count"),
                        "Sai số TB MAE (h)": ("Abs_Err", "mean"),
                        "Sai số Trung vị (h)": ("Abs_Err", "median"),
                        "Tỷ lệ an toàn 90% (%)": ("Covered_90", lambda s: float(np.mean(s) * 100.0)),
                    }
                )
                .round(2)
            )
            st.dataframe(agg, width="stretch", hide_index=True)

            le168 = eval_df[eval_df["Target_Hours"] <= 168.0]
            if not le168.empty:
                fig_err = px.histogram(
                    le168.head(1000),
                    x="Abs_Err",
                    color="Nhóm chân trời",
                    nbins=35,
                    labels={"Abs_Err": "Sai số tuyệt đối |Dự báo - Thực tế| (giờ)"},
                )
                fig_err.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=20))
                st.plotly_chart(fig_err, width="stretch")
        else:
            st.info("Tập dữ liệu vừa tải lên chưa có giờ cập bến thực tế để đối chiếu sai số.")

    if tech_mode:
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Chuỗi biến đổi Đặc trưng & Vector đầu vào X**")
        if "berth_lon" in df_active.columns and df_active["berth_lon"].isna().all():
            st.warning(
                "Lưu ý kỹ thuật: Tập dữ liệu mẫu hiện tại đang để trống `berth_lon/berth_lat` và `rtma_*`, "
                "nên MAE đo trực tiếp trên tệp này sẽ cao hơn mốc `21.67h` trên Q4 Blind Test."
            )
        steps_tbl = pd.DataFrame([
            {"Bước": "1. Ẩn danh hóa", "Chi tiết": f"MMSI -> {raw_row['Vessel_Hash_ID'].iloc[0]} (SHA-256)"},
            {"Bước": "2. Kiểm tra hợp lệ vật lý", "Chi tiết": f"sog = {sog_val:.1f} kn (1..40), status = {status_val:.0f}"},
            {"Bước": "3. Hình học & Góc lượng giác", "Chi tiết": f"Area_Proxy = {area_val:,.0f} m2; cog_sin/cos, heading_sin/cos"},
            {"Bước": "4. Động học hướng cảng", "Chi tiết": "bearing_to_berth, approach_cos/sin, v_closing, v_cross, delta_lon/lat"},
            {"Bước": "5. Vector đầu vào X", "Chi tiết": f"{len(fcols)} đặc trưng khớp cấu hình {bundle['key']}_meta.json"},
        ])
        st.dataframe(steps_tbl, width="stretch", hide_index=True)
