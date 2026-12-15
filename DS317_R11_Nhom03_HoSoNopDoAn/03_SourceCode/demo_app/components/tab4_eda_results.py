"""Tab 2: Thong ke Doi tau, Ban do Cang & Phan bo Luu luong theo 5 Khung gio (+ Bang doi sanh 3-seed)."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import (
    HORIZON_LABELS,
    load_ablation_summaries,
    load_acctempo_and_wape_tables,
    load_dama_tables,
    load_m7_plus_tables,
    load_shap_3m_tables,
    load_wilcoxon_summary,
)

_FEATURE_LABELS_VI: Dict[str, str] = {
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

_HORIZON_SHORT_LABELS: Dict[str, str] = {
    HORIZON_LABELS[0]: "<= 24 giờ",
    HORIZON_LABELS[1]: "24 - 48 giờ",
    HORIZON_LABELS[2]: "48 - 72 giờ",
    HORIZON_LABELS[3]: "3 - 7 ngày",
    HORIZON_LABELS[4]: "> 7 ngày",
}

_HORIZON_COLORS: Dict[str, str] = {
    HORIZON_LABELS[0]: "#ef4444",
    HORIZON_LABELS[1]: "#f59e0b",
    HORIZON_LABELS[2]: "#0ea5e9",
    HORIZON_LABELS[3]: "#0284c7",
    HORIZON_LABELS[4]: "#64748b",
}


def _get_latest_fleet(df_src: pd.DataFrame) -> pd.DataFrame:
    """Lay ban tin moi nhat cho moi tau duy nhat theo Vessel_Hash_ID."""
    if df_src.empty or "Vessel_Hash_ID" not in df_src.columns:
        return df_src.copy()
    if "base_date_time" in df_src.columns:
        work = df_src.copy()
        work["_bdt_sort"] = pd.to_datetime(work["base_date_time"], errors="coerce")
        latest = (
            work.sort_values(["Vessel_Hash_ID", "_bdt_sort"], kind="mergesort")
            .groupby("Vessel_Hash_ID", as_index=False)
            .last()
            .drop(columns=["_bdt_sort"])
        )
        return latest
    return df_src.drop_duplicates(subset=["Vessel_Hash_ID"]).copy()


def _compute_horizon_counts(latest_df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Tong hop so tau va ty le (%) theo dung 5 khung gio chi tiet."""
    total = max(1, len(latest_df))
    counts_raw = (
        latest_df[group_col].value_counts().to_dict()
        if group_col in latest_df.columns and not latest_df.empty
        else {}
    )
    rows: List[Dict[str, object]] = []
    for h_lbl in HORIZON_LABELS:
        cnt = int(counts_raw.get(h_lbl, 0))
        rows.append(
            {
                "horizon": h_lbl,
                "short_label": _HORIZON_SHORT_LABELS[h_lbl],
                "count": cnt,
                "pct": (cnt / total) * 100.0 if not latest_df.empty else 0.0,
                "color": _HORIZON_COLORS[h_lbl],
            }
        )
    return pd.DataFrame(rows)


