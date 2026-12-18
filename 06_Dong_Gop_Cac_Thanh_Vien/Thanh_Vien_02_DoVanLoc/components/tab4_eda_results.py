"""Tab 3: Thong ke Doi tau, Luu luong 5 khung gio & Ban do Cang (+ Doi soat 3-seed)."""

from __future__ import annotations

import html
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
from components.tab1_dispatch import clean_vessel_group

_FEATURE_LABELS_VI: Dict[str, str] = {
    "Dist_To_Berth_NM": "Cự ly tới bến",
    "sog": "Vận tốc tàu",
    "berth_lon": "Vị trí cảng đích",
    "berth_lat": "Vị trí cảng đích",
    "longitude": "Vị trí hiện tại của tàu",
    "latitude": "Vị trí hiện tại của tàu",
    "length": "Chiều dài tàu",
    "width": "Chiều rộng tàu",
    "draft": "Mớn nước",
    "Area_Proxy": "Diện tích thân tàu",
    "Volume_Proxy": "Thể tích chiếm nước",
    "Is_Tanker": "Loại tàu",
    "vessel_type": "Loại tàu",
    "cargo": "Nhóm hàng hóa",
    "status": "Trạng thái hành trình",
    "cog_sin": "Hướng hành trình",
    "cog_cos": "Hướng hành trình",
    "heading_sin": "Hướng mũi tàu",
    "heading_cos": "Hướng mũi tàu",
    "imputation_flag": "Độ đầy đủ tín hiệu AIS",
    "weather_missing_flag": "Độ đầy đủ dữ liệu thời tiết",
    "rtma_TMP_C": "Nhiệt độ không khí",
    "rtma_WIND_knots": "Tốc độ gió",
    "rtma_GUST_knots": "Gió giật",
    "rtma_VIS_nm": "Tầm nhìn",
}

_HORIZON_SHORT_LABELS: Dict[str, str] = {
    HORIZON_LABELS[0]: "<= 24 giờ",
    HORIZON_LABELS[1]: "24 - 48 giờ",
    HORIZON_LABELS[2]: "48 - 72 giờ",
    HORIZON_LABELS[3]: "3 - 7 ngày",
    HORIZON_LABELS[4]: "> 7 ngày",
}

_HORIZON_URGENCY_TAGS: Dict[str, str] = {
    HORIZON_LABELS[0]: "Khẩn cấp",
    HORIZON_LABELS[1]: "Ưu tiên",
    HORIZON_LABELS[2]: "Chuẩn bị",
    HORIZON_LABELS[3]: "Theo dõi",
    HORIZON_LABELS[4]: "Dài hạn",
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
    """Tong hop so tau, ty le (%) va co cau Tau hang/Tau dau theo dung 5 khung gio."""
    total = max(1, len(latest_df))
    has_group = group_col in latest_df.columns and not latest_df.empty
    has_vgrp = "Vessel_Group" in latest_df.columns and not latest_df.empty

    rows: List[Dict[str, object]] = []
    for h_lbl in HORIZON_LABELS:
        if has_group:
            sub = latest_df[latest_df[group_col] == h_lbl]
        else:
            sub = pd.DataFrame()
        cnt = int(len(sub))
        if has_vgrp and cnt > 0:
            tanker_cnt = int((sub["Vessel_Group"] == "Tàu dầu (80-89)").sum())
            cargo_cnt = max(0, cnt - tanker_cnt)
        else:
            tanker_cnt = 0
            cargo_cnt = cnt
        rows.append(
            {
                "horizon": h_lbl,
                "short_label": _HORIZON_SHORT_LABELS[h_lbl],
                "urgency": _HORIZON_URGENCY_TAGS[h_lbl],
                "count": cnt,
                "cargo_count": cargo_cnt,
                "tanker_count": tanker_cnt,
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
    tech_mode: bool = False,
) -> go.Figure:
    """Tao ban do Plotly voi tooltip chi tiet va diem cang dich ro net."""
    fig = go.Figure()
    color_map = {"Tàu hàng (70-79)": "#0284c7", "Tàu dầu (80-89)": "#ea580c"}
    marker_size = 11 if is_latest_only else 7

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

        grp_disp = clean_vessel_group(grp, tech_mode=tech_mode)
        hovers: List[str] = []
        has_pred = "Pred_Hours" in sub.columns
        has_target = "Target_Hours" in sub.columns
        has_bdt = "base_date_time" in sub.columns
        for _, r in sub.iterrows():
            v_id = r.get("Vessel_Hash_ID", "N/A")
            sog_v = pd.to_numeric(r.get("sog"), errors="coerce")
            dist_v = pd.to_numeric(r.get("Dist_To_Berth_NM"), errors="coerce")
            lines = [
                f"<b>🚢 {v_id}</b> | {grp_disp}",
                f"Vận tốc: <b>{sog_v:.1f} hải lý/giờ</b>" if pd.notna(sog_v) else "Vận tốc: N/A",
                f"Cự ly tới bến: <b>{dist_v:,.1f} hải lý</b>" if pd.notna(dist_v) else "Cự ly: N/A",
            ]
            if has_pred and pd.notna(r.get("Pred_Hours")):
                lines.append(f"Dự kiến còn lại: <b>{float(r['Pred_Hours']):.1f} giờ</b>")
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
                name=f"{grp_disp} - {len(sub):,}",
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
                mode="markers",
                marker=dict(size=18, color="#dc2626"),
                hovertext=port_hovers,
                hoverinfo="text",
                name="⚓ Cụm cảng đích",
            )
        )

    fig.update_layout(
        map=dict(style="open-street-map", center=center, zoom=zoom),
        height=500,
        margin=dict(l=0, r=0, t=8, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0, title_text=""),
    )
    return fig


