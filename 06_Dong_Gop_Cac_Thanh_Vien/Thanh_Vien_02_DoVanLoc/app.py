"""Ung dung Web - Trung Tam Dieu Do Cau Ben & Du Bao ETA Hang Hai."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.data_loader import load_config, load_demo_dataset, load_uploaded_ais
from components.model_inference import list_available_model_keys, load_model_bundle
from components.tab1_dispatch import render_tab1_dispatch
from components.tab2_pipeline import render_tab2_pipeline
from components.tab3_monitoring import render_tab3_monitoring
from components.tab4_eda_results import render_tab4_eda_results


def main() -> None:
    """Diem khoi chay chinh cua ung dung Berth Planning Center."""
    cfg = load_config()
    st.set_page_config(
        page_title=cfg["app"]["title"],
        page_icon=":anchor:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("Trung Tâm Điều Độ Cầu Bến & Dự Báo ETA Hàng Hải")
    st.caption(cfg["app"]["subtitle"])

    with st.sidebar:
        st.header("Berth Planning Center")
        source_mode = st.radio(
            "Nguồn dữ liệu tàu",
            options=["Đội tàu đang hành trình (Hệ thống AIS)", "Tải tệp bản tin AIS (.csv / .parquet)"],
        )

        df_demo, demo_path = load_demo_dataset()
        df_active = df_demo
        if source_mode.startswith("Tải tệp"):
            up = st.file_uploader("Chọn tệp AIS (.csv hoặc .parquet)", type=["csv", "parquet"])
            if up is not None:
                df_active = load_uploaded_ais(up)
                st.success(f"Đã nạp `{len(df_active):,}` bản tin từ `{up.name}`.")
            else:
                st.info("Chưa chọn tệp mới - đang tạm hiển thị luồng AIS chuẩn.")
        else:
            st.caption(f"Đang kết nối `{len(df_demo):,}` bản tin AIS")

        unique_vessels = df_active.drop_duplicates(subset=["Vessel_Hash_ID"]).reset_index()

        def _fmt_vessel(idx: int) -> str:
            row = df_active.loc[idx]
            d_val = pd.to_numeric(row.get("Dist_To_Berth_NM"), errors="coerce")
            d_txt = f"{d_val:.0f} NM" if pd.notna(d_val) else "N/A"
            return f"{row['Vessel_Hash_ID']} - {row['Vessel_Group']} ({d_txt})"

        selected_idx = st.selectbox(
            "Chọn tàu cần điều độ",
            options=unique_vessels["index"].tolist(),
            format_func=_fmt_vessel,
        )

        berth_profile_name = st.selectbox(
            "Khu bến quản lý",
            options=list(cfg["berth_profiles"].keys()),
        )

        # Cong tac an cac chi tiet ky thuat/bao cao khoi giao dien dieu do vien
        st.markdown("---")
        tech_mode = st.toggle(
            "Chế độ Kỹ thuật / Đối soát Báo cáo",
            value=False,
            help="Mặc định tắt cho điều độ viên; bật khi cần kiểm tra đặc trưng mô hình và bảng đối sánh thực nghiệm.",
        )

        model_key = st.selectbox(
            "Mô hình dự báo ETA",
            options=list_available_model_keys(),
            format_func=lambda k: cfg["models"]["candidates"][k]["tech_label" if tech_mode else "label"],
        )

        operational_mode = st.checkbox(
            "Biên an toàn tác nghiệp (<= 168h)",
            value=True,
            help="Tắt để xem khoảng dự báo toàn cục bao gồm cả tàu neo chờ dài ngày > 168h.",
        )

        bundle = load_model_bundle(model_key)
        if tech_mode:
            st.caption(
                f"Nguồn dữ liệu: `{demo_path}` | Trạng thái trọng số: "
                f"`{'Trọng số thật' if bundle['mode'] == 'real_weights' else 'Dự phòng động học'}`"
            )
        else:
            st.caption("Định danh MMSI đã được mã hóa ẩn danh bảo mật.")

    tab1, tab2, tab3, tab4 = st.tabs([
        "1. Điều độ Cầu Bến (JIT)",
        "2. Theo dõi Hành trình & Sai số",
        "3. Giám sát Dữ liệu & Cảnh báo",
        "4. Phân tích Đội tàu & Lưu lượng",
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
        )

    with tab2:
        render_tab2_pipeline(
            df_active=df_active,
            df_pred=df_pred,
            selected_idx=int(selected_idx),
            bundle=bundle,
            tech_mode=tech_mode,
        )

    with tab3:
        render_tab3_monitoring(
            df_active=df_active,
            df_pred=df_pred,
            tech_mode=tech_mode,
        )

    with tab4:
        render_tab4_eda_results(df_active, tech_mode=tech_mode)


if __name__ == "__main__":
    main()
