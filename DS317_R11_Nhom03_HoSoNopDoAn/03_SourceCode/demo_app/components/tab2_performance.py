"""Tab 2: Hieu qua dieu phoi & Tong hop rui ro cau ben."""

from __future__ import annotations

import html
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.tab1_dispatch import (
    HORIZON_FILTER_OPTIONS,
    _assign_berths_and_conflicts,
    clean_vessel_group,
    format_horizon_option,
    init_shared_dispatch_state,
    short_berth_label,
    short_vessel_id,
    sync_widget_state,
)


def _extract_berth_conflict_pairs(
    view_df: pd.DataFrame,
    turnaround_buf_h: float,
) -> List[Dict[str, Any]]:
    """Trich xuat cac cap tau trung khung gio tren cung cau ben."""
    if view_df.empty or "Berth_Assigned" not in view_df.columns:
        return []
    pairs: List[Dict[str, Any]] = []
    for berth_name, grp in view_df.groupby("Berth_Assigned", sort=False):
        ordered = grp.sort_values("Pred_Hours").reset_index(drop=True)
        for i in range(len(ordered) - 1):
            a = ordered.iloc[i]
            b = ordered.iloc[i + 1]
            eta_a = float(a["Pred_Hours"])
            eta_b = float(b["Pred_Hours"])
            gap_h = abs(eta_b - eta_a)
            if gap_h < turnaround_buf_h:
                pairs.append(
                    {
                        "berth": short_berth_label(str(berth_name)),
                        "v1": short_vessel_id(str(a["Vessel_Hash_ID"])),
                        "v2": short_vessel_id(str(b["Vessel_Hash_ID"])),
                        "eta1_h": eta_a,
                        "eta2_h": eta_b,
                        "gap_h": gap_h,
                        "action": "Chuyển bến / Giảm tốc",
                    }
                )
    pairs.sort(key=lambda item: (item["gap_h"], item["eta1_h"]))
    return pairs


def _build_conflict_alert_html(
    conflict_pairs: List[Dict[str, Any]],
    turnaround_buf_h: float,
) -> str:
    """Tao the canh bao trung cau ben noi bat bang HTML phang khong thut le."""
    if not conflict_pairs:
        return "".join(
            [
                '<div class="conflict-ok-box">',
                f"✅ Không phát hiện cặp tàu trùng cầu bến trong ngưỡng an toàn {turnaround_buf_h:.1f} giờ.",
                "</div>",
            ]
        )

    max_show = 5
    shown = conflict_pairs[:max_show]
    parts: List[str] = [
        '<div class="conflict-alert-box">',
        '<div class="conflict-alert-hdr">',
        "<span>🚨 Cảnh báo trùng cầu bến</span>",
        f'<span class="conflict-count-pill">{len(conflict_pairs)} cặp xung đột</span>',
        "</div>",
    ]
    for p in shown:
        parts.extend(
            [
                '<div class="conflict-pair-row">',
                f'<span class="conflict-berth-badge">{html.escape(str(p["berth"]))}</span>',
                f'<span><strong>{html.escape(str(p["v1"]))}</strong> vs <strong>{html.escape(str(p["v2"]))}</strong></span>',
                f'<span class="conflict-gap-pill">cách {p["gap_h"]:.1f} giờ &lt; ngưỡng {turnaround_buf_h:.1f} giờ</span>',
                f'<span class="conflict-action-txt">→ {html.escape(str(p["action"]))}</span>',
                "</div>",
            ]
        )
    if len(conflict_pairs) > max_show:
        rem = len(conflict_pairs) - max_show
        parts.append(
            f'<div class="kpi-mini-note" style="margin:0.35rem 0 0 0.1rem;">'
            f"+{rem} cặp xung đột khác được liệt kê đầy đủ trong bảng điều độ bên dưới."
            "</div>"
        )
    parts.append("</div>")
    return "".join(parts)


