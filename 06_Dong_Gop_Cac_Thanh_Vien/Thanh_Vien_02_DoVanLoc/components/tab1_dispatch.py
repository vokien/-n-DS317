"""Tab 1: Man hinh tac nghiep chinh cho Dieu do vien Cau ben (Khong lan phan gia lap)."""

from __future__ import annotations

from typing import Any, Dict, List

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.data_loader import HORIZON_LABELS, safe_col_scalar
from components.model_inference import predict_eta_hours


@st.cache_data(show_spinner=False)
def _cached_fleet_predict(
    df_active: pd.DataFrame,
    model_key: str,
    mode: str,
    operational_mode: bool,
    interval_method: str = "e0",
) -> pd.DataFrame:
    """Cache ket qua suy luan toan doi tau de thao tac dieu do muot duoi 2.0s."""
    from components.model_inference import load_model_bundle

    bundle = load_model_bundle(model_key)
    return predict_eta_hours(
        df_active, bundle, operational_mode=operational_mode,
        interval_method=interval_method,
    )


def _risk_level(delay_h: float, warn_h: float, crit_h: float) -> str:
    """Phan cap muc canh bao lech lich cap ben."""
    if delay_h > crit_h:
        return "ĐỎ"
    if abs(delay_h) > warn_h:
        return "VÀNG"
    return "XANH"


