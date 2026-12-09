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
        "Hạng mục giám sát": "Độ phủ dữ liệu thời tiết biển (RTMA)",
        "Giá trị đo thực tế": f"Thiếu {miss_w:.1f}% ({int(round(miss_w * n_rows / 100.0)):,}/{n_rows:,} dòng)",
        "Trạng thái": "Cảnh báo" if miss_w > 20.0 else "Bình thường",
        "Khuyến nghị vận hành": (
            "Đang thiếu dữ liệu gió/sóng khu vực - hệ thống tự dùng giá trị thay thế an toàn."
            if miss_w > 20.0
            else "Đầy đủ biến gió cản & sóng biển để dự báo ETA."
        ),
    })

    # 2. Ty le thieu toa do ben dich (berth_lon / berth_lat)
    if {"berth_lon", "berth_lat"}.issubset(df_active.columns):
        miss_b = float((df_active["berth_lon"].isna() | df_active["berth_lat"].isna()).mean() * 100.0)
    else:
        miss_b = 100.0
    checks.append({
        "Hạng mục giám sát": "Tọa độ bến cập đích (berth_lon/lat)",
        "Giá trị đo thực tế": f"Thiếu {miss_b:.1f}% bản tin",
        "Trạng thái": "Cảnh báo" if miss_b > 5.0 else "Bình thường",
        "Khuyến nghị vận hành": (
            "Cần đồng bộ tọa độ bến cập đích để kích hoạt đầy đủ các biến hướng tâm bến."
            if miss_b > 5.0
            else "Đã có đủ tọa độ bến đích cho toàn bộ đội tàu."
        ),
    })

    # 3. Ty le tau hanh trinh dai / neo cho > 168h
    if "Pred_Hours" in df_pred.columns:
        gt168_pct = float((pd.to_numeric(df_pred["Pred_Hours"], errors="coerce") > 168.0).mean() * 100.0)
        checks.append({
            "Hạng mục giám sát": "Tỷ trọng tàu viễn dương / neo chờ > 168h",
            "Giá trị đo thực tế": f"{gt168_pct:.1f}% lưu lượng đang dự báo",
            "Trạng thái": "Lưu ý" if gt168_pct > 25.0 else "Bình thường",
            "Khuyến nghị vận hành": (
                "Nhóm tàu chờ dài ngày chiếm tỷ trọng cao - nên lọc nhóm <= 168h khi xếp cầu bến."
                if gt168_pct > 25.0
                else "Tỷ trọng tàu neo chờ nằm trong ngưỡng vận hành ổn định."
            ),
        })

    # 4. Kiem tra vi pham van toc vat ly & trung lap ban tin
    sog_arr = pd.to_numeric(df_active.get("sog", pd.Series(dtype=float)), errors="coerce")
    bad_sog_pct = float(((sog_arr < 1.0) | (sog_arr > 40.0)).mean() * 100.0) if not sog_arr.empty else 0.0
    dup_cnt = int(df_active.duplicated(subset=["Vessel_Hash_ID", "base_date_time"]).sum()) if "base_date_time" in df_active.columns else 0
    checks.append({
        "Hạng mục giám sát": "Tính hợp lệ động học & Trùng lặp AIS",
        "Giá trị đo thực tế": f"Lỗi vận tốc: {bad_sog_pct:.2f}% | Trùng lặp: {dup_cnt} dòng",
        "Trạng thái": "Cảnh báo" if (bad_sog_pct > 1.0 or dup_cnt > 0) else "Bình thường",
        "Khuyến nghị vận hành": (
            "Phát hiện bản tin nhiễu tốc độ hoặc trùng mốc thời gian, cần lọc sạch trước khi lập lịch."
            if (bad_sog_pct > 1.0 or dup_cnt > 0)
            else "100% bản tin đạt chuẩn động học hành hải và duy nhất."
        ),
    })

    # 5. Giam sat suy giam do chinh xac theo Quy tu so lieu thuc te
    if not prep_q.empty and "accuracy_kinematic_pct" in prep_q.columns:
        low_q = prep_q[prep_q["accuracy_kinematic_pct"] < 85.0]
        if not low_q.empty:
            q_list = ", ".join(f"{r['scope']} ({r['accuracy_kinematic_pct']:.1f}%)" for _, r in low_q.iterrows())
            checks.append({
                "Hạng mục giám sát": "Tỷ lệ tàu di chuyển thực theo mùa vụ",
                "Giá trị đo thực tế": f"Các quý dưới ngưỡng 85%: {q_list}",
                "Trạng thái": "Lưu ý",
                "Khuyến nghị vận hành": "Giai đoạn thời tiết xấu có nhiều tàu chạy chậm/neo chờ - nên ưu tiên khung giờ an toàn 90%.",
            })
        else:
            checks.append({
                "Hạng mục giám sát": "Tỷ lệ tàu di chuyển thực theo mùa vụ",
                "Giá trị đo thực tế": "Tất cả các quý >= 85%",
                "Trạng thái": "Bình thường",
                "Khuyến nghị vận hành": "Độ ổn định dữ liệu qua các quý đạt yêu cầu.",
            })

    return checks