def _build_berth_slot_strip_fig(view_df: pd.DataFrame) -> go.Figure:
    """Ve dai phan bo gio cap ben theo tung cau ben de thay ro cum trung gio."""
    fig = go.Figure()
    work = view_df.copy()
    work["Berth_Short"] = work["Berth_Assigned"].map(lambda x: short_berth_label(str(x)))
    work["Vessel_Short"] = work["Vessel_Hash_ID"].map(lambda x: short_vessel_id(str(x)))

    safe_df = work[~work["Berth_Conflict"]]
    conf_df = work[work["Berth_Conflict"]]

    if not safe_df.empty:
        fig.add_trace(
            go.Scatter(
                x=safe_df["Pred_Hours"],
                y=safe_df["Berth_Short"],
                mode="markers",
                name="An toàn",
                marker=dict(size=10, color="#22c55e", line=dict(width=1, color="#0f172a")),
                text=safe_df["Vessel_Short"],
                hovertemplate="<b>%{text}</b><br>Bến: %{y}<br>Dự kiến còn: %{x:.1f} giờ<extra></extra>",
            )
        )
    if not conf_df.empty:
        fig.add_trace(
            go.Scatter(
                x=conf_df["Pred_Hours"],
                y=conf_df["Berth_Short"],
                mode="markers",
                name="Trùng bến",
                marker=dict(symbol="diamond", size=12, color="#ef4444", line=dict(width=1.5, color="#0f172a")),
                text=conf_df["Vessel_Short"],
                hovertemplate="<b>⚠️ %{text}</b><br>Bến: %{y}<br>Dự kiến còn: %{x:.1f} giờ<extra></extra>",
            )
        )

    max_x = max(24.0, float(work["Pred_Hours"].max()) * 1.08)
    fig.update_layout(
        xaxis=dict(title="Thời gian còn lại - giờ", range=[-2.0, max_x], zeroline=False),
        yaxis=dict(title="", automargin=True),
        height=148,
        margin=dict(l=8, r=10, t=28, b=28),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0.0, xanchor="left"),
    )
    return fig


def _render_left_risk_panel(
    view_df: pd.DataFrame,
    turnaround_buf_h: float,
    hourly_rate: float,
) -> None:
    """Hien thi cot trai: Tong hop rui ro & Canh bao trung ben."""
    with st.container(border=True):
        st.markdown("#### 🛡️ Tổng hợp rủi ro & Cảnh báo trùng bến")
        if view_df.empty:
            st.info("Không có tàu nào thuộc khung thời gian đã chọn để tổng hợp rủi ro.")
            return

        n_conf = int(view_df["Berth_Conflict"].sum())
        n_red = int((view_df["Risk_Level"] == "ĐỎ").sum())
        n_yellow = int((view_df["Risk_Level"] == "VÀNG").sum())
        n_green = int((view_df["Risk_Level"] == "XANH").sum())
        total_risk_usd = float(view_df["Est_Idle_Cost_USD"].sum())
        save_usd = total_risk_usd * 0.42
        avg_abs_off = float(np.abs(view_df["Self_Reported_Offset_h"]).mean())

        risk_kpis_html = "".join(
            [
                '<div class="risk-kpi-grid">',
                '<div class="risk-kpi-card">',
                '<div class="risk-kpi-lbl">🚢 Hàng đợi</div>',
                f'<div class="risk-kpi-val">{len(view_df)} tàu</div>',
                f'<div class="risk-kpi-delta">{n_red} trễ · {n_conf} trùng bến</div>',
                "</div>",
                '<div class="risk-kpi-card" style="border-top-color:#ef4444;">',
                '<div class="risk-kpi-lbl">💸 Chi phí rủi ro</div>',
                f'<div class="risk-kpi-val">${total_risk_usd:,.0f}</div>',
                '<div class="risk-kpi-delta">USD nếu theo giờ tự báo</div>',
                "</div>",
                '<div class="risk-kpi-card" style="border-top-color:#16a34a;">',
                '<div class="risk-kpi-lbl">💰 Tiết kiệm</div>',
                f'<div class="risk-kpi-val">${save_usd:,.0f}</div>',
                '<div class="risk-kpi-delta">USD nhờ điều phối sớm</div>',
                "</div>",
                "</div>",
            ]
        )
        st.markdown(risk_kpis_html, unsafe_allow_html=True)

        conflict_pairs = _extract_berth_conflict_pairs(view_df, turnaround_buf_h=turnaround_buf_h)
        st.markdown(_build_conflict_alert_html(conflict_pairs, turnaround_buf_h), unsafe_allow_html=True)

        r_left, r_right = st.columns([0.95, 1.05], gap="small")
        with r_left:
            breakdown_html = "".join(
                [
                    '<div class="vessel-spec-grid-2">',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">🟢 Đúng lịch</div><div class="vessel-spec-val">{n_green} tàu</div></div>',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">🟡 Lưu ý</div><div class="vessel-spec-val">{n_yellow} tàu</div></div>',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">🔴 Trễ nhiều</div><div class="vessel-spec-val">{n_red} tàu</div></div>',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">⚠️ Trùng bến</div><div class="vessel-spec-val">{n_conf} tàu</div></div>',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">⏱️ Lệch TB</div><div class="vessel-spec-val">{avg_abs_off:.1f} giờ</div></div>',
                    f'<div class="vessel-spec-card"><div class="vessel-spec-lbl">💵 Giờ chờ</div><div class="vessel-spec-val">${hourly_rate:,.0f}/h</div></div>',
                    "</div>",
                ]
            )
            st.markdown(breakdown_html, unsafe_allow_html=True)
            st.caption("Tiết kiệm ước tính 42% nhờ báo hoa tiêu, tàu kéo & đổi ca sớm.")

        with r_right:
            fig_pie = go.Figure(
                data=[
                    go.Pie(
                        labels=[
                            f"🟢 Đúng ({n_green})",
                            f"🟡 Lưu ý ({n_yellow})",
                            f"🔴 Trễ ({n_red})",
                        ],
                        values=[n_green, n_yellow, n_red],
                        hole=0.56,
                        sort=False,
                        marker=dict(colors=["#22c55e", "#f59e0b", "#ef4444"]),
                        textinfo="percent",
                        insidetextorientation="horizontal",
                        hovertemplate="<b>%{label}</b><br>Số tàu: %{value}<br>Tỷ trọng: %{percent}<extra></extra>",
                    )
                ]
            )
            fig_pie.update_layout(
                title="Tỷ trọng cảnh báo",
                height=215,
                margin=dict(l=4, r=4, t=32, b=6),
                showlegend=True,
                legend=dict(orientation="h", yanchor="top", y=-0.04, x=0.02),
            )
            st.plotly_chart(fig_pie, width="stretch")

        st.caption("Phân bổ khe giờ cập bến theo cầu bến")
        st.plotly_chart(_build_berth_slot_strip_fig(view_df), width="stretch")