def _compute_port_clusters_and_zoom(
    map_df: pd.DataFrame,
    berth_source: pd.DataFrame,
    zoom_to_port: bool = True,
) -> Tuple[pd.DataFrame, Dict[str, float], float]:
    """Tinh toa do cum cang dich va muc zoom tu dong phu hop."""
    port_clusters = pd.DataFrame()
    if {"berth_lat", "berth_lon"}.issubset(berth_source.columns):
        berths = berth_source[["berth_lat", "berth_lon"]].dropna()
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
                .sort_values("n_records", ascending=False)
                .reset_index(drop=True)
            )

    if not port_clusters.empty:
        port_lat = float(port_clusters["port_lat"].iloc[0])
        port_lon = float(port_clusters["port_lon"].iloc[0])
        if zoom_to_port:
            if not map_df.empty:
                dlat_q50 = float(np.abs(map_df["latitude"] - port_lat).quantile(0.5))
                dlon_q50 = float(np.abs(map_df["longitude"] - port_lon).quantile(0.5))
                spread = max(0.08, max(dlat_q50, dlon_q50) * 2.4)
            else:
                spread = 0.45
            zoom = float(np.clip(8.5 - np.log2(spread / 0.6), 7.0, 10.5))
            return port_clusters, {"lat": port_lat, "lon": port_lon}, round(zoom, 2)

        # Che do toan tuyen ngoai khoi
        if not map_df.empty:
            dlat_q95 = float(np.abs(map_df["latitude"] - port_lat).quantile(0.95))
            dlon_q95 = float(np.abs(map_df["longitude"] - port_lon).quantile(0.95))
            spread = max(1.2, max(dlat_q95, dlon_q95) * 2.0)
            zoom = float(np.clip(6.6 - np.log2(spread / 2.5), 3.8, 6.2))
            center = {
                "lat": float(0.45 * port_lat + 0.55 * map_df["latitude"].median()),
                "lon": float(0.45 * port_lon + 0.55 * map_df["longitude"].median()),
            }
        else:
            zoom = 4.5
            center = {"lat": port_lat, "lon": port_lon}
        return port_clusters, center, round(zoom, 2)

    if not map_df.empty:
        return (
            port_clusters,
            {"lat": float(map_df["latitude"].median()), "lon": float(map_df["longitude"].median())},
            7.2 if zoom_to_port else 4.5,
        )
    return port_clusters, {"lat": 26.08, "lon": -80.12}, 7.5


def _build_fleet_map_figure(
    map_df: pd.DataFrame,
    port_clusters: pd.DataFrame,
    center: Dict[str, float],
    zoom: float,
    is_latest_only: bool,
) -> go.Figure:
    """Tao ban do Plotly full-width voi tooltip chi tiet va diem cang dich ro net."""
    fig = go.Figure()
    color_map = {"Tàu hàng (70-79)": "#0284c7", "Tàu dầu (80-89)": "#ea580c"}
    marker_size = 12 if is_latest_only else 8

    groups = (
        [g for g in ("Tàu hàng (70-79)", "Tàu dầu (80-89)") if g in set(map_df["Vessel_Group"])]
        if "Vessel_Group" in map_df.columns
        else ["Đội tàu"]
    )
    if not groups:
        groups = ["Đội tàu"]

    for grp in groups:
        sub = map_df[map_df["Vessel_Group"] == grp] if "Vessel_Group" in map_df.columns else map_df
        if sub.empty:
            continue

        hovers: List[str] = []
        has_pred = "Pred_Hours" in sub.columns
        has_target = "Target_Hours" in sub.columns
        has_bdt = "base_date_time" in sub.columns
        for _, r in sub.iterrows():
            v_id = r.get("Vessel_Hash_ID", "N/A")
            sog_v = pd.to_numeric(r.get("sog"), errors="coerce")
            dist_v = pd.to_numeric(r.get("Dist_To_Berth_NM"), errors="coerce")
            lines = [
                f"<b>🚢 {v_id}</b> ({grp})",
                f"Vận tốc: <b>{sog_v:.1f} hải lý/giờ</b>" if pd.notna(sog_v) else "Vận tốc: N/A",
                f"Cự ly tới bến: <b>{dist_v:,.1f} hải lý</b>" if pd.notna(dist_v) else "Cự ly: N/A",
            ]
            if has_pred and pd.notna(r.get("Pred_Hours")):
                lines.append(f"Dự kiến còn lại (ETA): <b>{float(r['Pred_Hours']):.1f} giờ</b>")
            if has_target and pd.notna(r.get("Target_Hours")):
                lines.append(f"Thực tế còn lại: <b>{float(r['Target_Hours']):.1f} giờ</b>")
            h_grp = r.get("Pred_Horizon_Group") or r.get("Horizon_Group")
            if pd.notna(h_grp):
                lines.append(f"Khung giờ: <b>{h_grp}</b>")
            if has_bdt and pd.notna(r.get("base_date_time")):
                lines.append(f"Cập nhật: {pd.to_datetime(r['base_date_time']).strftime('%d/%m/%Y %H:%M')}")
            hovers.append("<br>".join(lines))

        fig.add_trace(
            go.Scattermap(
                lat=sub["latitude"],
                lon=sub["longitude"],
                mode="markers",
                marker=dict(size=marker_size, color=color_map.get(grp, "#0284c7"), opacity=0.88),
                hovertext=hovers,
                hoverinfo="text",
                name=f"{grp} ({len(sub):,})",
            )
        )

    if not port_clusters.empty:
        port_hovers = [
            f"<b>⚓ Cảng đích / Khu vực cầu bến</b><br>"
            f"Vĩ độ: {r.port_lat:.4f}<br>"
            f"Kinh độ: {r.port_lon:.4f}<br>"
            f"Số tín hiệu hướng về cảng: {int(r.n_records):,}"
            for r in port_clusters.itertuples()
        ]
        fig.add_trace(
            go.Scattermap(
                lat=port_clusters["port_lat"],
                lon=port_clusters["port_lon"],
                mode="markers+text",
                marker=dict(size=20, color="#dc2626"),
                text=["⚓ Cảng đích"] * len(port_clusters),
                textposition="top center",
                textfont=dict(size=13, color="#991b1b"),
                hovertext=port_hovers,
                hoverinfo="text",
                name="⚓ Cảng đích (Bến cập)",
            )
        )

    fig.update_layout(
        map=dict(style="open-street-map", center=center, zoom=zoom),
        height=560,
        margin=dict(l=0, r=0, t=10, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0, title_text=""),
    )
    return fig


