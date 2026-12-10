"""Tab 3: Giam sat Chat luong Du lieu & Canh bao Van hanh do truc tiep tu du lieu."""

from __future__ import annotations

from typing import Any, Dict, List

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import load_dama_tables, load_drift_table


def _compute_live_health_checks(
    df_active: pd.DataFrame,
    df_pred: pd.DataFrame,
    prep_q: pd.DataFrame,
) -> List[Dict[str, Any]]:
    """Do truc tiep cac chi so suc khoe du lieu tren tap dang nap va du lieu quy."""
    checks: List[Dict[str, Any]] = []
    n_rows = max(1, len(df_active))

    # 1. Ty le thieu du lieu thoi tiet bien (RTMA)
    if "weather_missing_flag" in df_active.columns:
        miss_w = float((pd.to_numeric(df_active["weather_missing_flag"], errors="coerce").fillna(1) > 0.5).mean() * 100.0)
    elif "rtma_WIND_knots" in df_active.columns:
        miss_w = float(df_active["rtma_WIND_knots"].isna().mean() * 100.0)
    else:
        miss_w = 100.0
    checks.append({
        "Hạng mục giám sát": "🌦️ Dữ liệu Gió & Sóng",
        "Giá trị ngắn": f"Thiếu {miss_w:.1f}%",
        "Giá trị đo thực tế": f"Thiếu {miss_w:.1f}% ({int(round(miss_w * n_rows / 100.0)):,}/{n_rows:,} dòng)",
        "Trạng thái": "Cảnh báo" if miss_w > 20.0 else "Bình thường",
        "Khuyến nghị vận hành": (
            "Thiếu gió/sóng — tự dùng giá trị dự phòng."
            if miss_w > 20.0
            else "Đủ dữ liệu thời tiết biển."
        ),
    })

    # 2. Ty le thieu toa do ben dich (berth_lon / berth_lat)
    if {"berth_lon", "berth_lat"}.issubset(df_active.columns):
        miss_b = float((df_active["berth_lon"].isna() | df_active["berth_lat"].isna()).mean() * 100.0)
    else:
        miss_b = 100.0
    checks.append({
        "Hạng mục giám sát": "📍 Tọa độ Bến đích",
        "Giá trị ngắn": f"Thiếu {miss_b:.1f}%",
        "Giá trị đo thực tế": f"Thiếu {miss_b:.1f}% bản tin",
        "Trạng thái": "Cảnh báo" if miss_b > 5.0 else "Bình thường",
        "Khuyến nghị vận hành": (
            "Cần bổ sung tọa độ bến cập đích."
            if miss_b > 5.0
            else "Đủ tọa độ bến cho toàn đội tàu."
        ),
    })

    # 3. Ty le tau hanh trinh dai / neo cho > 168h
    if "Pred_Hours" in df_pred.columns:
        gt168_pct = float((pd.to_numeric(df_pred["Pred_Hours"], errors="coerce") > 168.0).mean() * 100.0)
        checks.append({
            "Hạng mục giám sát": "⏳ Tàu chờ > 7 ngày",
            "Giá trị ngắn": f"{gt168_pct:.1f}%",
            "Giá trị đo thực tế": f"{gt168_pct:.1f}% lưu lượng đang dự báo",
            "Trạng thái": "Lưu ý" if gt168_pct > 25.0 else "Bình thường",
            "Khuyến nghị vận hành": (
                "Tàu chờ dài ngày nhiều — nên lọc <= 7 ngày."
                if gt168_pct > 25.0
                else "Tỷ lệ tàu chờ ở mức ổn định."
            ),
        })

    # 4. Kiem tra vi pham van toc vat ly & trung lap ban tin
    sog_arr = pd.to_numeric(df_active.get("sog", pd.Series(dtype=float)), errors="coerce")
    bad_sog_pct = float(((sog_arr < 1.0) | (sog_arr > 40.0)).mean() * 100.0) if not sog_arr.empty else 0.0
    dup_cnt = int(df_active.duplicated(subset=["Vessel_Hash_ID", "base_date_time"]).sum()) if "base_date_time" in df_active.columns else 0
    checks.append({
        "Hạng mục giám sát": "📡 Tốc độ & Trùng lặp",
        "Giá trị ngắn": f"Lỗi {bad_sog_pct:.1f}% | Trùng {dup_cnt}",
        "Giá trị đo thực tế": f"Lỗi vận tốc: {bad_sog_pct:.2f}% | Trùng lặp: {dup_cnt} dòng",
        "Trạng thái": "Cảnh báo" if (bad_sog_pct > 1.0 or dup_cnt > 0) else "Bình thường",
        "Khuyến nghị vận hành": (
            "Có tín hiệu nhiễu tốc độ hoặc trùng giờ."
            if (bad_sog_pct > 1.0 or dup_cnt > 0)
            else "100% tín hiệu đạt chuẩn."
        ),
    })

    # 5. Giam sat suy giam do chinh xac theo Quy tu so lieu thuc te
    if not prep_q.empty and "accuracy_kinematic_pct" in prep_q.columns:
        low_q = prep_q[prep_q["accuracy_kinematic_pct"] < 85.0]
        if not low_q.empty:
            q_list = ", ".join(f"{r['scope']} ({r['accuracy_kinematic_pct']:.1f}%)" for _, r in low_q.iterrows())
            checks.append({
                "Hạng mục giám sát": "🌊 Ổn định theo mùa",
                "Giá trị ngắn": f"{len(low_q)} quý < 85%",
                "Giá trị đo thực tế": f"Các quý dưới ngưỡng 85%: {q_list}",
                "Trạng thái": "Lưu ý",
                "Khuyến nghị vận hành": "Mùa thời tiết xấu — ưu tiên khung an toàn 90%.",
            })
        else:
            checks.append({
                "Hạng mục giám sát": "🌊 Ổn định theo mùa",
                "Giá trị ngắn": "Đạt >= 85%",
                "Giá trị đo thực tế": "Tất cả các quý >= 85%",
                "Trạng thái": "Bình thường",
                "Khuyến nghị vận hành": "Độ ổn định qua các quý đạt chuẩn.",
            })

    return checks


