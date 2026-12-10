"""Tab 4: Phan tich Doi tau & Luu luong Hang hai (+ Bang doi sanh ky thuat 3-seed)."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import (
    load_ablation_summaries,
    load_acctempo_and_wape_tables,
    load_dama_tables,
    load_m7_plus_tables,
    load_shap_3m_tables,
    load_wilcoxon_summary,
)

_FEATURE_LABELS_VI = {
    "Dist_To_Berth_NM": "Cự ly tới bến (hải lý)",
    "sog": "Vận tốc tàu (hải lý/giờ)",
    "berth_lon": "Kinh độ bến đích",
    "berth_lat": "Vĩ độ bến đích",
    "longitude": "Kinh độ hiện tại",
    "latitude": "Vĩ độ hiện tại",
    "length": "Chiều dài tàu (m)",
    "width": "Chiều rộng tàu (m)",
    "draft": "Mớn nước (m)",
    "Area_Proxy": "Diện tích thân tàu",
    "Volume_Proxy": "Thể tích chiếm nước",
    "Is_Tanker": "Nhóm tàu dầu / hàng",
    "vessel_type": "Mã loại tàu",
    "cargo": "Nhóm hàng hóa",
    "status": "Trạng thái hành trình",
    "cog_sin": "Hướng di chuyển (sin)",
    "cog_cos": "Hướng di chuyển (cos)",
    "heading_sin": "Hướng mũi tàu (sin)",
    "heading_cos": "Hướng mũi tàu (cos)",
}


def render_tab4_eda_results(df_active: pd.DataFrame, tech_mode: bool = False) -> None:
    """Hien thi phan tich doi tau, yeu to anh huong va bang thuc nghiem 3-seed (tech_mode)."""
    st.subheader("Phân tích Đội tàu & Lưu lượng Hành hải")

    tables = load_dama_tables()
    corr_df = tables.get("corr", pd.DataFrame())
    horizon_df = tables.get("horizon", pd.DataFrame())

    # BUOC 1: TONG QUAN DOI TAU HIEN TAI
    unique_v = df_active.drop_duplicates(subset=["Vessel_Hash_ID"]) if "Vessel_Hash_ID" in df_active.columns else df_active
    n_vessels = len(unique_v)
    n_tanker = int((unique_v["Vessel_Group"] == "Tàu dầu (80-89)").sum()) if "Vessel_Group" in unique_v.columns else 0
    n_cargo = max(0, n_vessels - n_tanker)
    lt24_pct = 0.0
    if "Target_Hours" in unique_v.columns:
        th_v = pd.to_numeric(unique_v["Target_Hours"], errors="coerce")
        if th_v.notna().any():
            lt24_pct = float((th_v < 24.0).mean() * 100.0)

    with st.container(border=True):
        st.markdown("#### 🚢 Bước 1: Tổng quan đội tàu đang hoạt động")
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Tổng số tàu", f"{n_vessels:,} tàu")
        k2.metric("📦 Tàu hàng (70-79)", f"{n_cargo:,} tàu")
        k3.metric("🛢️ Tàu dầu (80-89)", f"{n_tanker:,} tàu")
        k4.metric("⚡ Sắp cập bến (< 24h)", f"{lt24_pct:.1f}%", "Trong luồng hiện tại")

    # BUOC 2: BAN DO & PHAN BO THOI GIAN DEN BEN
    with st.container(border=True):
        st.markdown("#### 🗺️ Bước 2: Bản đồ phân bố & Lưu lượng cập bến")
        m1, m2 = st.columns([1.15, 1.0])
        with m1:
            st.markdown("**Vị trí tàu hàng & tàu dầu trên biển**")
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
                    zoom=3.2,
                    height=350,
                    color_discrete_map={"Tàu hàng (70-79)": "#0284c7", "Tàu dầu (80-89)": "#f97316"},
                )

                port_captions = []
                if {"berth_lat", "berth_lon"}.issubset(df_active.columns):
                    berths = df_active[["berth_lat", "berth_lon"]].dropna()
                    if not berths.empty:
                        port_clusters = (
                            berths.assign(
                                _lat_r=berths["berth_lat"].round(1),
                                _lon_r=berths["berth_lon"].round(1),
                            )
                            .groupby(["_lat_r", "_lon_r"], as_index=False)
                            .agg(
                                port_lat=("berth_lat", "mean"),
                                port_lon=("berth_lon", "mean"),
                                n_records=("berth_lat", "size"),
                            )
                        )
                        hover_texts = [
                            f"<b>⚓ Cảng đích / Khu vực cầu bến</b><br>"
                            f"Vĩ độ: {r.port_lat:.4f}<br>"
                            f"Kinh độ: {r.port_lon:.4f}<br>"
                            f"Số lượt ghi nhận: {int(r.n_records):,}"
                            for r in port_clusters.itertuples()
                        ]
                        fig_m.add_trace(
                            go.Scattermap(
                                lat=port_clusters["port_lat"],
                                lon=port_clusters["port_lon"],
                                mode="markers+text",
                                marker=dict(size=18, color="#dc2626"),
                                text=["⚓ Cảng đích"] * len(port_clusters),
                                textposition="top center",
                                textfont=dict(size=12, color="#991b1b"),
                                hovertext=hover_texts,
                                hoverinfo="text",
                                name="⚓ Cảng đích (Bến cập)",
                            )
                        )
                        fig_m.update_layout(
                            map_center=dict(
                                lat=float(port_clusters["port_lat"].iloc[0]),
                                lon=float(port_clusters["port_lon"].iloc[0]),
                            )
                        )
                        port_captions = [
                            f"({r.port_lat:.4f}, {r.port_lon:.4f})"
                            for r in port_clusters.head(3).itertuples()
                        ]

                fig_m.update_layout(
                    map_style="open-street-map",
                    margin=dict(l=0, r=0, t=10, b=0),
                    legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0, title_text=""),
                )
                st.plotly_chart(fig_m, width="stretch")
                if port_captions:
                    st.caption(f"⚓ **Tọa độ cảng đích (Vĩ độ, Kinh độ):** {', '.join(port_captions)} *(điểm đỏ trên bản đồ)*")

        with m2:
            st.markdown("**Tỷ lệ tàu theo thời gian dự kiến đến bến (%)**")
            if not horizon_df.empty:
                ov = horizon_df[(horizon_df["scope"] == "Overall") & (horizon_df["version"] == "PREP_27")].copy()
                ov = ov[ov["pct"] > 0].copy()
                order_keys = ["H1_0_24h", "H2_24_48h", "H3_48_72h", "H4_72_168h", "H5_gt_168h", "H0_nonpos_or_nan"]
                label_map = {
                    "H0_nonpos_or_nan": "Khác / 0 giờ",
                    "H1_0_24h": "Dưới 24 giờ",
                    "H2_24_48h": "24 - 48 giờ",
                    "H3_48_72h": "48 - 72 giờ",
                    "H4_72_168h": "3 - 7 ngày",
                    "H5_gt_168h": "Trên 7 ngày",
                }
                ov["_order"] = ov["horizon"].map(lambda x: order_keys.index(x) if x in order_keys else 99)
                ov = ov.sort_values("_order", ascending=True)
                ordered_labels = ov["horizon"].map(lambda x: label_map.get(x, x)).tolist()
                ov["Nhóm"] = ordered_labels
                ov["Mức độ"] = ov["horizon"].map(
                    lambda x: "Khẩn cấp (<24h)" if x == "H1_0_24h" else ("Sắp tới (24-48h)" if x == "H2_24_48h" else "Bình thường")
                )
                fig_h = px.bar(
                    ov,
                    x="pct",
                    y="Nhóm",
                    orientation="h",
                    color="Mức độ",
                    text_auto=".1f",
                    category_orders={"Nhóm": ordered_labels},
                    color_discrete_map={"Khẩn cấp (<24h)": "#ef4444", "Sắp tới (24-48h)": "#f59e0b", "Bình thường": "#0284c7"},
                    labels={"Nhóm": "", "pct": "Tỷ lệ lưu lượng (%)"},
                )
                fig_h.update_layout(
                    height=350,
                    margin=dict(l=10, r=10, t=10, b=20),
                    showlegend=False,
                    yaxis=dict(categoryorder="array", categoryarray=list(reversed(ordered_labels))),
                )
                st.plotly_chart(fig_h, width="stretch")

    # BUOC 3: CAC YEU TO ANH HUONG
    with st.container(border=True):
        st.markdown("#### 🔍 Bước 3: Yếu tố ảnh hưởng mạnh nhất đến giờ cập bến")
        c1, c2 = st.columns([1.0, 1.05])
        with c1:
            st.markdown("**Mức độ ảnh hưởng của từng thông số (%)**")
            if not corr_df.empty:
                top_c = corr_df.dropna(subset=["prep27_spearman_rho"]).copy()
                top_c["abs_rho"] = top_c["prep27_spearman_rho"].abs()
                top_c = top_c.sort_values("abs_rho", ascending=True).tail(10)
                if tech_mode:
                    fig_c = px.bar(
                        top_c,
                        x="prep27_spearman_rho",
                        y="feature",
                        orientation="h",
                        color="prep27_pearson_r",
                        color_continuous_scale="RdBu",
                        labels={"prep27_spearman_rho": "Tương quan Spearman", "feature": "Đặc trưng kỹ thuật"},
                    )
                else:
                    top_c["Yếu tố"] = top_c["feature"].map(lambda f: _FEATURE_LABELS_VI.get(f, f))
                    top_c["Ảnh hưởng (%)"] = (top_c["abs_rho"] * 100.0).round(1)
                    fig_c = px.bar(
                        top_c,
                        x="Ảnh hưởng (%)",
                        y="Yếu tố",
                        orientation="h",
                        text_auto=".1f",
                        color_discrete_sequence=["#0284c7"],
                        labels={"Ảnh hưởng (%)": "Mức độ liên hệ (%)", "Yếu tố": ""},
                    )
                fig_c.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
                st.plotly_chart(fig_c, width="stretch")

        with c2:
            st.markdown("**Quan hệ Cự ly tới bến & Thời gian còn lại**")
            if {"Dist_To_Berth_NM", "Target_Hours"}.issubset(df_active.columns):
                sc_df = df_active.dropna(subset=["Dist_To_Berth_NM", "Target_Hours"]).head(1500)
                fig_s = px.scatter(
                    sc_df,
                    x="Dist_To_Berth_NM",
                    y="Target_Hours",
                    color="Horizon_Group" if "Horizon_Group" in sc_df.columns else None,
                    opacity=0.65,
                    labels={"Dist_To_Berth_NM": "Cự ly tới bến (hải lý)", "Target_Hours": "Thời gian còn lại (giờ)"},
                )
                fig_s.add_hline(y=168.0, line_dash="dash", line_color="#ef4444", annotation_text="Mốc 7 ngày (168 giờ)")
                fig_s.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
                st.plotly_chart(fig_s, width="stretch")
            else:
                st.info("Cần cả hai cột cự ly và thời gian còn lại để vẽ biểu đồ phân tán.")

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

        m7p_tables = load_m7_plus_tables()
        m7p_sum = m7p_tables.get("summary", pd.DataFrame())
        if not m7p_sum.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Đối chuẩn M7+ Conformal 3-Seed (7 Mô hình × 7 Biến thể)**")
            m7p_strat = sorted(m7p_sum["Stratum"].dropna().unique().tolist())
            sel_m7_st = st.selectbox(
                "Tầng đánh giá M7+",
                options=m7p_strat,
                index=m7p_strat.index("LE_168h") if "LE_168h" in m7p_strat else 0,
                key="m7p_stratum",
            )
            m7_sub = m7p_sum[m7p_sum["Stratum"] == sel_m7_st].copy()
            st.dataframe(m7_sub.round(3), width="stretch", hide_index=True)

        sup_tabs = load_acctempo_and_wape_tables()
        acc_df = sup_tabs.get("acctempo", pd.DataFrame())
        wape_df = sup_tabs.get("wape_mase", pd.DataFrame())
        if not acc_df.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Chẩn đoán AccTEMPO (4 lớp <24h, 24-72h, 72-168h, >168h)**")
            st.dataframe(acc_df.round(4), width="stretch", hide_index=True)
        if not wape_df.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Chuẩn hóa WAPE & MASE (303 cấu hình Engine v2.1 3-Seed)**")
            st.dataframe(wape_df.head(50).round(4), width="stretch", hide_index=True)