def render_tab4_eda_results(
    df_active: pd.DataFrame,
    df_pred: Optional[pd.DataFrame] = None,
    tech_mode: bool = False,
) -> None:
    """Hien thi thong ke doi tau, so tau theo 5 khung gio, ban do phong to zoom cang va doi soat 3-seed."""
    st.subheader("📊 Thống kê Đội tàu & Lưu lượng")

    tables = load_dama_tables()
    corr_df = tables.get("corr", pd.DataFrame())

    source_df = df_pred if (df_pred is not None and not df_pred.empty) else df_active
    n_signals = len(source_df)
    latest_v = _get_latest_fleet(source_df)
    n_vessels = len(latest_v)

    n_tanker = int((latest_v["Vessel_Group"] == "Tàu dầu (80-89)").sum()) if "Vessel_Group" in latest_v.columns else 0
    n_cargo = max(0, n_vessels - n_tanker)

    has_pred_h = "Pred_Horizon_Group" in latest_v.columns and "Pred_Hours" in latest_v.columns
    has_target_h = "Horizon_Group" in latest_v.columns and "Target_Hours" in latest_v.columns

    if has_pred_h:
        lt24_cnt = int((pd.to_numeric(latest_v["Pred_Hours"], errors="coerce") <= 24.0).sum())
    elif has_target_h:
        lt24_cnt = int((pd.to_numeric(latest_v["Target_Hours"], errors="coerce") <= 24.0).sum())
    else:
        lt24_cnt = 0
    lt24_pct = (lt24_cnt / max(1, n_vessels)) * 100.0 if n_vessels > 0 else 0.0

    # KHOI 1: TONG QUAN DOI TAU & SO TAU THEO 5 KHUNG GIO (CO 24H VA 48H)
    with st.container(border=True):
        st.markdown("#### 🚢 Bước 1: Tổng quan đội tàu & Số tàu theo 5 khung giờ")
        st.caption(
            f"Thống kê trên **{n_vessels:,} tàu duy nhất** (lấy bản tin mới nhất mỗi tàu / tổng **{n_signals:,} tín hiệu AIS**)."
        )
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Tổng đội tàu theo dõi", f"{n_vessels:,} tàu", f"Từ {n_signals:,} tín hiệu")
        k2.metric("📦 Tàu hàng (70-79)", f"{n_cargo:,} tàu", f"{(n_cargo / max(1, n_vessels) * 100.0):.1f}% đội tàu")
        k3.metric("🛢️ Tàu dầu (80-89)", f"{n_tanker:,} tàu", f"{(n_tanker / max(1, n_vessels) * 100.0):.1f}% đội tàu")
        k4.metric("⚡ Sắp cập bến (<= 24h)", f"{lt24_cnt:,} tàu", f"{lt24_pct:.1f}% đội tàu")

        view_options: List[Tuple[str, str]] = []
        if has_pred_h:
            view_options.append(("eta", "🤖 Đội tàu hiện tại (Dự báo ETA)"))
        if has_target_h:
            view_options.append(("ais", "🛰️ Đội tàu hiện tại (Thực tế AIS)"))

        state_key = "tab2_horizon_view_mode"
        valid_keys = [k for k, _ in view_options]
        if valid_keys:
            if st.session_state.get(state_key) not in valid_keys:
                st.session_state[state_key] = valid_keys[0]

            def _set_horizon_mode(val: str) -> None:
                st.session_state[state_key] = val

            st.markdown("**🎯 Nguồn phân loại khung giờ:**")
            btn_cols = st.columns(len(view_options))
            for col_btn, (opt_key, opt_label) in zip(btn_cols, view_options):
                is_active = st.session_state[state_key] == opt_key
                col_btn.button(
                    opt_label,
                    key=f"tab2_horizon_btn_{opt_key}",
                    type="primary" if is_active else "secondary",
                    width="stretch",
                    on_click=_set_horizon_mode,
                    args=(opt_key,),
                )
            h_view_mode = str(st.session_state[state_key])
        else:
            h_view_mode = ""

        if h_view_mode == "ais":
            h_table = _compute_horizon_counts(latest_v, "Horizon_Group")
            chart_title = f"Số tàu theo 5 khung giờ (Thực tế AIS - {n_vessels:,} tàu duy nhất)"
        else:
            col_use = "Pred_Horizon_Group" if has_pred_h else "Horizon_Group"
            h_table = _compute_horizon_counts(latest_v, col_use)
            chart_title = f"Số tàu theo 5 khung giờ (Dự báo ETA - {n_vessels:,} tàu duy nhất)"

        if not h_table.empty:
            h_cols = st.columns(5)
            for idx, r in h_table.iterrows():
                cnt_val = int(r["count"])
                pct_val = float(r["pct"])
                h_cols[idx].metric(
                    label=str(r["short_label"]),
                    value=f"{cnt_val:,} tàu",
                    delta=f"{pct_val:.1f}%",
                    delta_color="off",
                )

            y_vals = h_table["count"]
            bar_texts = [
                f"{int(r['count'])} tàu ({float(r['pct']):.1f}%)"
                for _, r in h_table.iterrows()
            ]
            hover_lines = [
                f"<b>{r['horizon']}</b><br>Số lượng: <b>{int(r['count']):,} tàu</b><br>Tỷ lệ: <b>{float(r['pct']):.2f}%</b>"
                for _, r in h_table.iterrows()
            ]
            fig_h = go.Figure(
                data=[
                    go.Bar(
                        x=h_table["short_label"],
                        y=y_vals,
                        marker_color=h_table["color"].tolist(),
                        text=bar_texts,
                        textposition="outside",
                        hovertext=hover_lines,
                        hoverinfo="text",
                        cliponaxis=False,
                    )
                ]
            )
            y_max = float(y_vals.max()) if len(y_vals) else 10.0
            fig_h.update_layout(
                title=chart_title,
                xaxis_title="Khung thời gian còn lại đến bến",
                yaxis=dict(title="Số lượng tàu", range=[0, max(5.0, y_max * 1.22)]),
                height=310,
                margin=dict(l=15, r=15, t=42, b=20),
                showlegend=False,
            )
            st.plotly_chart(fig_h, width="stretch")

    # KHOI 2: BAN DO PHONG TO FULL-WIDTH & TU DONG ZOOM VAO CANG
    with st.container(border=True):
        st.markdown("#### 🗺️ Bước 2: Bản đồ phân bố đội tàu & Cụm cảng đích")

        c_m1, c_m2, c_m3 = st.columns([1.25, 1.35, 1.15])
        zoom_choice = c_m1.radio(
            "Chế độ thu phóng bản đồ",
            options=["⚓ Zoom khu vực cảng (Mặc định)", "🌊 Toàn tuyến ngoài khơi"],
            horizontal=True,
            key="tab2_map_zoom_mode",
        )
        point_choice = c_m2.radio(
            "Hiển thị tàu trên bản đồ",
            options=["🚢 Vị trí mới nhất mỗi tàu", "📡 Toàn bộ tín hiệu (≤ 1,500)"],
            horizontal=True,
            key="tab2_map_point_mode",
        )
        vessel_filter = c_m3.selectbox(
            "Lọc loại tàu",
            options=["Tất cả loại tàu", "Tàu hàng (70-79)", "Tàu dầu (80-89)"],
            key="tab2_map_vessel_filter",
        )

        is_latest_only = point_choice.startswith("🚢")
        zoom_to_port = zoom_choice.startswith("⚓")

        base_map_df = latest_v if is_latest_only else source_df
        if vessel_filter != "Tất cả loại tàu" and "Vessel_Group" in base_map_df.columns:
            base_map_df = base_map_df[base_map_df["Vessel_Group"] == vessel_filter]

        if {"latitude", "longitude"}.issubset(base_map_df.columns):
            map_df = base_map_df.dropna(subset=["latitude", "longitude"]).head(1500).copy()
        else:
            map_df = pd.DataFrame()

        if not map_df.empty:
            port_clusters, map_center, map_zoom = _compute_port_clusters_and_zoom(
                map_df=map_df,
                berth_source=source_df,
                zoom_to_port=zoom_to_port,
            )
            fig_m = _build_fleet_map_figure(
                map_df=map_df,
                port_clusters=port_clusters,
                center=map_center,
                zoom=map_zoom,
                is_latest_only=is_latest_only,
            )
            st.plotly_chart(fig_m, width="stretch")

            port_str = (
                ", ".join(f"({r.port_lat:.4f}, {r.port_lon:.4f})" for r in port_clusters.head(3).itertuples())
                if not port_clusters.empty
                else "Chưa có tọa độ bến"
            )
            st.caption(
                f"⚓ **Cảng đích:** `{port_str}` | **Mức zoom:** `{map_zoom:.1f}` | "
                f"**Đang hiển thị:** `{len(map_df):,}` {'tàu duy nhất' if is_latest_only else 'tín hiệu AIS'}."
            )
        else:
            st.info("Chưa có dữ liệu tọa độ kinh độ/vĩ độ để hiển thị bản đồ.")

    # KHOI 3: CAC YEU TO ANH HUONG & PHAN TAN CU LY - THOI GIAN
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
            y_col = "Target_Hours" if "Target_Hours" in source_df.columns else ("Pred_Hours" if "Pred_Hours" in source_df.columns else None)
            h_col = "Horizon_Group" if "Horizon_Group" in source_df.columns else ("Pred_Horizon_Group" if "Pred_Horizon_Group" in source_df.columns else None)
            if y_col is not None and "Dist_To_Berth_NM" in source_df.columns:
                sc_df = source_df.dropna(subset=["Dist_To_Berth_NM", y_col]).head(1500)
                fig_s = px.scatter(
                    sc_df,
                    x="Dist_To_Berth_NM",
                    y=y_col,
                    color=h_col if h_col in sc_df.columns else None,
                    category_orders={h_col: list(HORIZON_LABELS)} if h_col in sc_df.columns else None,
                    color_discrete_map=_HORIZON_COLORS if h_col in sc_df.columns else None,
                    opacity=0.68,
                    labels={
                        "Dist_To_Berth_NM": "Cự ly tới bến (hải lý)",
                        y_col: "Thời gian còn lại (giờ)",
                        h_col: "Khung giờ",
                    },
                )
                fig_s.add_hline(y=24.0, line_dash="dot", line_color="#ef4444", annotation_text="24h")
                fig_s.add_hline(y=48.0, line_dash="dot", line_color="#f59e0b", annotation_text="48h")
                fig_s.add_hline(y=168.0, line_dash="dash", line_color="#64748b", annotation_text="7 ngày (168h)")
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
            st.markdown("**[Chế độ Kỹ thuật] Chẩn đoán chất lượng dữ liệu chuỗi thời gian AccTEMPO (V0_Raw18 - V3_Leak_Control)**")
            st.dataframe(acc_df.round(4), width="stretch", hide_index=True)
        if not wape_df.empty:
            st.markdown("---")
            st.markdown("**[Chế độ Kỹ thuật] Chuẩn hóa WAPE & MASE (303 cấu hình Engine v2.1 3-Seed)**")
            st.dataframe(wape_df.head(50).round(4), width="stretch", hide_index=True)