def render_tab3_monitoring(
    df_active: pd.DataFrame,
    df_pred: pd.DataFrame,
    tech_mode: bool = False,
) -> None:
    """Hien thi canh bao suc khoe du lieu thuc te, the trang thai, bieu do Radar va xu huong theo quy."""
    st.subheader("🚦 Giám sát Chất lượng Dữ liệu & Cảnh báo")

    tables = load_dama_tables()
    comp = tables.get("dama_comp", pd.DataFrame())
    prep_q = tables.get("dama_prep_q", pd.DataFrame())
    raw_q = tables.get("dama_raw_q", pd.DataFrame())

    checks = _compute_live_health_checks(df_active, df_pred, prep_q)
    n_total = max(1, len(checks))
    n_ok = sum(1 for c in checks if c["Trạng thái"] == "Bình thường")
    ready_pct = round(100.0 * n_ok / n_total, 0)

    # BUOC 1: TINH TRANG SUC KHOE DU LIEU HIEN TAI
    with st.container(border=True):
        st.markdown("#### 🩺 Bước 1: Kiểm tra nhanh sức khỏe dữ liệu ca trực")
        g_col, msg_col = st.columns([1.0, 2.2], vertical_alignment="center")
        with g_col:
            st.markdown("**Độ sẵn sàng dữ liệu**")
            fig_gauge = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=ready_pct,
                    number={"suffix": "%", "font": {"size": 30, "color": "#0f172a"}},
                    domain={"x": [0.04, 0.96], "y": [0.05, 0.92]},
                    gauge={
                        "axis": {"range": [0, 100], "tickwidth": 1},
                        "bar": {"color": "#22c55e" if ready_pct >= 80 else "#f59e0b"},
                        "steps": [
                            {"range": [0, 60], "color": "#fee2e2"},
                            {"range": [60, 80], "color": "#fef3c7"},
                            {"range": [80, 100], "color": "#dcfce7"},
                        ],
                    },
                )
            )
            fig_gauge.update_layout(height=210, margin=dict(l=20, r=20, t=15, b=15))
            st.plotly_chart(fig_gauge, width="stretch")

        with msg_col:
            if n_ok == len(checks):
                st.success(f"🟢 **Ổn định ({n_ok}/{len(checks)} hạng mục đạt chuẩn)** — Sẵn sàng lập lịch cầu bến.")
            else:
                st.warning(f"🟡 **Cần lưu ý ({n_ok}/{len(checks)} hạng mục đạt chuẩn)** — Kiểm tra các thẻ màu vàng/đỏ bên dưới.")

            cards = st.columns(len(checks))
            for idx, chk in enumerate(checks):
                icon = "🟢" if chk["Trạng thái"] == "Bình thường" else ("🔴" if chk["Trạng thái"] == "Cảnh báo" else "🟡")
                with cards[idx]:
                    with st.container(border=True):
                        st.markdown(f"**{icon} {chk['Hạng mục giám sát']}**")
                        st.markdown(f"### {chk['Giá trị ngắn']}")
                        st.caption(chk["Khuyến nghị vận hành"])

    if comp.empty:
        return

    # BUOC 2: HIEU QUA LOC NHIEU & XU HUONG THEO QUY
    with st.container(border=True):
        st.markdown("#### 📈 Bước 2: Hiệu quả lọc nhiễu & Xu hướng 4 Quý")
        core_map = {
            "Độ đầy đủ": "1a. Completeness (Record All)",
            "Tính nhất quán": "2a. Consistency (Kinematic)",
            "Độ chính xác": "3. Accuracy (Implied Spd >=1.62kn)",
            "Tính kịp thời": "4b. Timeliness (168h Window)",
            "Tính hợp lệ": "5. Validity (Physical Rules)",
            "Tính duy nhất": "6. Uniqueness (MMSI+Timestamp)",
        }

        labels, raw_vals, prep_vals = [], [], []
        for short_lbl, dim_key in core_map.items():
            row = comp[comp["dimension"] == dim_key]
            if row.empty:
                continue
            labels.append(short_lbl)
            raw_vals.append(float(row["raw18_pct"].iloc[0]))
            prep_vals.append(float(row["prep27_pct"].iloc[0]))

        c_l, c_m, c_r = st.columns([1.0, 1.0, 1.1])
        with c_l:
            st.markdown("**Radar chất lượng 6 chiều**")
            fig_r = go.Figure()
            fig_r.add_trace(
                go.Scatterpolar(
                    r=raw_vals + [raw_vals[0]],
                    theta=labels + [labels[0]],
                    fill="toself",
                    name="Dữ liệu gốc vệ tinh",
                    line_color="#ef4444",
                    opacity=0.55,
                )
            )
            fig_r.add_trace(
                go.Scatterpolar(
                    r=prep_vals + [prep_vals[0]],
                    theta=labels + [labels[0]],
                    fill="toself",
                    name="Dữ liệu đã lọc nhiễu",
                    line_color="#0284c7",
                    opacity=0.75,
                )
            )
            fig_r.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 105])),
                height=340,
                margin=dict(l=30, r=30, t=25, b=25),
                legend=dict(orientation="h", yanchor="bottom", y=-0.2, x=0.05),
            )
            st.plotly_chart(fig_r, width="stretch")

        with c_m:
            st.markdown("**So sánh Trước vs Sau lọc nhiễu (%)**")
            bar_df = pd.DataFrame({
                "Tiêu chí": labels * 2,
                "Điểm (%)": raw_vals + prep_vals,
                "Phiên bản": ["Trước lọc nhiễu"] * len(labels) + ["Sau lọc nhiễu"] * len(labels),
            })
            fig_b = px.bar(
                bar_df,
                x="Điểm (%)",
                y="Tiêu chí",
                color="Phiên bản",
                barmode="group",
                orientation="h",
                text_auto=".1f",
                color_discrete_map={"Trước lọc nhiễu": "#ef4444", "Sau lọc nhiễu": "#0284c7"},
            )
            fig_b.update_layout(
                xaxis=dict(range=[0, 112]),
                yaxis_title="",
                height=340,
                margin=dict(l=10, r=10, t=25, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=-0.2, x=0.05),
            )
            st.plotly_chart(fig_b, width="stretch")

        with c_r:
            st.markdown("**Xu hướng ổn định qua 4 Quý**")
            if not prep_q.empty:
                m_col = st.selectbox(
                    "Chọn chỉ số theo dõi",
                    options=[
                        "accuracy_kinematic_pct",
                        "pearson_dist_target_r",
                        "consistency_operational_pct",
                        "completeness_rec_all_pct",
                    ],
                    format_func=lambda k: {
                        "accuracy_kinematic_pct": "Tỷ lệ tàu đang di chuyển ổn định (%)",
                        "pearson_dist_target_r": "Độ tin cậy dự báo theo cự ly",
                        "consistency_operational_pct": "Tỷ lệ tàu cập bến trong 7 ngày (%)",
                        "completeness_rec_all_pct": "Độ đầy đủ tín hiệu (%)",
                    }[k],
                )
                frames = [prep_q.assign(Version="Đã lọc nhiễu")]
                if not raw_q.empty and m_col in raw_q.columns:
                    frames.append(raw_q.assign(Version="Dữ liệu gốc"))
                fig_d = px.line(
                    pd.concat(frames, ignore_index=True),
                    x="scope",
                    y=m_col,
                    color="Version",
                    markers=True,
                    color_discrete_map={"Đã lọc nhiễu": "#0284c7", "Dữ liệu gốc": "#ef4444"},
                    labels={"scope": "Quý 2025", m_col: "Giá trị"},
                )
                fig_d.update_layout(
                    height=265,
                    margin=dict(l=15, r=15, t=15, b=20),
                    legend=dict(orientation="h", yanchor="bottom", y=-0.28, x=0.05),
                )
                st.plotly_chart(fig_d, width="stretch")

    if tech_mode:
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Bảng đối soát chi tiết 6 chiều DAMA-DMBOK**")
        st.dataframe(comp, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("**Giám sát Trôi phân phối Dữ liệu (PSI & JSD), 4 Chế độ Lỗi & Chiến lược Tái huấn luyện**")
    drift_df = load_drift_table()
    if not drift_df.empty:
        cmp_q14 = drift_df[drift_df["Comparison"] == "Q1_Full_vs_Q4_Full"].copy()
        cmp_tr_te = drift_df[drift_df["Comparison"] == "Q1_Q3_TrainFull_vs_Q4_TestFull"].copy()
        if cmp_q14.empty:
            cmp_q14 = drift_df.copy()
        if cmp_tr_te.empty:
            cmp_tr_te = cmp_q14
        n_trig = int((cmp_tr_te["PSI"] > 0.25).sum())
        psi_sog = float(cmp_tr_te.loc[cmp_tr_te["Feature"] == "sog", "PSI"].iloc[0])
        psi_eta_q14 = float(cmp_q14.loc[cmp_q14["Feature"] == "Target_Hours", "PSI"].iloc[0])
        eta_status = "Ổn định (< 0.1)" if psi_eta_q14 < 0.10 else ("Theo dõi (0.10-0.25)" if psi_eta_q14 <= 0.25 else "Trôi phân phối (> 0.25)")
        c_m1, c_m2, c_m3 = st.columns(3)
        c_m1.metric("Ngưỡng cảnh báo PSI (Q1-Q3 vs Q4 24.2M)", "> 0.25", f"{n_trig} đặc trưng vượt ngưỡng")
        c_m2.metric("PSI Vận tốc sog (TrainFull vs Q4)", f"{psi_sog:.4f}", "Ổn định (< 0.1)" if psi_sog < 0.10 else "Theo dõi")
        c_m3.metric("PSI Target_Hours (Q1 Full vs Q4 Full)", f"{psi_eta_q14:.4f}", eta_status)
        st.dataframe(
            drift_df[["Comparison", "Feature", "N_Ref", "N_Cur", "Ref_Mean", "Cur_Mean", "PSI", "JSD", "S_Drift_Score", "Status"]],
            width="stretch",
            hide_index=True,
        )

    failure_modes = pd.DataFrame([
        {"Mã lỗi": "F1 - Rò rỉ thời gian (Leakage)", "Dấu hiệu nhận diện": "Cột as-of/ata bị lẫn tương lai hoặc ffill xuyên ranh giới chuyến", "Hành động khắc phục": "Kích hoạt Zero-Leakage 80/10/10 theo trip_id & RECOVER_Q1_RAW_NANS"},
        {"Mã lỗi": "F2 - Thiếu / Bất nhất nguồn", "Dấu hiệu nhận diện": "weather_missing_flag > 20% hoặc lệch tọa độ bến đích", "Hành động khắc phục": "Tự động bù Median Fit + cascade_3level (MAE chiều dài 7.40m)"},
        {"Mã lỗi": "F3 - Trôi phân phối (Drift)", "Dấu hiệu nhận diện": "PSI > 0.25 trên Dist_To_Berth_NM hoặc Target_Hours theo quý", "Hành động khắc phục": "Kích hoạt retraining cửa sổ trượt (Expanding Window) & đối sánh Champion-Challenger"},
        {"Mã lỗi": "F4 - Đuôi dài > 168h & Lệch nhãn", "Dấu hiệu nhận diện": "Tàu neo chờ lâu (>7 ngày) làm tăng sai số toàn cục All", "Hành động khắc phục": "Tách nhánh tác nghiệp LE_168h (C3_Full_Log1p) vs toàn cục (C2_Plus_M4_M8) + M6 AsymLoss"},
    ])
    st.dataframe(failure_modes, width="stretch", hide_index=True)
    st.caption("Cơ chế tái huấn luyện: Định kỳ theo quý (Expanding Fold) | Kích hoạt khi PSI > 0.25 hoặc LE_168h MAE > 25h | Kiểm định Champion-Challenger (Wilcoxon Holm p < 0.05).")