def _render_right_eval_panel(df_pred: pd.DataFrame) -> Optional[Dict[str, Any]]:
    """Hien thi cot phai: Danh gia hieu qua dieu phoi thuc te (4 chi so van hanh)."""
    with st.container(border=True):
        st.markdown("#### 🎯 Đánh giá hiệu quả điều phối thực tế")
        st.caption("Đối chiếu giờ hệ thống dự báo với giờ tàu cập bến thực tế.")

        if not {"Target_Hours", "Pred_Hours"}.issubset(df_pred.columns):
            st.info("Tệp vừa tải lên chưa có cột giờ cập bến thực tế để tính 4 chỉ số đối chiếu.")
            return None

        eval_df = df_pred.dropna(subset=["Target_Hours", "Pred_Hours"]).copy()
        if eval_df.empty:
            st.info("Chưa có dữ liệu giờ cập bến thực tế để tính 4 chỉ số điều phối.")
            return None

        f_r1_c1, f_r1_c2 = st.columns(2)
        scope_4 = f_r1_c1.selectbox(
            "Nhóm tàu đánh giá",
            options=["Tàu sắp vào <= 24 giờ", "Tất cả tàu 0 - 7 ngày"],
            index=0,
            key="tab2_eval_scope",
            help="Thực tế cảng thường gọi tổ bốc xếp khi tàu còn trong khung <= 24 giờ.",
        )
        delta_jit = float(
            f_r1_c2.selectbox(
                "Sai số lịch bến",
                options=[1.0, 2.0, 3.0],
                index=1,
                format_func=lambda v: f"±{v:.0f} giờ",
                key="tab2_eval_jit",
            )
        )

        f_r2_c1, f_r2_c2 = st.columns(2)
        h_sub = float(
            f_r2_c1.selectbox(
                "Tầm gần bờ hoa tiêu",
                options=[6.0, 12.0],
                index=1,
                format_func=lambda v: f"Còn <= {v:.0f} giờ",
                key="tab2_eval_hsub",
            )
        )
        delta_srv = float(
            f_r2_c2.selectbox(
                "Sai số đón hoa tiêu",
                options=[0.5, 1.0],
                index=1,
                format_func=lambda v: f"±{v:.1f} giờ",
                key="tab2_eval_srv",
            )
        )

        yt_all = pd.to_numeric(eval_df["Target_Hours"], errors="coerce").to_numpy(dtype=np.float64)
        yp_all = pd.to_numeric(eval_df["Pred_Hours"], errors="coerce").to_numpy(dtype=np.float64)
        valid = np.isfinite(yt_all) & np.isfinite(yp_all)
        yt_all, yp_all = yt_all[valid], yp_all[valid]
        if len(yt_all) == 0:
            st.info("Cột `Target_Hours` chưa có giá trị số hợp lệ để tính 4 chỉ số điều phối.")
            return None

        if "<= 24 giờ" in scope_4 and np.any(yt_all <= 24.0):
            m_sc = yt_all <= 24.0
            yt, yp = yt_all[m_sc], yp_all[m_sc]
            scope_lbl = "<= 24h"
        else:
            yt, yp = yt_all, yp_all
            scope_lbl = "0-7 ngày"

        idle_arr = np.maximum(0.0, yt - yp)
        wait_arr = np.maximum(0.0, yp - yt)
        abs_err = np.abs(yt - yp)
        abs_err_all = np.abs(yt_all - yp_all)

        mean_idle = float(np.mean(idle_arr))
        mean_wait = float(np.mean(wait_arr))
        jit_rate = float(np.mean(abs_err <= delta_jit) * 100.0)

        sub_mask = yt_all <= h_sub
        if np.any(sub_mask):
            service_rate = float(np.mean(abs_err_all[sub_mask] <= delta_srv) * 100.0)
            n_sub = int(np.sum(sub_mask))
        else:
            service_rate = 0.0
            n_sub = 0

        k_r1_c1, k_r1_c2 = st.columns(2)
        with k_r1_c1:
            st.metric("👷 Cảng chờ tàu", f"{mean_idle:.2f} giờ", f"Phạm vi {scope_lbl}", delta_color="off")
            st.markdown(
                '<div class="kpi-mini-note">Tàu đến muộn hơn dự báo - bến và tổ cẩu chờ rỗng.</div>',
                unsafe_allow_html=True,
            )
        with k_r1_c2:
            st.metric("✅ Cập bến đúng lịch", f"{jit_rate:.1f}%", f"Sai số ±{delta_jit:.0f} giờ", delta_color="off")
            st.markdown(
                f'<div class="kpi-mini-note">Đo trên <strong>{len(yt):,} lượt</strong> thuộc nhóm {html.escape(scope_lbl)}.</div>',
                unsafe_allow_html=True,
            )

        k_r2_c1, k_r2_c2 = st.columns(2)
        with k_r2_c1:
            st.metric("🚤 Đúng giờ đón hoa tiêu", f"{service_rate:.1f}%", f"<= {h_sub:.0f}h | ±{delta_srv:.1f}h", delta_color="off")
            st.markdown(
                f'<div class="kpi-mini-note">Đo trên <strong>{n_sub:,} lượt</strong> gần bờ - giảm hủy tàu kéo.</div>',
                unsafe_allow_html=True,
            )
        with k_r2_c2:
            st.metric("⚓ Tàu neo chờ bến", f"{mean_wait:.2f} giờ", f"Phạm vi {scope_lbl}", delta_color="off")
            st.markdown(
                '<div class="kpi-mini-note">Tàu đến sớm hơn dự báo - phải neo ngoài luồng chờ bến.</div>',
                unsafe_allow_html=True,
            )

        ch_l, ch_r = st.columns(2)
        with ch_l:
            fig_t = go.Figure(
                data=[
                    go.Bar(
                        x=["👷 Cảng chờ", "⚓ Tàu neo chờ"],
                        y=[mean_idle, mean_wait],
                        marker_color=["#ef4444", "#f59e0b"],
                        text=[f"{mean_idle:.2f}h", f"{mean_wait:.2f}h"],
                        textposition="auto",
                    )
                ]
            )
            fig_t.update_layout(
                title="Giờ chờ lãng phí",
                yaxis_title="Giờ / lượt",
                height=225,
                margin=dict(l=12, r=10, t=38, b=18),
            )
            st.plotly_chart(fig_t, width="stretch")

        with ch_r:
            lo_all = pd.to_numeric(eval_df["Conformal_Lower_h"], errors="coerce").to_numpy(dtype=np.float64)[valid]
            hi_all = pd.to_numeric(eval_df["Conformal_Upper_h"], errors="coerce").to_numpy(dtype=np.float64)[valid]
            if "<= 24 giờ" in scope_4 and np.any(yt_all <= 24.0):
                lo_sc, hi_sc = lo_all[yt_all <= 24.0], hi_all[yt_all <= 24.0]
            else:
                lo_sc, hi_sc = lo_all, hi_all
            cov90 = float(np.mean((yt >= lo_sc) & (yt <= hi_sc)) * 100.0)
            fig_r = go.Figure(
                data=[
                    go.Bar(
                        x=["✅ Đúng lịch", "🚤 Hoa tiêu", "🛡️ An toàn"],
                        y=[jit_rate, service_rate, cov90],
                        marker_color=["#0284c7", "#14b8a6", "#22c55e"],
                        text=[f"{jit_rate:.1f}%", f"{service_rate:.1f}%", f"{cov90:.1f}%"],
                        textposition="auto",
                    )
                ]
            )
            fig_r.update_layout(
                title="Tỷ lệ đúng hẹn",
                yaxis=dict(title="Tỷ lệ %", range=[0, 110]),
                height=225,
                margin=dict(l=12, r=10, t=38, b=18),
            )
            st.plotly_chart(fig_r, width="stretch")

        return {
            "yt": yt,
            "yp": yp,
            "abs_err": abs_err,
            "mean_idle": mean_idle,
            "mean_wait": mean_wait,
            "jit_rate": jit_rate,
            "service_rate": service_rate,
            "delta_jit": delta_jit,
            "h_sub": h_sub,
            "delta_srv": delta_srv,
        }


