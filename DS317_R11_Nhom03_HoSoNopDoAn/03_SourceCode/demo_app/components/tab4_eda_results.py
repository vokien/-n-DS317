"""Tab 4: Phan tich Doi tau & Luu luong Hang hai (+ Bang doi sanh ky thuat 3-seed)."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from components.data_loader import (
    load_ablation_summaries,
    load_dama_tables,
    load_shap_3m_tables,
    load_wilcoxon_summary,
)


def render_tab4_eda_results(df_active: pd.DataFrame, tech_mode: bool = False) -> None:
    """Hien thi phan tich doi tau, yeu to anh huong va bang thuc nghiem 3-seed (tech_mode)."""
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
        st.markdown("**Phân bổ tàu theo thời gian dự kiến cập bến**")
        if not horizon_df.empty:
            ov = horizon_df[(horizon_df["scope"] == "Overall") & (horizon_df["version"] == "PREP_27")].copy()
            label_map = {
                "H0_nonpos_or_nan": "Khác / 0 giờ",
                "H1_0_24h": "Dưới 24 giờ",
                "H2_24_48h": "24 - 48 giờ",
                "H3_48_72h": "48 - 72 giờ",
                "H4_72_168h": "3 - 7 ngày",
                "H5_gt_168h": "Trên 7 ngày",
            }
            ov["Nhóm"] = ov["horizon"].map(lambda x: label_map.get(x, x))
            fig_h = px.bar(
                ov,
                x="Nhóm",
                y="pct",
                color_discrete_sequence=["#0284c7"],
                labels={"Nhóm": "Thời gian dự kiến đến bến", "pct": "Tỷ lệ lưu lượng (%)"},
            )
            fig_h.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
            st.plotly_chart(fig_h, width="stretch")

    m1, m2 = st.columns([1.15, 1.0])
    with m1:
        st.markdown("**Bản đồ phân bố tàu hàng & tàu dầu đang hoạt động**")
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
                color_discrete_map={"Tàu hàng (70-79)": "#0284c7", "Tàu dầu (80-89)": "#f97316"},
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
        st.markdown("**[Chế độ Kỹ thuật] Nhật ký Thực nghiệm Chính thức Engine v2.1 (Chuẩn 3 Seeds: 42, 100, 999)**")
        ab = load_ablation_summaries()
        merged = ab.get("experiment_log", pd.DataFrame())
        if merged.empty:
            st.info("Không tìm thấy tệp 06_Results/experiment_log.csv.")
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
            "MAE_All_Mean",
            "MAE_All_Std",
            "LE168_MAE_Mean",
            "LE168_MAE_Std",
            "LE168_R2_Mean",
            "PICP_90_All_Mean",
            "MPIW_All_Mean",
            "AsymCost_w2_5_Mean",
        ]
        st.dataframe(sub[[c for c in cols if c in sub.columns]].round(4), width="stretch", hide_index=True)

        w_df = load_wilcoxon_summary()
        if not w_df.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Kiểm định Ý nghĩa Thống kê Wilcoxon 35 cặp x 7 mô hình x 9 lượt (Holm-Bonferroni)**")
            wc1, wc2, wc3 = st.columns(3)
            w_cands = ["Tất cả"] + sorted(w_df["Cand_Variant"].dropna().unique().tolist())
            w_mods = ["Tất cả"] + sorted(w_df["Model"].dropna().unique().tolist())
            w_hors = sorted(w_df["Horizon"].dropna().unique().tolist())
            sel_wc = wc1.selectbox("Biến thể đối chứng", options=w_cands, key="wil_cand")
            sel_wm = wc2.selectbox("Mô hình (Wilcoxon)", options=w_mods, key="wil_mod")
            sel_wh = wc3.selectbox(
                "Tầng đánh giá",
                options=w_hors,
                index=w_hors.index("LE_168h") if "LE_168h" in w_hors else 0,
                key="wil_hor",
            )
            w_sub = w_df[w_df["Horizon"] == sel_wh].copy()
            if sel_wc != "Tất cả":
                w_sub = w_sub[w_sub["Cand_Variant"] == sel_wc]
            if sel_wm != "Tất cả":
                w_sub = w_sub[w_sub["Model"] == sel_wm]
            w_cols = [
                "Ref_Baseline",
                "Cand_Variant",
                "Metric_Mode",
                "Model",
                "Horizon",
                "N_Runs",
                "Delta_Mean",
                "Trip_Win_Rate_avg",
                "Median_Trip_p_holm",
                "Sig_Trip_Folds_of_9",
                "Median_Row_p_holm",
            ]
            st.dataframe(w_sub[[c for c in w_cols if c in w_sub.columns]], width="stretch", hide_index=True)

        shap_tables = load_shap_3m_tables()
        add_df = shap_tables.get("additivity", pd.DataFrame())
        rank_df = shap_tables.get("ranking", pd.DataFrame())
        if not add_df.empty and not rank_df.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Giải thích Mô hình SHAP Toàn tập Eval Fold 3 (~3.48M dòng, 12 cấu hình x 2 mô hình)**")
            sc1, sc2 = st.columns(2)
            s_cfgs = sorted(add_df["config"].dropna().unique().tolist())
            s_mods = sorted(add_df["model"].dropna().unique().tolist())
            sel_sc = sc1.selectbox("Cấu hình SHAP", options=s_cfgs, index=s_cfgs.index("C2") if "C2" in s_cfgs else 0, key="shap_cfg")
            sel_sm = sc2.selectbox("Mô hình SHAP", options=s_mods, key="shap_mod")

            add_row = add_df[(add_df["config"] == sel_sc) & (add_df["model"] == sel_sm)]
            if not add_row.empty:
                r0 = add_row.iloc[0]
                m1_col, m2_col, m3_col = st.columns(3)
                m1_col.metric("Số dòng Fold 3", f"{int(r0['fold3_n']):,}")
                m2_col.metric("Độ lệch cộng tính TB", f"{float(r0['mean_additivity_err']):.2e}")
                m3_col.metric("Sai số tối đa (max)", f"{float(r0['max_additivity_err']):.2e}")

            tag = f"{sel_sc}_{sel_sm.lower()}"
            r_sub = rank_df[rank_df["tag"] == tag].sort_values("rank").head(15).copy()
            if not r_sub.empty:
                fig_sh = px.bar(
                    r_sub.sort_values("mean_abs_shap", ascending=True),
                    x="mean_abs_shap",
                    y="feature",
                    orientation="h",
                    color="mean_shap",
                    color_continuous_scale="RdBu",
                    labels={
                        "mean_abs_shap": f"Mean |SHAP| ({r_sub['unit'].iloc[0]})",
                        "feature": "Đặc trưng",
                        "mean_shap": "Mean SHAP",
                    },
                )
                fig_sh.update_layout(height=420, margin=dict(l=10, r=10, t=15, b=20))
                st.plotly_chart(fig_sh, width="stretch")