def render_tab3_monitoring(
    df_active: pd.DataFrame,
    df_pred: pd.DataFrame,
    tech_mode: bool = False,
) -> None:
    """Hien thi canh bao suc khoe du lieu thuc te, 6 chi so chat luong va xu huong theo quy."""
    st.subheader("Giám sát Chất lượng Dữ liệu & Cảnh báo Vận hành")

    tables = load_dama_tables()
    comp = tables.get("dama_comp", pd.DataFrame())
    prep_q = tables.get("dama_prep_q", pd.DataFrame())
    raw_q = tables.get("dama_raw_q", pd.DataFrame())

    # 1. Canh bao thuc te tinh truc tiep tu du lieu dang nap
    checks = _compute_live_health_checks(df_active, df_pred, prep_q)
    checks_df = pd.DataFrame(checks)
    n_warn = int((checks_df["Trạng thái"] != "Bình thường").sum())

    if n_warn == 0:
        st.success("Tình trạng dữ liệu đầu vào: **Ổn định (0 cảnh báo)** - sẵn sàng cho điều độ cầu bến.")
    else:
        st.warning(f"Phát hiện **{n_warn}/{len(checks_df)}** điểm cần lưu ý trên luồng dữ liệu đang nạp:")
    st.dataframe(checks_df, width="stretch", hide_index=True)

    if comp.empty:
        return

    st.markdown("---")
    st.markdown("**Chỉ số Chất lượng Dữ liệu Đầu vào (Trước vs Sau làm sạch)**")
    core_map = {
        "Độ đầy đủ": "1a. Completeness (Record All)",
        "Tính nhất quán": "2a. Consistency (Kinematic)",
        "Độ chính xác": "3. Accuracy (Implied Spd >=1.62kn)",
        "Tính kịp thời": "4b. Timeliness (168h Window)",
        "Tính hợp lệ": "5. Validity (Physical Rules)",
        "Tính duy nhất": "6. Uniqueness (MMSI+Timestamp)",
    }

    cols = st.columns(6)
    labels, raw_vals, prep_vals = [], [], []
    for idx, (short_lbl, dim_key) in enumerate(core_map.items()):
        row = comp[comp["dimension"] == dim_key]
        if row.empty:
            continue
        r_v = float(row["raw18_pct"].iloc[0])
        p_v = float(row["prep27_pct"].iloc[0])
        d_v = float(row["delta_pct"].iloc[0])
        cols[idx].metric(short_lbl, f"{p_v:.2f}%", f"+{d_v:.2f}% (Thô: {r_v:.2f}%)")
        labels.append(short_lbl)
        raw_vals.append(r_v)
        prep_vals.append(p_v)

    c_l, c_r = st.columns([1.0, 1.15])
    with c_l:
        st.markdown("**Biểu đồ Radar Chất lượng Dữ liệu**")
        fig_r = go.Figure()
        fig_r.add_trace(
            go.Scatterpolar(
                r=raw_vals + [raw_vals[0]],
                theta=labels + [labels[0]],
                fill="toself",
                name="AIS Thô (RAW18)",
                line_color="#ef4444",
                opacity=0.6,
            )
        )
        fig_r.add_trace(
            go.Scatterpolar(
                r=prep_vals + [prep_vals[0]],
                theta=labels + [labels[0]],
                fill="toself",
                name="AIS Đã làm sạch (PREP27)",
                line_color="#0284c7",
                opacity=0.75,
            )
        )
        fig_r.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 105])),
            height=370,
            margin=dict(l=35, r=35, t=25, b=25),
            legend=dict(orientation="h", yanchor="bottom", y=-0.18, x=0.1),
        )
        st.plotly_chart(fig_r, width="stretch")

    with c_r:
        st.markdown("**Xu hướng Chất lượng & Độ ổn định qua 4 Quý**")
        if not prep_q.empty:
            m_col = st.selectbox(
                "Chỉ số theo dõi theo quý",
                options=[
                    "accuracy_kinematic_pct",
                    "pearson_dist_target_r",
                    "consistency_operational_pct",
                    "completeness_rec_all_pct",
                ],
                format_func=lambda k: {
                    "accuracy_kinematic_pct": "Tỷ lệ bản tin tàu di chuyển thực (>= 1.62 hải lý/giờ) (%)",
                    "pearson_dist_target_r": "Mức liên kết giữa Cự ly & Giờ đến bến (r)",
                    "consistency_operational_pct": "Tỷ lệ tàu dự kiến cập bến trong 7 ngày (%)",
                    "completeness_rec_all_pct": "Độ đầy đủ bản tin (%)",
                }[k],
            )
            frames = [prep_q.assign(Version="Đã làm sạch")]
            if not raw_q.empty and m_col in raw_q.columns:
                frames.append(raw_q.assign(Version="Dữ liệu thô"))
            fig_d = px.line(
                pd.concat(frames, ignore_index=True),
                x="scope",
                y=m_col,
                color="Version",
                markers=True,
                color_discrete_map={"Đã làm sạch": "#0284c7", "Dữ liệu thô": "#ef4444"},
                labels={"scope": "Quý 2025", m_col: "Giá trị"},
            )
            fig_d.update_layout(height=305, margin=dict(l=15, r=15, t=15, b=20))
            st.plotly_chart(fig_d, width="stretch")

    if tech_mode:
        st.markdown("---")
        st.markdown("**[Chế độ Kỹ thuật] Bảng đối soát chi tiết 6 chiều DAMA-DMBOK**")
        st.dataframe(comp, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("**Giám sát Trôi phân phối Dữ liệu (PSI & JSD), 4 Chế độ Lỗi & Chiến lược Tái huấn luyện**")
    drift_df = load_drift_table()
    if not drift_df.empty:
        demo_drift = drift_df[drift_df["Comparison"] == "Q1_Demo3000_vs_Q4_Demo3000"].copy()
        full_drift = drift_df[drift_df["Comparison"] == "Q1_Demo3000_vs_Q4_EvalFull_3.48M"].copy()
        n_trig = int((demo_drift["PSI"] > 0.25).sum())
        c_m1, c_m2, c_m3 = st.columns(3)
        c_m1.metric("Ngưỡng cảnh báo PSI", "> 0.25", f"{n_trig} đặc trưng vượt ngưỡng (Q1 -> Q4)")
        c_m2.metric("PSI Vận tốc (sog vs 3.48M Eval)", f"{float(full_drift.loc[full_drift['Feature']=='sog', 'PSI'].iloc[0]):.4f}", "Ổn định (< 0.1)")
        c_m3.metric("PSI Mục tiêu ETA (vs 3.48M Eval)", f"{float(full_drift.loc[full_drift['Feature']=='Target_Hours', 'PSI'].iloc[0]):.4f}", "Trôi phân phối (> 0.25)")
        st.dataframe(
            drift_df[["Comparison", "Feature", "Ref_Mean", "Cur_Mean", "PSI", "JSD", "S_Drift_Score", "Status"]],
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