def _render_bottom_dispatch_table(view_df: pd.DataFrame, tech_mode: bool) -> None:
    """Hien thi bang hanh dong dieu do chi tiet toan chieu rong kem nut tai CSV."""
    if view_df.empty:
        return
    with st.container(border=True):
        st.markdown("#### 📋 Danh sách hành động điều độ chi tiết")
        view_disp = view_df.copy()
        view_disp["Vessel_Short"] = view_disp["Vessel_Hash_ID"].map(lambda x: short_vessel_id(str(x)))
        view_disp["Risk_Badge"] = view_disp["Risk_Level"].map({"XANH": "🟢 ĐÚNG", "VÀNG": "🟡 LƯU Ý", "ĐỎ": "🔴 TRỄ"})
        view_disp["Vessel_Group_Disp"] = view_disp["Vessel_Group"].map(
            lambda x: (
                clean_vessel_group(str(x), tech_mode=True)
                if tech_mode
                else ("Dầu" if "Dầu" in str(x) else ("Hàng" if "Hàng" in str(x) else str(x)))
            )
        )
        view_disp["Berth_Disp"] = view_disp["Berth_Assigned"].map(lambda x: short_berth_label(str(x)))
        show_cols = [
            "Vessel_Short",
            "Vessel_Group_Disp",
            "Berth_Disp",
            "Pred_Hours",
            "Conformal_HalfWidth_h",
            "Self_Reported_Offset_h",
            "Risk_Badge",
            "Est_Idle_Cost_USD",
            "Dispatch_Action",
        ]
        rename_map = {
            "Vessel_Short": "Mã tàu",
            "Vessel_Group_Disp": "Loại",
            "Berth_Disp": "Bến",
            "Pred_Hours": "Còn lại",
            "Conformal_HalfWidth_h": "Biên ±h",
            "Self_Reported_Offset_h": "Lệch giờ",
            "Risk_Badge": "Cảnh báo",
            "Est_Idle_Cost_USD": "Rủi ro USD",
            "Dispatch_Action": "Hành động đề xuất",
        }
        export_df = view_disp[[c for c in show_cols if c in view_disp.columns]].rename(columns=rename_map)
        max_h = max(24.0, float(export_df["Còn lại"].max()) if "Còn lại" in export_df else 168.0)
        max_cost = max(1000.0, float(export_df["Rủi ro USD"].max()) if "Rủi ro USD" in export_df else 10000.0)
        st.dataframe(
            export_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Mã tàu": st.column_config.TextColumn("Mã tàu", width=82),
                "Loại": st.column_config.TextColumn("Loại", width=62),
                "Bến": st.column_config.TextColumn("Bến", width=82),
                "Còn lại": st.column_config.ProgressColumn(
                    "Còn lại", format="%.1f h", min_value=0.0, max_value=max_h, width=72
                ),
                "Biên ±h": st.column_config.NumberColumn(
                    "Biên ±h", format="±%.1f h", width=68
                ),
                "Lệch giờ": st.column_config.NumberColumn(
                    "Lệch giờ", format="%+.1f h", width=68
                ),
                "Cảnh báo": st.column_config.TextColumn("Cảnh báo", width=72),
                "Rủi ro USD": st.column_config.ProgressColumn(
                    "Rủi ro USD", format="$%,.0f", min_value=0.0, max_value=max_cost, width=82
                ),
                "Hành động đề xuất": st.column_config.TextColumn("Hành động đề xuất", width=185),
            },
        )

        csv_bytes = export_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 Tải xuống kế hoạch điều độ cầu bến CSV",
            data=csv_bytes,
            file_name="ke_hoach_dieu_do_cau_ben.csv",
            mime="text/csv",
        )