def _assign_berths_and_conflicts(
    df_pred: pd.DataFrame,
    berth_cfg: Dict[str, List[str]],
    turnaround_buf_h: float,
    horizon_filter: str = "Tất cả (trong 7 ngày)",
    max_vessels: int = 12,
) -> pd.DataFrame:
    """Lap hang doi cap ben JIT theo 4 khung thoi gian trong 7 ngay va phat hien trung lich tren cung ben."""
    if "base_date_time" in df_pred.columns:
        latest = (
            df_pred.sort_values(["Vessel_Hash_ID", "base_date_time"])
            .groupby("Vessel_Hash_ID", as_index=False)
            .last()
        )
    else:
        latest = df_pred.drop_duplicates(subset=["Vessel_Hash_ID"]).copy()

    if horizon_filter == "Tất cả (trong 7 ngày)":
        within_7d_groups = HORIZON_LABELS[:4]
        per_group = max(2, max_vessels // len(within_7d_groups))
        buckets: List[pd.DataFrame] = []
        chosen_ids: set[str] = set()
        for h_grp in within_7d_groups:
            sub_g = latest[latest["Pred_Horizon_Group"] == h_grp].sort_values("Pred_Hours").head(per_group)
            if not sub_g.empty:
                buckets.append(sub_g)
                chosen_ids.update(sub_g["Vessel_Hash_ID"].astype(str).tolist())
        work = pd.concat(buckets, ignore_index=True) if buckets else pd.DataFrame()
        if len(work) < max_vessels:
            rem_7d = latest[
                latest["Pred_Horizon_Group"].isin(within_7d_groups)
                & (~latest["Vessel_Hash_ID"].astype(str).isin(chosen_ids))
            ].sort_values("Pred_Hours")
            if not rem_7d.empty:
                work = pd.concat([work, rem_7d.head(max_vessels - len(work))], ignore_index=True)
        if work.empty:
            work = latest.sort_values("Pred_Hours").head(max_vessels).copy()
        else:
            work = work.sort_values("Pred_Hours").head(max_vessels).copy()
    else:
        work = latest[latest["Pred_Horizon_Group"] == horizon_filter].sort_values("Pred_Hours").head(max_vessels).copy()

    if work.empty:
        return work

    rng = np.random.default_rng(42)
    work["Self_Reported_Offset_h"] = rng.choice([-1.5, 0.5, 1.8, 3.5, 7.2, -3.0, 8.5], size=len(work))

    cargo_b = berth_cfg["cargo_berths"]
    tanker_b = berth_cfg["tanker_berths"]
    berths: List[str] = []
    c_idx, t_idx = 0, 0
    for _, r in work.iterrows():
        is_t = int(pd.to_numeric(r.get("Is_Tanker", 0), errors="coerce") or 0) > 0
        if is_t:
            berths.append(tanker_b[t_idx % len(tanker_b)])
            t_idx += 1
        else:
            berths.append(cargo_b[c_idx % len(cargo_b)])
            c_idx += 1
    work["Berth_Assigned"] = berths

    if "Pred_ATA" in work.columns:
        work["Scheduled_ATA"] = pd.to_datetime(work["Pred_ATA"]) - pd.to_timedelta(
            work["Self_Reported_Offset_h"], unit="h"
        )
    else:
        work["Scheduled_ATA"] = pd.NaT

    work["Risk_Level"] = np.select(
        [work["Self_Reported_Offset_h"] > 6.0, work["Self_Reported_Offset_h"].abs() > 2.0],
        ["ĐỎ", "VÀNG"],
        default="XANH",
    )

    conflicts = np.zeros(len(work), dtype=bool)
    work = work.reset_index(drop=True)
    for _, grp in work.groupby("Berth_Assigned"):
        idxs = grp.index.tolist()
        for i in range(len(idxs) - 1):
            a_i, b_i = idxs[i], idxs[i + 1]
            if abs(float(work.loc[b_i, "Pred_Hours"]) - float(work.loc[a_i, "Pred_Hours"])) < turnaround_buf_h:
                conflicts[a_i] = True
                conflicts[b_i] = True
    work["Berth_Conflict"] = conflicts

    work["Dispatch_Action"] = np.select(
        [
            work["Berth_Conflict"],
            work["Risk_Level"] == "ĐỎ",
            (work["Risk_Level"] == "VÀNG") & (work["Self_Reported_Offset_h"] > 0),
            (work["Risk_Level"] == "VÀNG") & (work["Self_Reported_Offset_h"] < 0),
        ],
        [
            "⚠️ Trùng bến: Chuyển bến / Giảm tốc",
            "🔴 Dời khung bến & lùi ca bốc xếp",
            "🟡 Lùi giờ đón hoa tiêu & lai dắt",
            "🟡 Đến sớm: Giảm tốc tiết kiệm dầu",
        ],
        default="✅ Giữ nguyên lịch cập bến",
    )
    return work


def render_tab1_dispatch(
    df_active: pd.DataFrame,
    selected_idx: int,
    bundle: Dict[str, Any],
    cfg: Dict[str, Any],
    berth_profile_name: str,
    operational_mode: bool,
    tech_mode: bool = False,
    interval_method: str = "e0",
) -> pd.DataFrame:
    """Hien thi thong tin cap ben that cua tau dang chon, bieu do Gantt va bang dieu do JIT."""
    st.subheader("Điều độ Cầu Bến & Dự báo Giờ Cập Bến")

    if tech_mode:
        if bundle["mode"] == "real_weights":
            st.success(f"[Chế độ Kỹ thuật] Đang suy luận bằng trọng số thật: `{bundle['weight_path']}`")
        else:
            st.info(f"[Chế độ Kỹ thuật] Đang dùng dự phòng động học + `conformal_q90` cho `{bundle['key']}`.")
    elif bundle["mode"] != "real_weights":
        st.info("ℹ️ Đang dùng chế độ ước lượng hành trình tiêu chuẩn cho tàu này.")

    st.info(
        "ℹ️ **Minh bạch nguồn số liệu:** Giờ dự kiến cập bến (`Pred_Hours`) và khung an toàn 90% được tính từ **mô hình AI thật** trên dữ liệu AIS; "
        "riêng *Lịch tàu đã đăng ký* và độ lệch giờ tự khai báo (`Self_Reported_Offset_h`, `rng(42)`) là **tham số mô phỏng minh họa** "
        "(do dữ liệu AIS công khai không kèm cột ETA tự khai báo thô)."
    )

    # Chay suy luan tren du lieu that (khong lan simulation o Tab 1)
    fleet_df = _cached_fleet_predict(
        df_active, str(bundle["key"]), str(bundle["mode"]),
        operational_mode, interval_method,
    )
    pred_one = fleet_df.iloc[selected_idx]

    v_id = str(pred_one["Vessel_Hash_ID"])
    v_grp = str(pred_one["Vessel_Group"])
    dist_val = safe_col_scalar(fleet_df.iloc[[selected_idx]], "Dist_To_Berth_NM", 0.0)
    sog_val = safe_col_scalar(fleet_df.iloc[[selected_idx]], "sog", 0.0)
    pred_h = float(pred_one["Pred_Hours"])
    conf_mode = str(pred_one["Conformal_Mode"])
    interval_label = (
        "Biên tác nghiệp" if conf_mode == "operational_heuristic"
        else "Khoảng dự báo"
    )
    low_h = float(pred_one["Conformal_Lower_h"])
    high_h = float(pred_one["Conformal_Upper_h"])

    # Do lech gia dinh de minh hoa so sanh voi gio tau tu khai bao (co the thu thay doi ben Tab Mo phong)
    rng_v = np.random.default_rng(abs(hash(v_id)) % (2**31))
    sched_offset = float(rng_v.choice([0.8, 1.5, 3.8, 7.2, -2.5]))

    bdt_str = "-"
    ata_str = f"+{pred_h:.1f} giờ"
    conf_range_str = f"[{low_h:.1f}h - {high_h:.1f}h]"
    sched_str = "Lịch đăng ký"
    shift_str = ""

    if "base_date_time" in pred_one.index and pd.notna(pred_one["base_date_time"]):
        bdt = pd.to_datetime(pred_one["base_date_time"])
        bdt_str = bdt.strftime("%d/%m/%Y %H:%M")
        ata_dt = pd.to_datetime(pred_one["Pred_ATA"])
        ata_str = ata_dt.strftime("%d/%m %H:%M")
        c_start = pd.to_datetime(pred_one["Conformal_Start"]).strftime("%d/%m %H:%M")
        c_end = pd.to_datetime(pred_one["Conformal_End"]).strftime("%d/%m %H:%M")
        conf_range_str = f"{c_start} - {c_end}"
        sched_dt = ata_dt - pd.to_timedelta(sched_offset, unit="h")
        sched_str = sched_dt.strftime("%d/%m %H:%M")
        rec_dt = (ata_dt + pd.to_timedelta(1.5, unit="h")).strftime("%d/%m %H:%M")
        shift_str = f" sang `{rec_dt}`"

    risk = _risk_level(
        sched_offset,
        warn_h=float(cfg["business"]["delay_warn_hours"]),
        crit_h=float(cfg["business"]["delay_critical_hours"]),
    )
    risk_badge = {"ĐỎ": "🔴 TRỄ NHIỀU", "VÀNG": "🟡 LƯU Ý", "XANH": "🟢 ĐÚNG LỊCH"}.get(risk, risk)
    berth_cfg = cfg["berth_profiles"][berth_profile_name]
    is_t = int(pd.to_numeric(pred_one.get("Is_Tanker", 0), errors="coerce") or 0) > 0
    berth_name = berth_cfg["tanker_berths"][0] if is_t else berth_cfg["cargo_berths"][0]

    # BUOC 1: TINH TRANG TAU DANG THEO DOI
    with st.container(border=True):
        st.markdown("#### 📌 Bước 1: Kiểm tra tàu đang chọn")
        st.caption(
            f"🚢 **{v_id}** ({v_grp})  |  ⏱️ Vận tốc: **{sog_val:.1f} hải lý/giờ**  |  "
            f"📍 Cách bến: **{dist_val:,.0f} hải lý**  |  🕒 Cập nhật: `{bdt_str}`"
        )

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("🕒 Dự kiến cập bến", ata_str, f"còn {pred_h:.1f} giờ")
        k2.metric(f"🛡️ {interval_label}", conf_range_str)
        if tech_mode:
            st.caption(f"Phương pháp tính biên: {conf_mode}")
        k3.metric("📋 Lịch tàu đã đăng ký", sched_str, berth_name)
        k4.metric("🚦 Trạng thái lịch", risk_badge, f"Lệch {sched_offset:+.1f} giờ")

        if risk == "ĐỎ":
            st.error(
                f"🔴 **Hành động ngay:** Dời khung **{berth_name}**{shift_str} (trễ **{sched_offset:.1f}h**); "
                f"xếp tàu khác vào khung `{sched_str}`."
            )
        elif risk == "VÀNG":
            st.warning(
                f"🟡 **Cần lưu ý:** Báo hoa tiêu & tổ bốc xếp tại **{berth_name}** điều chỉnh lệch **{sched_offset:+.1f}h**."
            )
        else:
            st.success(f"🟢 **Đúng kế hoạch:** Giữ nguyên lịch tại **{berth_name}**.")

    # BUOC 2: LICH CAU BEN & PHAT HIEN TRUNG GIO
    with st.container(border=True):
        st.markdown("#### 📅 Bước 2: Xem lịch cầu bến & phát hiện trùng giờ")
        c_filt, c_hint = st.columns([1.2, 2.0], vertical_alignment="bottom")
        h_filter = c_filt.selectbox(
            "Lọc theo khung thời gian đến",
            options=["Tất cả (trong 7 ngày)", *HORIZON_LABELS],
        )
        c_hint.caption("💡 **Cách đọc biểu đồ:** Thanh màu là khung giờ an toàn 90% (mô hình thật); vạch đứng đen là giờ dự kiến (mô hình thật); hình thoi trắng là giờ tàu tự báo (mô phỏng `Self_Reported_Offset_h`); nhãn **⚠️** là tàu bị trùng giờ bến.")
        c_hint.caption(f"💡 **Cách đọc biểu đồ:** Thanh màu là {interval_label.lower()}; vạch đứng đen là giờ dự kiến; hình thoi trắng là giờ tàu tự báo; nhãn **⚠️** là tàu bị trùng giờ bến.")

        with st.expander("⚙️ Tham số tính phí lưu tàu & bốc xếp (Bấm để chỉnh)", expanded=False):
            c_p1, c_p2, c_p3 = st.columns(3)
            demurrage_rate = c_p1.number_input(
                "Phí lưu tàu (USD/ngày)",
                min_value=5000,
                max_value=120000,
                value=int(cfg["business"]["demurrage_usd_per_day_default"]),
                step=500,
                help="Chi phí thuê/lưu tàu chậm bến trung bình 15,800 - 90,500 USD/ngày",
            )
            ilwu_rate = c_p2.number_input(
                "Giá bốc xếp (USD/giờ)",
                min_value=20.0,
                max_value=150.0,
                value=float(cfg["business"]["ilwu_labor_usd_per_hour"]),
                step=1.0,
                help="Đơn giá nhân công bốc xếp tham chiếu ILWU (56.85 USD/giờ/người)",
            )
            gang_size = c_p3.number_input(
                "Số công nhân / tổ",
                4,
                40,
                int(cfg["business"]["default_gang_size"]),
                2,
                help="Số công nhân trong một tổ bốc xếp cầu tàu",
            )

        view_df = _assign_berths_and_conflicts(
            fleet_df,
            berth_cfg=berth_cfg,
            turnaround_buf_h=float(cfg["business"]["berth_turnaround_buffer_hours"]),
            horizon_filter=h_filter,
            max_vessels=12,
        )
        if view_df.empty:
            st.info("Không có tàu nào thuộc khung thời gian đã chọn.")
            return fleet_df

        view_df = view_df.copy()
        view_df["Est_Idle_Cost_USD"] = (
            np.abs(view_df["Self_Reported_Offset_h"])
            * ((demurrage_rate / 24.0) * 0.35 + ilwu_rate * gang_size)
        ).round(0)

        gantt_df = view_df.head(9).iloc[::-1].copy()
        fig_g = go.Figure()
        cmap = {"XANH": "#22c55e", "VÀNG": "#f59e0b", "ĐỎ": "#ef4444"}
        name_map = {"XANH": "🟢 Đúng lịch", "VÀNG": "🟡 Lưu ý", "ĐỎ": "🔴 Trễ nhiều"}
        seen_legend = set()
        y_labels: List[str] = []

        for _, r in gantt_df.iterrows():
            conf_tag = "⚠️ " if bool(r["Berth_Conflict"]) else ""
            lbl = f"{conf_tag}{r['Vessel_Hash_ID']} - {r['Berth_Assigned']}"
            y_labels.append(lbl)
            r_lvl = str(r["Risk_Level"])
            show_leg = r_lvl not in seen_legend
            seen_legend.add(r_lvl)
            fig_g.add_trace(
                go.Scatter(
                    x=[r["Conformal_Lower_h"], r["Conformal_Upper_h"]],
                    y=[lbl, lbl],
                    mode="lines",
                    name=name_map.get(r_lvl, r_lvl),
                    legendgroup=r_lvl,
                    line=dict(color=cmap.get(r_lvl, "#64748b"), width=14),
                    opacity=0.7,
                    showlegend=show_leg,
                    hovertemplate=f"{lbl}<br>{interval_label}: [{r['Conformal_Lower_h']:.1f}h - {r['Conformal_Upper_h']:.1f}h]<extra></extra>",
                )
            )
        fig_g.add_trace(
            go.Scatter(
                x=gantt_df["Pred_Hours"],
                y=y_labels,
                mode="markers",
                name="Giờ dự kiến",
                marker=dict(symbol="line-ns-open", size=14, line=dict(width=3, color="#0f172a")),
            )
        )
        fig_g.add_trace(
            go.Scatter(
                x=gantt_df["Pred_Hours"] - gantt_df["Self_Reported_Offset_h"],
                y=y_labels,
                mode="markers",
                name="Giờ tàu tự báo",
                marker=dict(symbol="diamond", size=10, color="#ffffff", line=dict(width=2, color="#0f172a")),
            )
        )
        fig_g.add_vline(x=0.0, line_dash="solid", line_color="#0f172a", line_width=1.5, annotation_text="Hiện tại")
        fig_g.add_vline(x=24.0, line_dash="dot", line_color="#64748b", annotation_text="24 giờ")
        fig_g.add_vline(x=48.0, line_dash="dot", line_color="#64748b", annotation_text="48 giờ")
        fig_g.add_vline(x=72.0, line_dash="dot", line_color="#64748b", annotation_text="72 giờ")
        fig_g.update_layout(
            xaxis_title="Thời gian còn lại cho đến khi cập bến (giờ)",
            yaxis_title="",
            height=360,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0.0),
        )
        st.plotly_chart(fig_g, width="stretch")

    # BUOC 3: TONG HOP RUI RO & BANG HANH DONG
    with st.container(border=True):
        st.markdown("#### 📊 Bước 3: Tổng hợp thiệt hại & Danh sách hành động")
        n_conf = int(view_df["Berth_Conflict"].sum())
        c_donut, c_kpi = st.columns([1.0, 2.0], vertical_alignment="center")
        with c_donut:
            risk_counts = view_df["Risk_Level"].value_counts().reindex(["XANH", "VÀNG", "ĐỎ"], fill_value=0)
            fig_pie = go.Figure(
                data=[
                    go.Pie(
                        labels=["🟢 Đúng lịch", "🟡 Lưu ý", "🔴 Trễ nhiều"],
                        values=[int(risk_counts["XANH"]), int(risk_counts["VÀNG"]), int(risk_counts["ĐỎ"])],
                        hole=0.58,
                        marker=dict(colors=["#22c55e", "#f59e0b", "#ef4444"]),
                        textinfo="value+percent",
                    )
                ]
            )
            fig_pie.update_layout(
                height=210,
                margin=dict(l=5, r=5, t=10, b=5),
                showlegend=True,
                legend=dict(orientation="h", yanchor="top", y=-0.05, x=0.05),
            )
            st.plotly_chart(fig_pie, width="stretch")

        with c_kpi:
            b1, b2, b3 = st.columns(3)
            b1.metric("🚢 Tàu sắp cập bến", f"{len(view_df)} tàu", f"{int((view_df['Risk_Level'] == 'ĐỎ').sum())} trễ nhiều | {n_conf} trùng bến")
            b2.metric("💸 Chi phí rủi ro", f"${view_df['Est_Idle_Cost_USD'].sum():,.0f}", "Nếu dùng giờ tàu tự báo")
            b3.metric("💰 Tiết kiệm dự kiến", f"${view_df['Est_Idle_Cost_USD'].sum() * 0.42:,.0f}", "Nhờ điều phối sớm 24-48-72h")

        view_disp = view_df.copy()
        view_disp["Risk_Badge"] = view_disp["Risk_Level"].map({"XANH": "🟢 ĐÚNG", "VÀNG": "🟡 LƯU Ý", "ĐỎ": "🔴 TRỄ"})
        show_cols = [
            "Vessel_Hash_ID",
            "Vessel_Group",
            "Berth_Assigned",
            "Pred_Hours",
            "Conformal_HalfWidth_h",
            "Self_Reported_Offset_h",
            "Risk_Badge",
            "Est_Idle_Cost_USD",
            "Dispatch_Action",
        ]
        rename_map = {
            "Vessel_Hash_ID": "Mã tàu",
            "Vessel_Group": "Loại tàu",
            "Berth_Assigned": "Bến phân bổ",
            "Pred_Hours": "Còn lại (giờ)",
            "Conformal_HalfWidth_h": "Nửa độ rộng biên (h)",
            "Self_Reported_Offset_h": "Lệch lịch (h)",
            "Risk_Badge": "Cảnh báo",
            "Est_Idle_Cost_USD": "Chi phí rủi ro (USD)",
            "Dispatch_Action": "Hành động đề xuất",
        }
        export_df = view_disp[[c for c in show_cols if c in view_disp.columns]].rename(columns=rename_map)
        max_h = max(24.0, float(export_df["Còn lại (giờ)"].max()) if "Còn lại (giờ)" in export_df else 168.0)
        max_cost = max(1000.0, float(export_df["Chi phí rủi ro (USD)"].max()) if "Chi phí rủi ro (USD)" in export_df else 10000.0)
        st.dataframe(
            export_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Còn lại (giờ)": st.column_config.ProgressColumn(
                    "Còn lại (giờ)", format="%.1f h", min_value=0.0, max_value=max_h
                ),
                "Chi phí rủi ro (USD)": st.column_config.ProgressColumn(
                    "Chi phí rủi ro (USD)", format="$%,.0f", min_value=0.0, max_value=max_cost
                ),
            },
        )

        csv_bytes = export_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 Tải xuống kế hoạch điều độ cầu bến (.csv)",
            data=csv_bytes,
            file_name="ke_hoach_dieu_do_cau_ben.csv",
            mime="text/csv",
        )

    # BUOC 4: 4 CHI SO HIEU QUA DIEU DO THUC TE (KHOI NGHIEP VU CANG BIEN)
    with st.container(border=True):
        st.markdown("#### 🎯 Bước 4: Đánh giá hiệu quả điều độ thực tế (4 chỉ số vận hành cảng)")
        st.caption("So sánh **giờ hệ thống dự báo** với **giờ tàu cập bến thực tế** trong dữ liệu kiểm chứng (khác với Bước 1–3 đang so với giờ tàu tự khai báo).")
        if {"Target_Hours", "Pred_Hours"}.issubset(fleet_df.columns):
            eval_df = fleet_df.dropna(subset=["Target_Hours", "Pred_Hours"]).copy()
            if eval_df.empty:
                st.info("Chưa có dữ liệu giờ cập bến thực tế để tính 4 chỉ số điều độ.")
                return fleet_df

            c_o0, c_o1, c_o2, c_o3 = st.columns(4)
            scope_4 = c_o0.selectbox(
                "Nhóm tàu đánh giá (Chỉ số 1, 2, 4)",
                options=["Tàu sắp vào (< 24 giờ - Lúc gọi ca)", "Tất cả tàu (0 - 7 ngày)"],
                index=0,
                help="Thực tế cảng chỉ gọi tổ bốc xếp khi tàu còn dưới 24 giờ.",
            )
            delta_jit = float(c_o1.selectbox("Sai số cho phép của lịch bến", options=[1.0, 2.0, 3.0], index=1, format_func=lambda v: f"±{v:.0f} giờ"))
            h_sub = float(c_o2.selectbox("Tầm gần bờ gọi hoa tiêu / tàu kéo", options=[6.0, 12.0], index=1, format_func=lambda v: f"Còn ≤ {v:.0f} giờ"))
            delta_srv = float(c_o3.selectbox("Sai số cho phép đón hoa tiêu", options=[0.5, 1.0], index=1, format_func=lambda v: f"±{v:.1f} giờ"))

            yt_all = pd.to_numeric(eval_df["Target_Hours"], errors="coerce").to_numpy(dtype=np.float64)
            yp_all = pd.to_numeric(eval_df["Pred_Hours"], errors="coerce").to_numpy(dtype=np.float64)
            valid = np.isfinite(yt_all) & np.isfinite(yp_all)
            yt_all, yp_all = yt_all[valid], yp_all[valid]

            if "< 24 giờ" in scope_4 and np.any(yt_all < 24.0):
                m_sc = yt_all < 24.0
                yt, yp = yt_all[m_sc], yp_all[m_sc]
                scope_lbl = "< 24h"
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

            m1, m2, m3, m4 = st.columns(4)
            with m1:
                with st.container(border=True):
                    st.metric(f"👷 1. Cảng chờ tàu ({scope_lbl})", f"{mean_idle:.2f} giờ")
                    st.caption("Tàu đến **muộn hơn** dự báo → công nhân, cẩu bờ & tàu kéo phải chờ rỗng.")
            with m2:
                with st.container(border=True):
                    st.metric(f"✅ 2. Cập bến đúng lịch (±{delta_jit:.0f}h)", f"{jit_rate:.1f}%")
                    st.caption(f"Tính trên **{len(yt):,} lượt** ({scope_lbl}) — tàu vào đúng khung giờ hẹn để xoay vòng bến.")
            with m3:
                with st.container(border=True):
                    st.metric(f"🚤 3. Đúng giờ đón hoa tiêu (±{delta_srv:.1f}h)", f"{service_rate:.1f}%")
                    st.caption(f"Tính trên **{n_sub:,} lượt** gần bờ (≤{h_sub:.0f}h) — không phải hủy hay điều lại tàu kéo.")
            with m4:
                with st.container(border=True):
                    st.metric(f"⚓ 4. Tàu neo chờ bến ({scope_lbl})", f"{mean_wait:.2f} giờ")
                    st.caption("Tàu đến **sớm hơn** dự báo → phải neo ngoài luồng chờ bến trống.")

            # Bieu do truc quan so sanh Thoi gian cho vs Ty le dung hen
            ch_l, ch_r = st.columns(2)
            with ch_l:
                fig_t = go.Figure(
                    data=[
                        go.Bar(
                            x=["👷 Cảng chờ tàu (Tàu muộn)", "⚓ Tàu chờ bến (Tàu sớm)"],
                            y=[mean_idle, mean_wait],
                            marker_color=["#ef4444", "#f59e0b"],
                            text=[f"{mean_idle:.2f} giờ", f"{mean_wait:.2f} giờ"],
                            textposition="auto",
                        )
                    ]
                )
                fig_t.update_layout(
                    title="Thời gian chờ lãng phí trung bình (giờ/lượt)",
                    yaxis_title="Số giờ trung bình",
                    height=250,
                    margin=dict(l=15, r=15, t=40, b=20),
                )
                st.plotly_chart(fig_t, width="stretch")

            with ch_r:
                lo_all = pd.to_numeric(eval_df["Conformal_Lower_h"], errors="coerce").to_numpy(dtype=np.float64)[valid]
                hi_all = pd.to_numeric(eval_df["Conformal_Upper_h"], errors="coerce").to_numpy(dtype=np.float64)[valid]
                if "< 24 giờ" in scope_4 and np.any(yt_all < 24.0):
                    lo_sc, hi_sc = lo_all[yt_all < 24.0], hi_all[yt_all < 24.0]
                else:
                    lo_sc, hi_sc = lo_all, hi_all
                cov90 = float(np.mean((yt >= lo_sc) & (yt <= hi_sc)) * 100.0)
                fig_r = go.Figure(
                    data=[
                        go.Bar(
                            x=[f"✅ Đúng lịch bến (±{delta_jit:.0f}h)", f"🚤 Đón hoa tiêu (±{delta_srv:.1f}h)", f"🛡️ Trong khung an toàn ({scope_lbl})"],
                            y=[jit_rate, service_rate, cov90],
                            marker_color=["#0284c7", "#14b8a6", "#22c55e"],
                            text=[f"{jit_rate:.1f}%", f"{service_rate:.1f}%", f"{cov90:.1f}%"],
                            textposition="auto",
                        )
                    ]
                )
                fig_r.update_layout(
                    title="Tỷ lệ điều độ đúng hẹn (%)",
                    yaxis=dict(title="Tỷ lệ (%)", range=[0, 108]),
                    height=250,
                    margin=dict(l=15, r=15, t=40, b=20),
                )
                st.plotly_chart(fig_r, width="stretch")

            with st.expander("📐 Công thức quy đổi từ MAE, RMSE, R² (Dành cho đối soát)", expanded=tech_mode):
                mae_val = float(np.mean(abs_err))
                rmse_val = float(np.sqrt(np.mean((yt - yp) ** 2)))
                ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
                r2_val = 1.0 - float(np.sum((yt - yp) ** 2)) / ss_tot if ss_tot > 1e-12 else 0.0
                st.caption(f"Đo trực tiếp trên tập đang nạp: **MAE = {mae_val:.2f} giờ** | **RMSE = {rmse_val:.2f} giờ** | **R² = {r2_val:.4f}**")
                conv_df = pd.DataFrame([
                    {"Độ đo nghiệp vụ": "1. Chờ không tải (Idle_Time)", "Công thức": "max(0, y_i - y_hat_i)", "Quy đổi xấp xỉ": f"~ 1/2 MAE ({0.5 * mae_val:.2f}h); thực đo = {mean_idle:.2f}h"},
                    {"Độ đo nghiệp vụ": "2. Tuân thủ lịch bến (JIT_Rate)", "Công thức": f"mean(|y_i - y_hat_i| <= {delta_jit:.0f}h) x 100%", "Quy đổi xấp xỉ": f"[2*Phi(dt/RMSE)-1]; thực đo = {jit_rate:.1f}%"},
                    {"Độ đo nghiệp vụ": "3. Dịch vụ Hoa tiêu/Tàu kéo", "Công thức": f"mean(|y_i - y_hat_i| <= {delta_srv:.1f}h | y_i <= {h_sub:.0f}h)", "Quy đổi xấp xỉ": f"Tiệm cận 100% khi MAE_short <= {delta_srv:.1f}h; thực đo = {service_rate:.1f}%"},
                    {"Độ đo nghiệp vụ": "4. Neo chờ tàu biển (Wait_Time)", "Công thức": "max(0, y_hat_i - y_i)", "Quy đổi xấp xỉ": f"MAE - Idle_Time (~{0.5 * mae_val:.2f}h); thực đo = {mean_wait:.2f}h"},
                ])
                st.dataframe(conv_df, width="stretch", hide_index=True)
        else:
            st.info("Tệp vừa tải lên chưa có cột giờ cập bến thực tế (`Target_Hours`) để tính 4 chỉ số đối chiếu.")

    return fleet_df
