"""Ung dung Web - Trung Tam Dieu Do Cau Ben & Du Bao ETA Hang Hai."""

from __future__ import annotations

import html

import pandas as pd
import streamlit as st

from components.data_loader import load_config, load_demo_dataset, load_uploaded_ais
from components.model_inference import load_model_bundle
from components.tab1_dispatch import (
    _cached_fleet_predict,
    clean_vessel_group,
    render_tab1_dispatch,
    short_vessel_id,
)
from components.tab2_performance import render_tab2_performance
from components.tab4_eda_results import render_tab4_eda_results

_BERTH_PROFILE_CLEAN: dict[str, str] = {
    "Cảng 2 Bến (Bến 1 Tàu hàng, Bến 2 Tàu dầu)": "Cảng 2 Bến: 1 Hàng, 1 Dầu",
    "Tổ hợp 4 Bến chuyên dụng (1A/1B Tàu hàng, 2A/2B Tàu dầu)": "Tổ hợp 4 Bến: 2 Hàng, 2 Dầu",
}


def _inject_maritime_css() -> None:
    """Inject lightweight maritime operational dashboard styling compatible with light and dark themes."""
    css = "\n".join(
        [
            "<style>",
            ".block-container { padding-top: 3.0rem; padding-bottom: 2.25rem; }",
            ".maritime-hero { background: linear-gradient(125deg, #0b2545 0%, #134e6f 58%, #0284c7 100%); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 14px; padding: 0.95rem 1.35rem; margin-bottom: 0.85rem; color: #f8fafc; box-shadow: 0 6px 18px rgba(11, 37, 69, 0.16); display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 0.75rem; }",
            ".maritime-hero-title { font-size: 1.42rem; font-weight: 750; line-height: 1.25; margin: 0; color: #ffffff; letter-spacing: -0.01em; }",
            ".maritime-hero-sub { font-size: 0.86rem; color: #dbeafe; margin-top: 0.22rem; line-height: 1.35; }",
            ".maritime-badges { display: flex; flex-wrap: wrap; gap: 0.45rem; align-items: center; }",
            ".maritime-badge { background: rgba(255, 255, 255, 0.14); border: 1px solid rgba(255, 255, 255, 0.26); color: #f8fafc; border-radius: 999px; padding: 0.24rem 0.7rem; font-size: 0.77rem; font-weight: 600; white-space: nowrap; }",
            ".maritime-badge-accent { background: rgba(34, 197, 94, 0.22); border-color: rgba(134, 239, 172, 0.45); color: #f0fdf4; }",
            'div[data-testid="stMetric"] { background: rgba(148, 163, 184, 0.06); border: 1px solid rgba(148, 163, 184, 0.26); border-top: 3px solid #0284c7; border-radius: 10px; padding: 0.7rem 0.9rem; box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04); }',
            'div[data-testid="stMetricLabel"] { font-weight: 600; font-size: 0.84rem; }',
            'div[data-testid="stMetricLabel"] p { white-space: normal !important; overflow: visible !important; text-overflow: unset !important; }',
            'div[data-testid="stMetricValue"] { font-weight: 750; font-size: 1.14rem; line-height: 1.25; }',
            'div[data-testid="stMetricValue"] > div, div[data-testid="stMetricValue"] p { white-space: normal !important; overflow: visible !important; text-overflow: unset !important; word-break: break-word; }',
            'div[data-testid="stMetricDelta"] > div, div[data-testid="stMetricDelta"] p { white-space: normal !important; overflow: visible !important; text-overflow: unset !important; }',
            ".z-notice-strip { background: rgba(245, 158, 11, 0.09); border: 1px solid rgba(245, 158, 11, 0.28); border-left: 4px solid #f59e0b; border-radius: 8px; padding: 0.5rem 0.85rem; margin-bottom: 0.75rem; font-size: 0.84rem; line-height: 1.4; }",
            ".z-telemetry-bar { background: rgba(2, 132, 199, 0.08); border: 1px solid rgba(2, 132, 199, 0.26); border-left: 4px solid #0284c7; border-radius: 9px; padding: 0.52rem 0.85rem; margin-bottom: 0.75rem; font-size: 0.88rem; display: flex; flex-wrap: wrap; gap: 0.55rem 1.2rem; align-items: center; }",
            ".z-telemetry-item strong { font-weight: 700; }",
            ".vessel-spec-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.45rem; margin-bottom: 0.65rem; }",
            ".vessel-spec-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.42rem; margin-top: 0.2rem; }",
            ".vessel-spec-card { background: rgba(148, 163, 184, 0.08); border: 1px solid rgba(148, 163, 184, 0.24); border-radius: 8px; padding: 0.42rem 0.58rem; min-width: 0; }",
            ".vessel-spec-lbl { font-size: 0.74rem; opacity: 0.8; line-height: 1.2; }",
            ".vessel-spec-val { font-size: 0.92rem; font-weight: 750; margin-top: 0.12rem; line-height: 1.25; white-space: normal; word-break: break-word; }",
            ".risk-kpi-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.55rem; margin-bottom: 0.55rem; }",
            ".risk-kpi-card { background: rgba(148, 163, 184, 0.07); border: 1px solid rgba(148, 163, 184, 0.26); border-top: 3px solid #0284c7; border-radius: 10px; padding: 0.58rem 0.7rem; min-width: 0; }",
            ".risk-kpi-lbl { font-size: 0.8rem; font-weight: 650; opacity: 0.88; line-height: 1.25; white-space: normal; }",
            ".risk-kpi-val { font-size: 1.15rem; font-weight: 750; line-height: 1.25; margin-top: 0.18rem; white-space: normal; word-break: break-word; }",
            ".risk-kpi-delta { font-size: 0.76rem; opacity: 0.82; line-height: 1.3; margin-top: 0.18rem; white-space: normal; }",
            ".conflict-alert-box { background: linear-gradient(135deg, rgba(239, 68, 68, 0.11), rgba(245, 158, 11, 0.08)); border: 1px solid rgba(239, 68, 68, 0.36); border-left: 5px solid #dc2626; border-radius: 10px; padding: 0.68rem 0.85rem; margin: 0.55rem 0; }",
            ".conflict-alert-hdr { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.4rem; font-weight: 750; font-size: 0.92rem; color: #ef4444; margin-bottom: 0.42rem; }",
            ".conflict-count-pill { background: #dc2626; color: #ffffff; border-radius: 999px; padding: 0.12rem 0.55rem; font-size: 0.74rem; font-weight: 700; }",
            ".conflict-pair-row { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35rem 0.55rem; padding: 0.36rem 0.5rem; margin-top: 0.32rem; background: rgba(15, 23, 42, 0.04); border: 1px solid rgba(239, 68, 68, 0.22); border-radius: 7px; font-size: 0.81rem; }",
            ".conflict-berth-badge { background: rgba(2, 132, 199, 0.14); border: 1px solid rgba(2, 132, 199, 0.35); color: #0284c7; border-radius: 6px; padding: 0.08rem 0.42rem; font-weight: 700; font-size: 0.76rem; }",
            ".conflict-gap-pill { background: rgba(239, 68, 68, 0.14); border: 1px solid rgba(239, 68, 68, 0.35); color: #dc2626; border-radius: 6px; padding: 0.08rem 0.42rem; font-weight: 700; font-size: 0.76rem; }",
            ".conflict-action-txt { font-weight: 600; opacity: 0.9; font-size: 0.78rem; }",
            ".conflict-ok-box { background: rgba(34, 197, 94, 0.10); border: 1px solid rgba(34, 197, 94, 0.32); border-left: 5px solid #16a34a; border-radius: 10px; padding: 0.62rem 0.85rem; margin: 0.55rem 0; font-size: 0.86rem; font-weight: 600; }",
            ".kpi-mini-note { font-size: 0.78rem; opacity: 0.82; margin: -0.35rem 0 0.45rem 0.1rem; line-height: 1.3; }",
            ".horizon-pill-card { background: rgba(148, 163, 184, 0.07); border: 1px solid rgba(148, 163, 184, 0.25); border-radius: 10px; padding: 0.58rem 0.75rem; margin-top: 0.4rem; }",
            ".horizon-pill-tag { font-size: 0.73rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.02em; }",
            ".horizon-pill-title { font-size: 0.88rem; font-weight: 650; margin-top: 0.1rem; }",
            ".horizon-pill-val { font-size: 1.22rem; font-weight: 750; margin-top: 0.12rem; }",
            ".horizon-pill-pct { font-size: 0.78rem; opacity: 0.82; }",
            ".sidebar-brand { background: linear-gradient(135deg, rgba(11, 37, 69, 0.12), rgba(2, 132, 199, 0.10)); border: 1px solid rgba(2, 132, 199, 0.25); border-left: 4px solid #0284c7; border-radius: 10px; padding: 0.65rem 0.85rem; margin-bottom: 0.7rem; }",
            ".sidebar-brand-title { font-size: 1.05rem; font-weight: 750; margin: 0; }",
            ".sidebar-brand-sub { font-size: 0.78rem; opacity: 0.82; margin-top: 0.15rem; }",
            ".sidebar-sec-label { font-size: 0.85rem; font-weight: 700; letter-spacing: 0.01em; border-left: 3px solid #0284c7; padding-left: 0.45rem; margin-bottom: 0.35rem; }",
            ".sidebar-sec-label-tech { border-left-color: #f59e0b; }",
            'button[data-baseweb="tab"] { font-weight: 650; padding-top: 0.55rem; padding-bottom: 0.55rem; }',
            "</style>",
        ]
    )
    st.markdown(css, unsafe_allow_html=True)


