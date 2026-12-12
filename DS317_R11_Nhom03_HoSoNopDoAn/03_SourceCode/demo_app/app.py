"""Ung dung Web - Trung Tam Dieu Do Cau Ben & Du Bao ETA Hang Hai."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.data_loader import load_config, load_demo_dataset, load_uploaded_ais
from components.model_inference import list_available_model_keys, load_model_bundle
from components.tab1_dispatch import render_tab1_dispatch
from components.tab3_monitoring import render_tab3_monitoring
from components.tab4_eda_results import render_tab4_eda_results


def main() -> None:
    """Diem khoi chay chinh cua ung dung Trung tam Dieu do Cau ben."""
    cfg = load_config()
    st.set_page_config(
        page_title=cfg["app"]["title"],
        page_icon=":anchor:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("🚢 Trung Tâm Điều Độ Cầu Bến & Dự Báo Giờ Cập Bến")
    st.caption(cfg["app"]["subtitle"])

    df_demo, demo_path = load_demo_dataset()

    with st.sidebar:
        st.header("🧭 Bảng Điều Khiển")

        with st.container(border=True):
            st.markdown("**1. Nguồn Dữ Liệu Tàu**")
            source_mode = st.radio(
                "Chọn nguồn",
                options=["Luồng tàu đang hành trình (Mặc định)", "Tải danh sách tàu từ máy (.csv / .parquet)"],
                label_visibility="collapsed",
            )
            df_active = df_demo
            if source_mode.startswith("Tải"):
                up = st.file_uploader("Chọn tệp danh sách tàu", type=["csv", "parquet"])
                if up is not None:
                    df_active = load_uploaded_ais(up)
                    st.success(f"Đã nạp `{len(df_active):,}` dòng từ `{up.name}`.")
                else:
                    st.info("Chưa chọn tệp — đang dùng dữ liệu mẫu.")
            else:
                st.caption(f"Đang theo dõi `{len(df_demo):,}` tín hiệu tàu")

        unique_vessels = df_active.drop_duplicates(subset=["Vessel_Hash_ID"]).reset_index()

        def _fmt_vessel(idx: int) -> str:
            row = df_active.loc[idx]
            d_val = pd.to_numeric(row.get("Dist_To_Berth_NM"), errors="coerce")
            d_txt = f"{d_val:.0f} hải lý" if pd.notna(d_val) else "N/A"
            return f"{row['Vessel_Hash_ID']} - {row['Vessel_Group']} ({d_txt})"

        with st.container(border=True):
            st.markdown("**2. Chọn Tàu & Khu Bến**")
            selected_idx = st.selectbox(
                "Tàu cần theo dõi",
                options=unique_vessels["index"].tolist(),
                format_func=_fmt_vessel,
            )
            berth_profile_name = st.selectbox(
                "Khu bến quản lý",
                options=list(cfg["berth_profiles"].keys()),
            )

        with st.container(border=True):
            st.markdown("**3. Tùy Chọn & Kỹ Thuật**")
            tech_mode = st.toggle(
                "Chế độ Kỹ thuật / Đối soát Báo cáo",
                value=False,
                help="Bật khi cần xem thông số mô hình và bảng đối sánh thực nghiệm.",
            )
            with st.expander("⚙️ Chế độ dự báo", expanded=tech_mode):
                model_key = st.selectbox(
                    "Chế độ dự báo giờ cập bến",
                    options=list_available_model_keys(),
                    format_func=lambda k: cfg["models"]["candidates"][k]["tech_label" if tech_mode else "label"],
                )
                operational_mode = st.checkbox(
                    "Biên an toàn thực tế (7 ngày tới)",
                    value=True,
                    help="Tắt để xem khoảng dự báo rộng toàn cục bao gồm cả tàu neo chờ dài ngày.",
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

    tab1, tab2, tab3 = st.tabs([
        "🚢 1. Điều độ Cầu Bến",
        "🚦 2. Cảnh báo Dữ liệu",
        "📊 3. Thống kê Đội tàu",
    ])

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
        )

    with tab2:
        render_tab3_monitoring(
            df_active=df_active,
            df_pred=df_pred,
            tech_mode=tech_mode,
        )

    with tab3:
        render_tab4_eda_results(df_active, tech_mode=tech_mode)


if __name__ == "__main__":
    main()