def render_tab2_performance(
    df_pred: pd.DataFrame,
    cfg: Dict[str, Any],
    berth_profile_name: str,
    operational_mode: bool,
    tech_mode: bool = False,
) -> None:
    """Hien thi Tab 2: Giao dien song song Rui ro cau ben & Hieu qua dieu phoi + Bang hanh dong."""
    init_shared_dispatch_state(cfg)
    berth_cfg = cfg["berth_profiles"][berth_profile_name]
    turnaround_buf_h = float(cfg["business"]["berth_turnaround_buffer_hours"])

    # =========================================================================
    # TOP CONTROL STRIP: BO LOC KHUNG GIO & THAM SO CHI PHI
    # =========================================================================
    with st.container(border=True):
        c_top1, c_top2 = st.columns([1.0, 2.2], vertical_alignment="bottom")
        h_filter = c_top1.selectbox(
            "Lọc khung thời gian đến",
            options=HORIZON_FILTER_OPTIONS,
            format_func=lambda opt: format_horizon_option(opt, tech_mode=tech_mode),
            key="tab2_horizon_filter",
            on_change=sync_widget_state,
            args=("tab2_horizon_filter", "shared_horizon_filter", "tab1_horizon_filter"),
        )
        c_top2.caption(
            "💡 Lọc hàng đợi cầu bến theo khung thời gian đến. "
            "Mở thanh tham số bên dưới để điều chỉnh đơn giá lưu tàu và tổ bốc xếp."
        )

        with st.expander("⚙️ Tham số tính phí lưu tàu & bốc xếp", expanded=False):
            c_p1, c_p2, c_p3 = st.columns(3)
            demurrage_rate = float(
                c_p1.number_input(
                    "Phí lưu tàu USD/ngày",
                    min_value=5000,
                    max_value=120000,
                    step=500,
                    key="tab2_demurrage_rate",
                    on_change=sync_widget_state,
                    args=("tab2_demurrage_rate", "shared_demurrage_rate"),
                    help="Chi phí thuê hoặc lưu tàu chậm bến trung bình 15,800 - 90,500 USD/ngày",
                )
            )
            ilwu_rate = float(
                c_p2.number_input(
                    "Giá bốc xếp USD/giờ",
                    min_value=20.0,
                    max_value=150.0,
                    step=1.0,
                    key="tab2_ilwu_rate",
                    on_change=sync_widget_state,
                    args=("tab2_ilwu_rate", "shared_ilwu_rate"),
                    help="Đơn giá nhân công bốc xếp tham chiếu ILWU 56.85 USD/giờ/người",
                )
            )
            gang_size = int(
                c_p3.number_input(
                    "Số công nhân / tổ",
                    min_value=4,
                    max_value=40,
                    step=2,
                    key="tab2_gang_size",
                    on_change=sync_widget_state,
                    args=("tab2_gang_size", "shared_gang_size"),
                    help="Số công nhân trong một tổ bốc xếp cầu tàu",
                )
            )

    view_df = _assign_berths_and_conflicts(
        df_pred,
        berth_cfg=berth_cfg,
        turnaround_buf_h=turnaround_buf_h,
        horizon_filter=h_filter,
        max_vessels=12,
        selected_vessel_id=st.session_state.get("selected_vessel_id"),
    )
    hourly_rate = (demurrage_rate / 24.0) * 0.35 + ilwu_rate * gang_size
    if not view_df.empty:
        view_df = view_df.copy()
        view_df["Est_Idle_Cost_USD"] = (np.abs(view_df["Self_Reported_Offset_h"]) * hourly_rate).round(0)

    # =========================================================================
    # PARALLEL MAIN ROW: RUI RO & TRUNG BEN (TRAI) || HIEU QUA THUC TE (PHAI)
    # =========================================================================
    c_left, c_right = st.columns([1.05, 1.0], gap="medium")
    with c_left:
        _render_left_risk_panel(
            view_df=view_df,
            turnaround_buf_h=turnaround_buf_h,
            hourly_rate=hourly_rate,
        )
    with c_right:
        eval_stats = _render_right_eval_panel(df_pred=df_pred)

    # =========================================================================
    # BOTTOM FULL-WIDTH ROW: DANH SACH HANH DONG DIEU DO CHI TIET
    # =========================================================================
    _render_bottom_dispatch_table(view_df=view_df, tech_mode=tech_mode)

    if tech_mode and eval_stats is not None:
        yt = eval_stats["yt"]
        yp = eval_stats["yp"]
        abs_err = eval_stats["abs_err"]
        with st.expander("📐 Công thức quy đổi từ MAE, RMSE, R²", expanded=True):
            mae_val = float(np.mean(abs_err))
            rmse_val = float(np.sqrt(np.mean((yt - yp) ** 2)))
            ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
            r2_val = 1.0 - float(np.sum((yt - yp) ** 2)) / ss_tot if ss_tot > 1e-12 else 0.0
            st.caption(
                f"Đo trực tiếp trên tập đang nạp ({'Tác nghiệp 7 ngày' if operational_mode else 'Toàn cục'}): "
                f"**MAE = {mae_val:.2f} giờ** | **RMSE = {rmse_val:.2f} giờ** | **R² = {r2_val:.4f}**"
            )
            conv_df = pd.DataFrame(
                [
                    {
                        "Độ đo nghiệp vụ": "1. Chờ không tải - Idle_Time",
                        "Công thức": "max(0, y_i - y_hat_i)",
                        "Quy đổi xấp xỉ": f"~ 1/2 MAE = {0.5 * mae_val:.2f}h | thực đo = {eval_stats['mean_idle']:.2f}h",
                    },
                    {
                        "Độ đo nghiệp vụ": "2. Tuân thủ lịch bến - JIT_Rate",
                        "Công thức": f"mean(|y_i - y_hat_i| <= {eval_stats['delta_jit']:.0f}h) x 100%",
                        "Quy đổi xấp xỉ": f"2*Phi(dt/RMSE)-1 | thực đo = {eval_stats['jit_rate']:.1f}%",
                    },
                    {
                        "Độ đo nghiệp vụ": "3. Dịch vụ Hoa tiêu / Tàu kéo",
                        "Công thức": f"mean(|y_i - y_hat_i| <= {eval_stats['delta_srv']:.1f}h | y_i <= {eval_stats['h_sub']:.0f}h)",
                        "Quy đổi xấp xỉ": f"Tiệm cận 100% khi MAE_short <= {eval_stats['delta_srv']:.1f}h | thực đo = {eval_stats['service_rate']:.1f}%",
                    },
                    {
                        "Độ đo nghiệp vụ": "4. Neo chờ tàu biển - Wait_Time",
                        "Công thức": "max(0, y_hat_i - y_i)",
                        "Quy đổi xấp xỉ": f"MAE - Idle_Time ~ {0.5 * mae_val:.2f}h | thực đo = {eval_stats['mean_wait']:.2f}h",
                    },
                ]
            )
            st.dataframe(conv_df, width="stretch", hide_index=True)