def main() -> None:
    """Diem khoi chay chinh cua ung dung Trung tam Dieu do Cau ben."""
    cfg = load_config()
    st.set_page_config(
        page_title=cfg["app"]["title"],
        page_icon=":anchor:",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _inject_maritime_css()

    df_demo, demo_path = load_demo_dataset()

    with st.sidebar:
        sidebar_brand_html = "".join(
            [
                '<div class="sidebar-brand">',
                '<div class="sidebar-brand-title">🧭 Bảng Điều Khiển</div>',
                '<div class="sidebar-brand-sub">Bộ lọc điều độ tác nghiệp &amp; đối soát kỹ thuật</div>',
                "</div>",
            ]
        )
        st.markdown(sidebar_brand_html, unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="sidebar-sec-label">1. Nguồn Dữ Liệu Tàu</div>', unsafe_allow_html=True)
            source_mode = st.radio(
                "Chọn nguồn",
                options=["Luồng tàu đang hành trình", "Tải danh sách tàu từ máy"],
                label_visibility="collapsed",
                help="Chọn dữ liệu AIS đang hành trình hoặc tải lên tệp CSV / Parquet từ máy.",
            )
            df_active = df_demo
            if source_mode.startswith("Tải"):
                up = st.file_uploader("Chọn tệp danh sách tàu CSV / Parquet", type=["csv", "parquet"])
                if up is not None:
                    try:
                        df_uploaded = load_uploaded_ais(up)
                        if df_uploaded.empty:
                            st.warning(f"Tệp `{up.name}` không có dòng dữ liệu nào - đang dùng dữ liệu mẫu.")
                        else:
                            df_active = df_uploaded
                            st.success(f"Đã nạp `{len(df_active):,}` dòng từ `{up.name}`.")
                    except Exception as exc:
                        st.error(f"Không đọc được tệp `{up.name}`: {exc}. Đang dùng dữ liệu mẫu.")
                else:
                    st.info("Chưa chọn tệp - đang dùng dữ liệu mẫu.")
            else:
                st.caption(f"Đang theo dõi `{len(df_demo):,}` tín hiệu tàu")

        if df_active.empty:
            st.error("Không có dữ liệu tàu để hiển thị.")
            return

        unique_vessels = df_active.drop_duplicates(subset=["Vessel_Hash_ID"]).reset_index()

        model_key = str(cfg["models"]["default_key"])
        model_cfg = cfg["models"]["candidates"][model_key]
        tech_active = bool(st.session_state.get("sidebar_tech_mode", False))

        def _fmt_vessel(idx: int) -> str:
            row = df_active.loc[idx]
            d_val = pd.to_numeric(row.get("Dist_To_Berth_NM"), errors="coerce")
            d_txt = f"{d_val:.0f} hl" if pd.notna(d_val) else "N/A"
            grp_disp = clean_vessel_group(str(row["Vessel_Group"]), tech_mode=tech_active)
            if not tech_active:
                grp_short = "Dầu" if "Dầu" in grp_disp else ("Hàng" if "Hàng" in grp_disp else grp_disp)
                v_disp = short_vessel_id(str(row["Vessel_Hash_ID"]))
                return f"{v_disp} | {grp_short} · {d_txt}"
            v_disp = str(row["Vessel_Hash_ID"])
            return f"{v_disp} | {grp_disp} · {d_txt}"

        with st.container(border=True):
            st.markdown('<div class="sidebar-sec-label">2. Chọn Tàu &amp; Khu Bến</div>', unsafe_allow_html=True)
            selected_idx = st.selectbox(
                "Tàu cần theo dõi",
                options=unique_vessels["index"].tolist(),
                format_func=_fmt_vessel,
            )
            berth_profile_name = st.selectbox(
                "Khu bến quản lý",
                options=list(cfg["berth_profiles"].keys()),
                format_func=lambda k: k if tech_active else _BERTH_PROFILE_CLEAN.get(k, k.split("(")[0].strip()),
            )

        with st.container(border=True):
            st.markdown(
                '<div class="sidebar-sec-label sidebar-sec-label-tech">3. Tùy Chọn &amp; Kỹ Thuật</div>',
                unsafe_allow_html=True,
            )
            operational_mode = st.checkbox(
                "Biên an toàn thực tế 7 ngày tới",
                value=True,
                help="Tắt để xem khoảng dự báo rộng toàn cục bao gồm cả tàu neo chờ dài ngày.",
            )
            tech_mode = st.toggle(
                "Chế độ Kỹ thuật / Đối soát Báo cáo",
                value=False,
                key="sidebar_tech_mode",
                help="Bật khi cần xem thông số mô hình cố định và bảng đối sánh thực nghiệm.",
            )
            if tech_mode:
                st.info(
                    f"Tổ hợp cố định: **{model_cfg['tech_label']}**\n\n"
                    f"Pipeline: `{model_cfg.get('pipeline_summary', '')}`\n\n"
                    f"Căn cứ: `{model_cfg.get('selection_basis', '')}`"
                )

            interval_method = "e0"
            if tech_mode and not operational_mode:
                interval_method = st.selectbox(
                    "Phương pháp khoảng dự báo",
                    options=["e0", "e4"],
                    format_func={
                        "e0": "E0 M7 Adaptive",
                        "e4": "M7+ E4 Asym Norm",
                    }.get,
                )

        bundle = load_model_bundle(model_key)
        if tech_mode:
            st.caption(
                f"Nguồn: `{demo_path}` | Trọng số: "
                f"`{'Trọng số thật' if bundle['mode'] == 'real_weights' else 'Dự phòng động học'}`"
            )
        else:
            st.caption("🔒 Mã tàu đã được ẩn danh bảo mật.")

    mode_badge = "Tác nghiệp 7 ngày" if operational_mode else f"Toàn cục - {interval_method.upper()}"
    if tech_mode:
        weight_badge = "Trọng số thật" if bundle["mode"] == "real_weights" else "Dự phòng động học"
    else:
        weight_badge = "Hệ thống sẵn sàng" if bundle["mode"] == "real_weights" else "Ước lượng hành trình"
    berth_short = berth_profile_name.split("(")[0].strip()
    tech_badge_html = '<span class="maritime-badge">Chế độ Kỹ thuật</span>' if tech_mode else ""

    hero_sub = str(cfg["app"]["subtitle"])
    if tech_mode:
        hero_sub = f"{hero_sub} | {model_cfg.get('pipeline_summary', '')}"

    hero_html = "".join(
        [
            '<div class="maritime-hero">',
            "<div>",
            '<div class="maritime-hero-title">🚢 Trung Tâm Điều Độ Cầu Bến &amp; Dự Báo Giờ Cập Bến</div>',
            f'<div class="maritime-hero-sub">{html.escape(hero_sub)}</div>',
            "</div>",
            '<div class="maritime-badges">',
            f'<span class="maritime-badge maritime-badge-accent">● {html.escape(weight_badge)}</span>',
            f'<span class="maritime-badge">{html.escape(mode_badge)}</span>',
            f'<span class="maritime-badge">⚓ {html.escape(berth_short)}</span>',
            f'<span class="maritime-badge">📡 {len(df_active):,} tín hiệu</span>',
            tech_badge_html,
            "</div>",
            "</div>",
        ]
    )
    st.markdown(hero_html, unsafe_allow_html=True)

    df_pred = _cached_fleet_predict(
        df_active,
        str(bundle["key"]),
        str(bundle["mode"]),
        operational_mode,
        interval_method,
    )

    tab1, tab2, tab3 = st.tabs(
        [
            "🚢 1. Điều độ & Lịch cầu bến",
            "📊 2. Hiệu quả điều phối & Rủi ro",
            "🗺️ 3. Thống kê Đội tàu & Lưu lượng",
        ]
    )

    with tab1:
        df_pred = render_tab1_dispatch(
            df_active=df_active,
            selected_idx=int(selected_idx),
            bundle=bundle,
            cfg=cfg,
            berth_profile_name=berth_profile_name,
            operational_mode=operational_mode,
            tech_mode=tech_mode,
            interval_method=interval_method,
            df_pred=df_pred,
        )

    with tab2:
        render_tab2_performance(
            df_pred=df_pred,
            cfg=cfg,
            berth_profile_name=berth_profile_name,
            operational_mode=operational_mode,
            tech_mode=tech_mode,
        )

    with tab3:
        render_tab4_eda_results(df_active, df_pred=df_pred, tech_mode=tech_mode)


if __name__ == "__main__":
    main()
