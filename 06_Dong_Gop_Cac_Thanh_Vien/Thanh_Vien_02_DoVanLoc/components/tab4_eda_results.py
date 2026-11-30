"""Tab 4: Phan tich Doi tau & Luu luong Hang hai (+ Bang doi sanh ky thuat khi bat tech_mode)."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from components.data_loader import load_ablation_summaries, load_dama_tables


def render_tab4_eda_results(df_active: pd.DataFrame, tech_mode: bool = False) -> None:
    """Hien thi phan tich doi tau, yeu to anh huong va bang doi sanh ky thuat (neu bat tech_mode)."""
    st.subheader("Phân tích Đội tàu & Lưu lượng Hành hải")

    tables = load_dama_tables()
    corr_df = tables.get("corr", pd.DataFrame())
    horizon_df = tables.get("horizon", pd.DataFrame())

    c1, c2 = st.columns([1.0, 1.0])
    with c1:
        st.markdown("**Các yếu tố ảnh hưởng mạnh nhất đến thời gian cập bến**")
        if not corr_df.empty:
            top_c = corr_df.dropna(subset=["prep27_spearman_rho"]).copy()
            top_c["abs_rho"] = top_c["prep27_spearman_rho"].abs()
            top_c = top_c.sort_values("abs_rho", ascending=True).tail(10)
            fig_c = px.bar(
                top_c,
                x="prep27_spearman_rho",
                y="feature",
                orientation="h",
                color="prep27_pearson_r",
                color_continuous_scale="RdBu",
                labels={"prep27_spearman_rho": "Mức độ tương quan", "feature": "Thông số tàu"},
            )
            fig_c.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
            st.plotly_chart(fig_c, width="stretch")

    with c2:
        st.markdown("**Phân bổ mật độ tàu theo chân trời tiếp cận**")
        if not horizon_df.empty:
            ov = horizon_df[(horizon_df["scope"] == "Overall") & (horizon_df["version"] == "PREP_27")].copy()
            label_map = {
                "H0_nonpos_or_nan": "Khác / 0h",
                "H1_0_24h": "< 24h (Cận cảng)",
                "H2_24_48h": "24h - 48h",
                "H3_48_72h": "48h - 72h",
                "H4_72_168h": "72h - 168h (Ngoài khơi)",
                "H5_gt_168h": "> 168h (Viễn dương)",
            }
            ov["Nhóm"] = ov["horizon"].map(lambda x: label_map.get(x, x))
            fig_h = px.bar(
                ov,
                x="Nhóm",
                y="pct",
                color_discrete_sequence=["#0284c7"],
                labels={"Nhóm": "Chân trời tiếp cận", "pct": "Tỷ lệ lưu lượng (%)"},
            )
            fig_h.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
            st.plotly_chart(fig_h, width="stretch")

    m1, m2 = st.columns([1.15, 1.0])
    with m1:
        st.markdown("**Bản đồ phân bố đội tàu Cargo vs Tanker đang hoạt động**")
        if {"latitude", "longitude"}.issubset(df_active.columns):
            map_df = df_active.dropna(subset=["latitude", "longitude"]).head(1500)
        else:
            map_df = pd.DataFrame()
        if not map_df.empty:
            fig_m = px.scatter_map(
                map_df,
                lat="latitude",
                lon="longitude",
                color="Vessel_Group" if "Vessel_Group" in map_df.columns else None,
                hover_name="Vessel_Hash_ID" if "Vessel_Hash_ID" in map_df.columns else None,
                hover_data=[c for c in ["sog", "Dist_To_Berth_NM", "Target_Hours"] if c in map_df.columns],
                zoom=2.6,
                height=360,
                color_discrete_map={"Cargo (70-79)": "#0284c7", "Tanker (80-89)": "#f97316"},
            )
            fig_m.update_layout(map_style="open-street-map", margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fig_m, width="stretch")

    with m2:
        st.markdown("**Quan hệ Cự ly tới bến & Thời gian hành trình còn lại**")
        if {"Dist_To_Berth_NM", "Target_Hours"}.issubset(df_active.columns):
            sc_df = df_active.dropna(subset=["Dist_To_Berth_NM", "Target_Hours"]).head(1500)
            fig_s = px.scatter(
                sc_df,
                x="Dist_To_Berth_NM",
                y="Target_Hours",
                color="Horizon_Group" if "Horizon_Group" in sc_df.columns else None,
                opacity=0.65,
                labels={"Dist_To_Berth_NM": "Cự ly tới bến (NM)", "Target_Hours": "Thời gian còn lại (giờ)"},
            )
            fig_s.add_hline(y=168.0, line_dash="dash", line_color="#ef4444", annotation_text="Mốc 168h")
            fig_s.update_layout(height=360, margin=dict(l=10, r=10, t=10, b=20))
            st.plotly_chart(fig_s, width="stretch")
        else:
            st.info("Cần cả hai cột `Dist_To_Berth_NM` và `Target_Hours` để vẽ biểu đồ phân tán.")

    if tech_mode:
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Bảng Kết quả Thực nghiệm Chính thức Engine v2 (Trung bình 3 Fold)**")
        ab = load_ablation_summaries()
        merged = pd.concat([ab["runner1"], ab["runner2"]], ignore_index=True)
        if merged.empty:
            st.info("Không tìm thấy tệp master_summary.csv trong 06_Results/Runner_v2/.")
            return

        f1, f2 = st.columns(2)
        exps = ["Tất cả"] + sorted(merged["Experiment"].dropna().unique().tolist())
        sel_exp = f1.selectbox("Lọc theo Module (Experiment)", options=exps)
        models = ["Tất cả"] + sorted(merged["Model"].dropna().unique().tolist())
        sel_mod = f2.selectbox("Lọc theo Mô hình", options=models)

        sub = merged.copy()
        if sel_exp != "Tất cả":
            sub = sub[sub["Experiment"] == sel_exp]
        if sel_mod != "Tất cả":
            sub = sub[sub["Model"] == sel_mod]

        cols = [
            "Experiment",
            "Variant",
            "Model",
            "Num_Features",
            "MAE_hours",
            "RMSE_hours",
            "LE168_MAE_hours",
            "LE168_R2",
            "PICP_90_pct",
            "MPIW_hours",
            "AsymCost_w2_5",
        ]
        st.dataframe(sub[[c for c in cols if c in sub.columns]].round(3), width="stretch", hide_index=True)