def render_tab4_eda_results(
    df_active: pd.DataFrame,
    df_pred: Optional[pd.DataFrame] = None,
    tech_mode: bool = False,
) -> None:
    """Hien thi Tab 3: Thong ke Doi tau, Luu luong 5 Khung gio & Ban do Cang toan chieu rong."""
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

    cargo_lbl = "📦 Tàu hàng (70-79)" if tech_mode else "📦 Tàu hàng"
    tanker_lbl = "🛢️ Tàu dầu (80-89)" if tech_mode else "🛢️ Tàu dầu"

    # =========================================================================
    # Z-TOP: FLEET OVERVIEW 4 KPIs + SOURCE TOGGLE + 5-HORIZON URGENCY STRIP
    # =========================================================================
    with st.container(border=True):
        st.markdown("#### 🚢 Tổng quan đội tàu & Lưu lượng 5 khung giờ")
        st.caption(
            f"Thống kê trên **{n_vessels:,} tàu duy nhất** - lấy bản tin mới nhất mỗi tàu từ **{n_signals:,} tín hiệu AIS**."
        )
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Tổng đội tàu theo dõi", f"{n_vessels:,} tàu", f"Từ {n_signals:,} tín hiệu", delta_color="off")
        k2.metric(cargo_lbl, f"{n_cargo:,} tàu", f"{(n_cargo / max(1, n_vessels) * 100.0):.1f}% đội tàu", delta_color="off")
        k3.metric(tanker_lbl, f"{n_tanker:,} tàu", f"{(n_tanker / max(1, n_vessels) * 100.0):.1f}% đội tàu", delta_color="off")
        k4.metric("⚡ Sắp cập bến <= 24h", f"{lt24_cnt:,} tàu", f"{lt24_pct:.1f}% đội tàu", delta_color="off")

        view_options: List[Tuple[str, str]] = []
        if has_pred_h:
            view_options.append(("eta", "Dự báo cập bến"))
        if has_target_h:
            view_options.append(("ais", "Thực tế hành trình"))

        state_key = "tab3_horizon_view_mode"
        valid_keys = [k for k, _ in view_options]
        if valid_keys:
            if st.session_state.get(state_key) not in valid_keys:
                st.session_state[state_key] = valid_keys[0]
            opt_labels = {k: lbl for k, lbl in view_options}
            c_tog_lbl, c_tog_ctrl = st.columns([0.9, 2.1], vertical_alignment="center")
            c_tog_lbl.markdown("**🎯 Nguồn phân loại khung giờ:**")
            sel = c_tog_ctrl.segmented_control(
                "Nguồn phân loại khung giờ",
                options=valid_keys,
                format_func=lambda k: opt_labels[k],
                default=st.session_state[state_key],
                label_visibility="collapsed",
                key="tab3_horizon_segmented",
            )
            h_view_mode = str(sel) if sel in valid_keys else str(st.session_state[state_key])
            st.session_state[state_key] = h_view_mode
        else:
            h_view_mode = ""

        if h_view_mode == "ais":
            h_table = _compute_horizon_counts(latest_v, "Horizon_Group")
            src_tag = "Thực tế AIS"
        else:
            col_use = "Pred_Horizon_Group" if has_pred_h else "Horizon_Group"
            h_table = _compute_horizon_counts(latest_v, col_use)
            src_tag = "Dự báo ETA"

        if not h_table.empty:
            pill_cols = st.columns(5)
            for idx, r in h_table.iterrows():
                cnt_val = int(r["count"])
                pct_val = float(r["pct"])
                clr = str(r["color"])
                pill_html = "".join(
                    [
                        f'<div class="horizon-pill-card" style="border-top:3px solid {clr};">',
                        f'<div class="horizon-pill-tag" style="color:{clr};">● {html.escape(str(r["urgency"]))}</div>',
                        f'<div class="horizon-pill-title">{html.escape(str(r["short_label"]))}</div>',
                        f'<div class="horizon-pill-val">{cnt_val:,} tàu</div>',
                        f'<div class="horizon-pill-pct">{pct_val:.1f}% đội tàu</div>',
                        "</div>",
                    ]
                )
                pill_cols[idx].markdown(pill_html, unsafe_allow_html=True)

    # =========================================================================
    # Z-MIDDLE: RICH 5-HORIZON FLEET TRAFFIC VISUALIZATION [1.15, 1.0]
    # =========================================================================
    c_m_left, c_m_right = st.columns([1.15, 1.0], gap="medium")

    with c_m_left:
        with st.container(border=True):
            st.markdown("#### 📊 Lưu lượng 5 khung giờ")
            if not h_table.empty:
                y_vals = h_table["count"]
                bar_texts = [f"{int(r['count']):,} tàu | {float(r['pct']):.1f}%" for _, r in h_table.iterrows()]
                hover_lines = [
                    f"<b>{r['short_label']}</b> - {r['urgency']}<br>"
                    f"Số lượng: <b>{int(r['count']):,} tàu</b><br>"
                    f"Tỷ lệ: <b>{float(r['pct']):.1f}%</b><br>"
                    f"Tàu hàng: <b>{int(r['cargo_count']):,}</b> | Tàu dầu: <b>{int(r['tanker_count']):,}</b>"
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
                    title=f"Phân bổ {n_vessels:,} tàu theo khung giờ - {src_tag}",
                    xaxis_title="Khung thời gian còn lại đến bến",
                    yaxis=dict(title="Số lượng tàu", range=[0, max(5.0, y_max * 1.24)]),
                    height=310,
                    margin=dict(l=12, r=12, t=42, b=16),
                    showlegend=False,
                )
                st.plotly_chart(fig_h, width="stretch")

                st.caption("Tỷ trọng lưu lượng 5 khung giờ")
                fig_comp = go.Figure()
                for _, r in h_table.iterrows():
                    pct_v = float(r["pct"])
                    fig_comp.add_trace(
                        go.Bar(
                            y=["Tỷ trọng"],
                            x=[pct_v],
                            name=str(r["short_label"]),
                            orientation="h",
                            marker_color=str(r["color"]),
                            text=f"{pct_v:.0f}%" if pct_v >= 6.5 else "",
                            textposition="inside",
                            insidetextanchor="middle",
                            hovertemplate=(
                                f"<b>{r['short_label']}</b><br>"
                                f"Số tàu: {int(r['count']):,} | Tỷ trọng: {pct_v:.1f}%<extra></extra>"
                            ),
                        )
                    )
                fig_comp.update_layout(
                    barmode="stack",
                    xaxis=dict(visible=False, range=[0, 100]),
                    yaxis=dict(showticklabels=False),
                    height=115,
                    margin=dict(l=8, r=8, t=8, b=44),
                    legend=dict(orientation="h", yanchor="top", y=-0.12, x=0.0),
                )
                st.plotly_chart(fig_comp, width="stretch")
            else:
                st.info("Chưa có dữ liệu phân loại 5 khung giờ.")

    with c_m_right:
        with st.container(border=True):
            st.markdown("#### ⚖️ Cơ cấu Hàng & Dầu theo khung giờ")
            if not h_table.empty:
                st.caption("Phân tầng loại tàu cần cập bến")
                rev_h = h_table.iloc[::-1].copy()
                fig_split = go.Figure()
                fig_split.add_trace(
                    go.Bar(
                        y=rev_h["short_label"],
                        x=rev_h["cargo_count"],
                        name=clean_vessel_group("Tàu hàng (70-79)", tech_mode=tech_mode),
                        orientation="h",
                        marker_color="#0284c7",
                        text=rev_h["cargo_count"],
                        textposition="inside",
                        insidetextanchor="middle",
                    )
                )
                fig_split.add_trace(
                    go.Bar(
                        y=rev_h["short_label"],
                        x=rev_h["tanker_count"],
                        name=clean_vessel_group("Tàu dầu (80-89)", tech_mode=tech_mode),
                        orientation="h",
                        marker_color="#ea580c",
                        text=rev_h["tanker_count"],
                        textposition="inside",
                        insidetextanchor="middle",
                    )
                )
                fig_split.update_layout(
                    barmode="stack",
                    xaxis_title="Số tàu duy nhất",
                    yaxis_title="",
                    uniformtext_minsize=9,
                    uniformtext_mode="hide",
                    height=245,
                    margin=dict(l=10, r=12, t=42, b=12),
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0.0),
                )
                st.plotly_chart(fig_split, width="stretch")

                summary_tbl = h_table[["short_label", "urgency", "count", "pct"]].rename(
                    columns={
                        "short_label": "Khung giờ",
                        "urgency": "Mức ưu tiên",
                        "count": "Số tàu",
                        "pct": "Tỷ lệ %",
                    }
                )
                summary_tbl["Tỷ lệ %"] = summary_tbl["Tỷ lệ %"].astype(float).round(1)
                st.dataframe(
                    summary_tbl,
                    width="stretch",
                    hide_index=True,
                    height=212,
                    column_config={
                        "Tỷ lệ %": st.column_config.ProgressColumn(
                            "Tỷ lệ %",
                            format="%.1f%%",
                            min_value=0.0,
                            max_value=100.0,
                        )
                    },
                )
            else:
                st.info("Chưa có dữ liệu cơ cấu đội tàu theo khung giờ.")

    # =========================================================================
    # FULL WIDTH: INTERACTIVE FLEET MAP & PORT CLUSTERS
    # =========================================================================
    with st.container(border=True):
        st.markdown("#### 🗺️ Bản đồ phân bố đội tàu & Cụm cảng đích")

        c_m1, c_m2, c_m3 = st.columns([1.15, 1.15, 1.0], gap="medium")
        zoom_choice = c_m1.selectbox(
            "Chế độ thu phóng bản đồ",
            options=["⚓ Khu vực cảng", "🌊 Toàn tuyến ngoài khơi"],
            key="tab3_map_zoom_mode",
        )
        point_choice = c_m2.selectbox(
            "Hiển thị tàu trên bản đồ",
            options=["🚢 Vị trí mới nhất mỗi tàu", "📡 Tín hiệu gần nhất <= 1,500"],
            key="tab3_map_point_mode",
        )
        vessel_filter = c_m3.selectbox(
            "Lọc loại tàu",
            options=["Tất cả loại tàu", "Tàu hàng", "Tàu dầu"],
            key="tab3_map_vessel_filter",
        )

        is_latest_only = point_choice.startswith("🚢")
        zoom_to_port = zoom_choice.startswith("⚓")

        base_map_df = latest_v if is_latest_only else source_df
        if vessel_filter == "Tàu hàng" and "Vessel_Group" in base_map_df.columns:
            base_map_df = base_map_df[base_map_df["Vessel_Group"] == "Tàu hàng (70-79)"]
        elif vessel_filter == "Tàu dầu" and "Vessel_Group" in base_map_df.columns:
            base_map_df = base_map_df[base_map_df["Vessel_Group"] == "Tàu dầu (80-89)"]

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
                tech_mode=tech_mode,
            )
            st.plotly_chart(fig_m, width="stretch")

            if tech_mode:
                port_str = (
                    " | ".join(f"{r.port_lat:.4f}, {r.port_lon:.4f}" for r in port_clusters.head(3).itertuples())
                    if not port_clusters.empty
                    else "Chưa có tọa độ bến"
                )
                st.caption(
                    f"⚓ **Cảng đích:** {port_str} | **Mức zoom:** {map_zoom:.1f} | "
                    f"**Đang hiển thị:** {len(map_df):,} {'tàu duy nhất' if is_latest_only else 'tín hiệu AIS'}."
                )
            else:
                st.caption(
                    f"⚓ Đang hiển thị **{len(map_df):,} {'tàu duy nhất' if is_latest_only else 'tín hiệu AIS'}** "
                    f"trên **{len(port_clusters):,} cụm cảng đích**."
                )
        else:
            st.info("Chưa có dữ liệu tọa độ kinh độ/vĩ độ để hiển thị bản đồ.")

    # =========================================================================
    # Z-BOTTOM: FEATURE IMPACT & DISTANCE-VS-ETA SCATTER (+ TECH AUDIT)
    # =========================================================================
    with st.container(border=True):
        st.markdown("#### 🔍 Yếu tố ảnh hưởng mạnh nhất đến giờ cập bến")
        c1, c2 = st.columns([1.0, 1.05], gap="medium")
        with c1:
            st.markdown("**Mức độ ảnh hưởng của từng thông số**")
            if not corr_df.empty:
                top_c = corr_df.dropna(subset=["prep27_spearman_rho"]).copy()
                top_c["abs_rho"] = top_c["prep27_spearman_rho"].abs()
                if tech_mode:
                    top_c = top_c.sort_values("abs_rho", ascending=True).tail(10)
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
                    biz_c = (
                        top_c.groupby("Yếu tố", as_index=False)["abs_rho"]
                        .max()
                        .sort_values("abs_rho", ascending=True)
                        .tail(10)
                    )
                    biz_c["Ảnh hưởng %"] = (biz_c["abs_rho"] * 100.0).round(1)
                    fig_c = px.bar(
                        biz_c,
                        x="Ảnh hưởng %",
                        y="Yếu tố",
                        orientation="h",
                        text_auto=".1f",
                        color_discrete_sequence=["#0284c7"],
                        labels={"Ảnh hưởng %": "Mức độ liên hệ %", "Yếu tố": ""},
                    )
                fig_c.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
                st.plotly_chart(fig_c, width="stretch")
            else:
                st.info("Chưa có bảng tương quan đặc trưng DAMA để hiển thị.")

        with c2:
            st.markdown("**Quan hệ Cự ly tới bến & Thời gian còn lại**")
            y_col = "Target_Hours" if "Target_Hours" in source_df.columns else ("Pred_Hours" if "Pred_Hours" in source_df.columns else None)
            h_col = "Horizon_Group" if "Horizon_Group" in source_df.columns else ("Pred_Horizon_Group" if "Pred_Horizon_Group" in source_df.columns else None)
            if y_col is not None and "Dist_To_Berth_NM" in source_df.columns:
                sc_df = source_df.dropna(subset=["Dist_To_Berth_NM", y_col]).head(1500).copy()
                if not sc_df.empty:
                    if not tech_mode and h_col is not None and h_col in sc_df.columns:
                        sc_df["_horizon_disp"] = sc_df[h_col].map(lambda v: _HORIZON_SHORT_LABELS.get(v, str(v)))
                        color_col = "_horizon_disp"
                        cat_orders = {"_horizon_disp": [_HORIZON_SHORT_LABELS[h] for h in HORIZON_LABELS]}
                        cmap_use = {_HORIZON_SHORT_LABELS[h]: _HORIZON_COLORS[h] for h in HORIZON_LABELS}
                    else:
                        color_col = h_col if (h_col is not None and h_col in sc_df.columns) else None
                        cat_orders = {h_col: list(HORIZON_LABELS)} if color_col else None
                        cmap_use = _HORIZON_COLORS if color_col else None

                    fig_s = px.scatter(
                        sc_df,
                        x="Dist_To_Berth_NM",
                        y=y_col,
                        color=color_col,
                        category_orders=cat_orders,
                        color_discrete_map=cmap_use,
                        opacity=0.68,
                        labels={
                            "Dist_To_Berth_NM": "Cự ly tới bến - hải lý",
                            y_col: "Thời gian còn lại - giờ",
                            color_col or "Khung giờ": "Khung giờ",
                        },
                    )
                    fig_s.add_hline(y=24.0, line_dash="dot", line_color="#ef4444")
                    fig_s.add_hline(y=48.0, line_dash="dot", line_color="#f59e0b")
                    fig_s.add_hline(y=168.0, line_dash="dash", line_color="#64748b")
                    fig_s.add_annotation(
                        xref="paper", yref="y", x=0.99, y=24.0, text="24h",
                        showarrow=False, xanchor="right", yanchor="bottom", yshift=8,
                        font=dict(color="#ef4444", size=11),
                    )
                    fig_s.add_annotation(
                        xref="paper", yref="y", x=0.99, y=48.0, text="48h",
                        showarrow=False, xanchor="right", yanchor="bottom", yshift=8,
                        font=dict(color="#f59e0b", size=11),
                    )
                    fig_s.add_annotation(
                        xref="paper", yref="y", x=0.99, y=168.0, text="168h · 7 ngày",
                        showarrow=False, xanchor="right", yanchor="bottom", yshift=8,
                        font=dict(color="#64748b", size=11),
                    )
                    fig_s.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=20))
                    st.plotly_chart(fig_s, width="stretch")
                else:
                    st.info("Chưa có điểm dữ liệu cự ly và thời gian hợp lệ để vẽ biểu đồ phân tán.")
            else:
                st.info("Cần cả hai cột cự ly và thời gian còn lại để vẽ biểu đồ phân tán.")

    if tech_mode:
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Nhật ký Thực nghiệm Chính thức Engine v2.1 (Chuẩn 3 Seeds: 42, 100, 999)**")
        ab = load_ablation_summaries()
        merged = ab.get("experiment_log", pd.DataFrame())
        if merged.empty:
            st.info("Không tìm thấy tệp 06_Results/experiment_log.csv.")
        else:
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
            w_hors = sorted(w_df["Horizon"].dropna().unique().tolist())
            if w_hors:
                st.markdown("---")
                st.markdown("**[Chế độ Kỹ thuật] Kiểm định Ý nghĩa Thống kê Wilcoxon 35 cặp x 7 mô hình x 9 lượt (Holm-Bonferroni)**")
                wc1, wc2, wc3 = st.columns(3)
                w_cands = ["Tất cả"] + sorted(w_df["Cand_Variant"].dropna().unique().tolist())
                w_mods = ["Tất cả"] + sorted(w_df["Model"].dropna().unique().tolist())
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
            s_cfgs = sorted(add_df["config"].dropna().unique().tolist())
            s_mods = sorted(add_df["model"].dropna().unique().tolist())
            if s_cfgs and s_mods:
                st.markdown("---")
                st.markdown("**[Chế độ Kỹ thuật] Giải thích Mô hình SHAP Toàn tập Eval Fold 3 (~3.48M dòng, 12 cấu hình x 2 mô hình)**")
                sc1, sc2 = st.columns(2)
                sel_sc = sc1.selectbox("Cấu hình SHAP", options=s_cfgs, index=s_cfgs.index("C2") if "C2" in s_cfgs else 0, key="shap_cfg")
                sel_sm = sc2.selectbox("Mô hình SHAP", options=s_mods, key="shap_mod")

                add_row = add_df[(add_df["config"] == sel_sc) & (add_df["model"] == sel_sm)]
                if not add_row.empty:
                    r0 = add_row.iloc[0]
                    m1_col, m2_col, m3_col = st.columns(3)
                    m1_col.metric("Số dòng Fold 3", f"{int(r0['fold3_n']):,}")
                    m2_col.metric("Độ lệch cộng tính TB", f"{float(r0['mean_additivity_err']):.2e}")
                    m3_col.metric("Sai số tối đa (max)", f"{float(r0['max_additivity_err']):.2e}")

                tag = f"{sel_sc}_{str(sel_sm).lower()}"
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
            m7p_strat = sorted(m7p_sum["Stratum"].dropna().unique().tolist())
            if m7p_strat:
                st.markdown("---")
                st.markdown("**[Chế độ Kỹ thuật] Đối chuẩn M7+ Conformal 3-Seed (7 Mô hình x 7 Biến thể)**")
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
