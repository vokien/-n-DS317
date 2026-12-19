# -*- coding: utf-8 -*-
"""Tao Workbook Excel 5 sheet ROI 3-Seed chuan 5 khoang roi & tich hop M7+ Exp_Berth_Cost_USD.

Toan bo o tinh toan la cong thuc Excel dong (doi o Assumptions_Inputs!B4 tu cap nhat 5 sheet).
Xuat dong bo toi:
1. Thanh_Vien_06_LeSyLiem/roi_model/Maritime_Logistics_ROI_Model_3Seeds.xlsx
2. Thanh_Vien_06_LeSyLiem/roi_model/Maritime_Logistics_ROI_Model.xlsx
3. 05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx
4. DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx
"""
from __future__ import annotations

import pathlib
import shutil
import openpyxl
import pandas as pd
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

REPO = pathlib.Path(__file__).resolve().parents[3]
MOD09 = REPO / "05_Output_Cac_Notebook" / "09_Notebook_Tach_Le_Tung_Module"
COMB10 = REPO / "05_Output_Cac_Notebook" / "10_Ket_Hop_Module_Va_Lam_Giau_3Seeds"
SUP11 = REPO / "05_Output_Cac_Notebook" / "11_Phan_Tich_Bo_Sung_3Seeds"
BENCH5 = SUP11 / "benchmark_5horizons"

DEST_TV06_3S = pathlib.Path(__file__).resolve().parent / "Maritime_Logistics_ROI_Model_3Seeds.xlsx"
DEST_TV06_COMPAT = pathlib.Path(__file__).resolve().parent / "Maritime_Logistics_ROI_Model.xlsx"
DEST_SUP11 = SUP11 / "Maritime_Logistics_ROI_Model_3Seeds.xlsx"
DEST_RESULTS = (
    REPO
    / "DS317_R11_Nhom03_HoSoNopDoAn"
    / "06_Results"
    / "Engine_v2_1_3Seeds"
    / "11_Phan_Tich_Bo_Sung_3Seeds"
    / "Maritime_Logistics_ROI_Model_3Seeds.xlsx"
)


def build_roi_workbook() -> None:
    b0 = pd.read_csv(MOD09 / "00_Baseline/results/baseline_v2_master_summary_mean_std.csv").set_index("Model")
    m6 = pd.read_csv(MOD09 / "M6_Mat_Mat_Bat_Doi_Xung/results/m6_v2_master_summary_mean_std.csv")
    m7 = pd.read_csv(MOD09 / "M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_master_summary_mean_std.csv")
    m7_cl = pd.read_csv(MOD09 / "M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_clusters_mean_std.csv")
    comb = pd.read_csv(COMB10 / "Ket_Hop_Module_3Seeds/results/combined_3seed_mean_std.csv")
    b5 = pd.read_csv(BENCH5 / "benchmark_5horizons_mean_std.csv")
    m7p = pd.read_csv(BENCH5 / "m7_plus_summary_12strata.csv")

    # Ty trong tau dau Is_Tanker=1 (3 Seeds x 3 Folds)
    cl_all = m7_cl[(m7_cl["Variant"] == "M7_Adaptive") & (m7_cl["Level"] == "Cluster") & (m7_cl["Horizon"] == "All")]
    n_t1 = cl_all[cl_all["Is_Tanker"] == 1].groupby("Stage")["N_mean"].mean().sum()
    n_t0 = cl_all[cl_all["Is_Tanker"] == 0].groupby("Stage")["N_mean"].mean().sum()
    tanker_share = float(n_t1 / (n_t1 + n_t0))

    # Ty trong 5 khoang roi chinh thuc tu benchmark_5horizons_mean_std.csv (B0 XGBoost, 3 Seeds x 3 Folds)
    b5_b0x = b5[(b5["Variant"] == "B0") & (b5["Model"] == "XGBoost")].set_index("Horizon")
    b5_c3x = b5[(b5["Variant"] == "C3_Full_Log1p") & (b5["Model"] == "XGBoost")].set_index("Horizon")
    b5_c2x = b5[(b5["Variant"] == "C2_Plus_M4_M8") & (b5["Model"] == "XGBoost")].set_index("Horizon")

    h1_sh = float(b5_b0x.loc["H1_LE_24h", "Share_pct_mean"] / 100.0)
    h2a_sh = float(b5_b0x.loc["H2a_24_48h", "Share_pct_mean"] / 100.0)
    h2b_sh = float(b5_b0x.loc["H2b_48_72h", "Share_pct_mean"] / 100.0)
    h3_sh = float(b5_b0x.loc["H3_72_168h", "Share_pct_mean"] / 100.0)
    # Dam bao tong 5 khoang roi = 1.0 chinh xac do lam tron float
    h4_sh = 1.0 - (h1_sh + h2a_sh + h2b_sh + h3_sh)

    # Trung binh 7 mo hinh M7+ (E0_M7_Adaptive vs E4_Asym_Norm_0.030_0.070)
    m7p_mean = m7p.groupby(["Variant", "Stratum"]).mean(numeric_only=True)
    # CatBoost M7_Intervals tai LE_168h tu benchmark_5horizons_mean_std.csv (dong nhat pham vi & nguon cho don bay 3)
    b5_cb_m7_le168 = b5[(b5["Experiment"] == "M7_Intervals") & (b5["Model"] == "CatBoost") & (b5["Horizon"] == "LE_168h")].set_index("Variant")

    wb = openpyxl.Workbook()
    f_navy = PatternFill("solid", fgColor="1B365D")
    f_sec = PatternFill("solid", fgColor="D9E1F2")
    f_inp = PatternFill("solid", fgColor="FFF2CC")
    f_tot = PatternFill("solid", fgColor="E2EFDA")
    f_warn = PatternFill("solid", fgColor="FCE4D6")
    thin = Side(border_style="thin", color="BFBFBF")
    dbl = Side(border_style="double", color="1B365D")
    b_cell = Border(left=thin, right=thin, top=thin, bottom=thin)
    b_tot = Border(left=thin, right=thin, top=thin, bottom=dbl)

    ft_title = Font(name="Calibri", size=14, bold=True, color="1B365D")
    ft_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    ft_sec = Font(name="Calibri", size=11, bold=True, color="1B365D")
    ft_inp = Font(name="Calibri", size=10, bold=True, color="0000FF")
    ft_frm = Font(name="Calibri", size=10, bold=False, color="000000")
    ft_frm_b = Font(name="Calibri", size=10, bold=True, color="000000")
    ft_lnk = Font(name="Calibri", size=10, bold=False, color="008000")

    def style_hdr(ws, row_idx: int, max_col: int) -> None:
        for c in range(1, max_col + 1):
            cell = ws.cell(row_idx, c)
            cell.fill = f_navy
            cell.font = ft_hdr
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = b_cell

    # =========================================================================
    # SHEET 1: Assumptions_Inputs
    # =========================================================================
    ws1 = wb.active
    ws1.title = "Assumptions_Inputs"
    ws1["A1"] = "THAM SỐ KINH TẾ & KỊCH BẢN VẬN HÀNH CẢNG (ENGINE V2.1 - 3 SEEDS - 5 KHOẢNG RỜI)"
    ws1["A1"].font = ft_title
    ws1["A2"] = "Chữ XANH = Tham số đầu vào | Chữ ĐEN = Công thức động | Chữ XANH LÁ = Liên kết sheet | Đổi B4 để cập nhật cả 5 sheet."
    ws1["A4"] = "Active Scenario (Kịch bản kích hoạt):"
    ws1["A4"].font = ft_frm_b
    ws1["B4"] = "Base"
    ws1["B4"].fill = f_inp
    ws1["B4"].font = ft_inp
    ws1["C4"] = "Nhập Conservative, Base hoặc Optimistic"

    ws1["A6"] = "1. THAM SỐ ĐẦU VÀO NGHIỆP VỤ & TỶ TRỌNG 5 KHOẢNG RỜI (3 SEEDS)"
    ws1["A6"].font = ft_sec
    hdr1 = ["Tham số nghiệp vụ", "Đơn vị", "Conservative", "Base", "Optimistic", "Active Value", "Nguồn & Ghi chú"]
    for c, h in enumerate(hdr1, 1):
        ws1.cell(7, c, h)
    style_hdr(ws1, 7, 7)

    # Rows 8..25
    params = [
        ("Đơn giá nhân công cảng ILWU", "USD/giờ-công", 45.0, 56.85, 68.0, "ILWU-PMA West Coast benchmark", "$#,##0.00"),
        ("Quy mô tổ đội cẩu bờ STS", "Người/lượt", 8, 12, 16, "Định mức tổ đội bốc dỡ (12 người = 682.20 USD/h; ca tối thiểu 4h = 2,728.80 USD/tổ/ca)", "#,##0"),
        ("Tỷ lệ thu hồi thời gian chờ nhân công", "%", 0.15, 0.25, 0.35, "Hệ số chuyển hóa giờ MAE -> giờ công tiết kiệm", "0.0%"),
        ("Chi phí lưu tàu Cargo & Container", "USD/ngày", 15800.0, 22500.0, 35000.0, "Khung quy chuẩn nhóm DS317 (15,800 - 35,000 USD/ngày)", "$#,##0"),
        ("Chi phí lưu tàu Tanker / VLCC", "USD/ngày", 35000.0, 55000.0, 90500.0, "Khung quy chuẩn nhóm DS317 (tới 90,500 USD/ngày)", "$#,##0"),
        ("Tỷ trọng tàu dầu Is_Tanker=1 (3-seed)", "%", tanker_share, tanker_share, tanker_share, "Tính từ m7_v2_clusters_mean_std.csv", "0.00%"),
        ("Quy mô lượt tàu cập cảng mẫu / năm", "Lượt/năm", 1800, 2400, 3200, "Cảng trung bình (~200 lượt/tháng)", "#,##0"),
        ("Tỷ trọng H1_LE_24h [0,24]h trong All", "%", h1_sh, h1_sh, h1_sh, "Cận cảng - Ước tính kịch bản dùng tỷ trọng bản ghi (Share_pct_mean) đại diện tỷ trọng lượt tàu", "0.00%"),
        ("Tỷ trọng H2a_24_48h (24,48]h trong All", "%", h2a_sh, h2a_sh, h2a_sh, "Trung hạn gần - Ước tính kịch bản dùng tỷ trọng bản ghi (Share_pct_mean) đại diện lượt tàu", "0.00%"),
        ("Tỷ trọng H2b_48_72h (48,72]h trong All", "%", h2b_sh, h2b_sh, h2b_sh, "Trung hạn xa - Ước tính kịch bản dùng tỷ trọng bản ghi (Share_pct_mean) đại diện lượt tàu", "0.00%"),
        ("Tỷ trọng H3_72_168h (72,168]h trong All", "%", h3_sh, h3_sh, h3_sh, "Ngoài khơi 3-7 ngày - Ước tính kịch bản dùng tỷ trọng bản ghi (Share_pct_mean) đại diện lượt tàu", "0.00%"),
        ("Tỷ trọng H4_GT_168h >168h trong All", "%", h4_sh, h4_sh, h4_sh, "Viễn dương - Ước tính kịch bản dùng tỷ trọng bản ghi (Share_pct_mean) đại diện lượt tàu", "0.00%"),
        ("Chi phí hoa tiêu & tàu lai chờ (H1 <=24h)", "USD/giờ", 450.0, 650.0, 900.0, "Chi phí chờ đội hoa tiêu + 2 tàu lai", "$#,##0"),
        ("Chi phí sự cố dự báo sớm (Underpred)", "USD/sự cố", 900.0, 1450.0, 2200.0, "Chi phí chờ việc ILWU (682.20 USD/h) & cầu bến khi dự báo sớm (y_hat < y, tàu đến muộn hơn dự báo)", "$#,##0"),
        ("Chi phí đệm chờ khi dự báo trễ (Overpred)", "USD/sự cố", 350.0, 550.0, 800.0, "Chi phí neo chờ tàu / cơ hội cầu bến khi dự báo muộn (y_hat > y, tàu đến sớm hơn dự báo)", "$#,##0"),
        ("Giá trị thu hẹp 1 giờ biên tin cậy M7 (MPIW)", "USD/giờ", 3.5, 6.0, 9.5, "Tiết kiệm đệm lập lịch cầu bến khi M7 thu hẹp PI90", "$#,##0.00"),
        ("Tỷ lệ chuyển hóa giảm MAE H3 -> demurrage", "%", 0.06, 0.10, 0.15, "Tiết kiệm nhiên liệu / slow-steaming ở H3 (72,168]h", "0.0%"),
        ("Chi phí triển khai & vận hành MLOps / năm", "USD/năm", 180000.0, 150000.0, 120000.0, "Hạ tầng Kaggle/Cloud, RTMA & tái huấn luyện", "$#,##0"),
    ]
    for i, (name, unit, c_v, b_v, o_v, note, nfmt) in enumerate(params, 8):
        ws1.cell(i, 1, name).border = b_cell
        ws1.cell(i, 2, unit).border = b_cell
        for col_i, val in [(3, c_v), (4, b_v), (5, o_v)]:
            cell = ws1.cell(i, col_i, val)
            cell.font = ft_inp
            cell.number_format = nfmt
            cell.border = b_cell
        act = ws1.cell(i, 6, f'=IF($B$4="Conservative",C{i},IF($B$4="Optimistic",E{i},D{i}))')
        act.font = ft_frm_b
        act.fill = f_inp
        act.number_format = nfmt
        act.border = b_cell
        ws1.cell(i, 7, note).border = b_cell

    # Derived section (Rows 28..33)
    ws1["A26"] = "2. ĐƠN GIÁ QUY ĐỔI & KIỂM TRA TỶ TRỌNG TỰ ĐỘNG (DERIVED RATES)"
    ws1["A26"].font = ft_sec
    for c, h in enumerate(["Chỉ số quy đổi", "Đơn vị", "Conservative", "Base", "Optimistic", "Active Value", "Công thức"], 1):
        ws1.cell(27, c, h)
    style_hdr(ws1, 27, 7)
    derived = [
        ("Tổng tỷ trọng cửa sổ tác nghiệp LE_168h", "%", "=SUM(C15:C18)", "0.00%", "H1 + H2a + H2b + H3"),
        ("Kiểm tra tổng 5 khoảng rời (H1..H4)", "%", "=SUM(C15:C19)", "0.00%", "Bắt buộc bằng 100.00%"),
        ("Đơn giá lưu tàu bình quân gia quyền", "USD/ngày", "=C11*(1-C13)+C12*C13", "$#,##0.00", "Cargo*(1-Tanker)+Tanker*Share"),
        ("Đơn giá lưu tàu bình quân theo giờ", "USD/giờ", "=C30/24", "$#,##0.00", "Row30 / 24"),
        ("Chi phí tổ đội ILWU 1 giờ", "USD/giờ", "=C8*C9", "$#,##0.00", "Wage * Gang_Size"),
        ("Chi phí ILWU thu hồi mỗi giờ giảm MAE", "USD/giờ MAE", "=C32*C10", "$#,##0.00", "Gang_Hr * Utilization"),
    ]
    for idx, (nm, un, c_f, nfmt, note) in enumerate(derived, 28):
        ws1.cell(idx, 1, nm).border = b_cell
        ws1.cell(idx, 2, un).border = b_cell
        for ci, col_let in [(3, "C"), (4, "D"), (5, "E"), (6, "F")]:
            formula = c_f.replace("C", col_let)
            cell = ws1.cell(idx, ci, formula)
            cell.font = ft_frm_b if ci == 6 else ft_frm
            cell.number_format = nfmt
            cell.border = b_cell
        ws1.cell(idx, 7, note).border = b_cell

    # =========================================================================
    # SHEET 2: Model_Comparison_3Seeds
    # =========================================================================
    ws2 = wb.create_sheet("Model_Comparison_3Seeds")
    ws2["A1"] = "ĐỐI SÁNH THỰC NGHIỆM CHUẨN 3 SEEDS (SEEDS = [42, 100, 999]) - 5 KHOẢNG RỜI & M7+"
    ws2["A1"].font = ft_title

    ws2["A3"] = "1. BẢNG ĐỐI CHUẨN CÁC MÔ HÌNH ĐẠI DIỆN (TRUNG BÌNH 3 SEEDS x 3 FOLDS, TỪ 09_/10_)"
    ws2["A3"].font = ft_sec
    h2 = ["Nhóm / Hệ thống", "Biến thể", "Mô hình", "MAE All (h)", "MAE LE_168h (h)", "LE_168h R2", "Underpred All (%)", "PICP All (%)", "MPIW All (h)", "AsymCost All"]
    for c, h in enumerate(h2, 1):
        ws2.cell(4, c, h)
    style_hdr(ws2, 4, len(h2))

    def get_r(df: pd.DataFrame, var: str, mod: str) -> pd.Series:
        return df[(df["Variant"] == var) & (df["Model"] == mod)].iloc[0]

    comp_rows = [
        ("Baseline B0", "00_baseline_b0", "XGBoost", b0.loc["XGBoost"]),
        ("Baseline B0", "00_baseline_b0", "CatBoost", b0.loc["CatBoost"]),
        ("Baseline B0", "00_baseline_b0", "LightGBM", b0.loc["LightGBM"]),
        ("M6 AsymLoss", "V0c_a0.0", "CatBoost", get_r(m6, "V0c_a0.0", "CatBoost")),
        ("M6 AsymLoss", "V3_a2.5", "CatBoost", get_r(m6, "V3_a2.5", "CatBoost")),
        ("M6 AsymLoss", "V0c_a0.0", "LightGBM", get_r(m6, "V0c_a0.0", "LightGBM")),
        ("M6 AsymLoss", "V3_a2.5", "LightGBM", get_r(m6, "V3_a2.5", "LightGBM")),
        ("M7 Conformal", "M7_Global", "CatBoost", get_r(m7, "M7_Global", "CatBoost")),
        ("M7 Conformal", "M7_Adaptive", "CatBoost", get_r(m7, "M7_Adaptive", "CatBoost")),
        ("Combined C2", "C2_Plus_M4_M8", "CatBoost", get_r(comb, "C2_Plus_M4_M8", "CatBoost")),
        ("Combined C3", "C3_Full_Log1p", "XGBoost", get_r(comb, "C3_Full_Log1p", "XGBoost")),
        ("Combined C3", "C3_Full_Log1p", "CatBoost", get_r(comb, "C3_Full_Log1p", "CatBoost")),
    ]
    for r_i, (grp, var, mod, r) in enumerate(comp_rows, 5):
        vals = [
            grp,
            var,
            mod,
            float(r["MAE_hours_mean"]),
            float(r["LE168_MAE_hours_mean"]),
            float(r["LE168_R2_mean"]),
            float(r["Underprediction_pct_mean"]) / 100.0,
            float(r["PICP_90_pct_mean"]) / 100.0,
            float(r["MPIW_hours_mean"]),
            float(r["AsymCost_w2_5_mean"]),
        ]
        fmts = ["@", "@", "@", "0.0000", "0.0000", "0.0000", "0.00%", "0.00%", "#,##0.00", "#,##0.00"]
        for ci, (v, nf) in enumerate(zip(vals, fmts), 1):
            cell = ws2.cell(r_i, ci, v)
            cell.font = ft_inp if ci >= 4 else ft_frm
            cell.number_format = nf
            cell.border = b_cell

    ws2.cell(17, 1, "Trung bình các cấu hình").font = ft_frm_b
    for ci, col_let in [(4, "D"), (5, "E"), (6, "F"), (7, "G"), (8, "H"), (9, "I"), (10, "J")]:
        c = ws2.cell(17, ci, f"=AVERAGE({col_let}5:{col_let}16)")
        c.font = ft_frm_b
        c.fill = f_tot
        c.border = b_tot
        c.number_format = ws2.cell(5, ci).number_format

    # Table 2 (Rows 19..25): 5 Khoang roi B0 vs C3 vs C2
    ws2["A19"] = "2. PHÂN RÃ 5 KHOẢNG RỜI CHUẨN 3 SEEDS (XGBOOST: B0 VS C3_FULL_LOG1P VS C2_PLUS_M4_M8, TỪ BENCHMARK_5HORIZONS)"
    ws2["A19"].font = ft_sec
    h2b = [
        "Khoảng thời gian",
        "B0 XGBoost MAE (h)",
        "C3_Full_Log1p XGBoost MAE (h)",
        "Giảm MAE B0->C3 (h)",
        "Cải thiện C3 (%)",
        "B0 Within_3h (%)",
        "C3 Within_3h (%)",
        "C2_Plus_M4_M8 XGBoost MAE (h)",
    ]
    for c, h in enumerate(h2b, 1):
        ws2.cell(20, c, h)
    style_hdr(ws2, 20, len(h2b))

    horizons_5 = ["H1_LE_24h", "H2a_24_48h", "H2b_48_72h", "H3_72_168h", "H4_GT_168h"]
    for idx, hname in enumerate(horizons_5, 21):
        ws2.cell(idx, 1, hname).border = b_cell
        ws2.cell(idx, 2, float(b5_b0x.loc[hname, "MAE_hours_mean"])).number_format = "0.0000"
        ws2.cell(idx, 2).font = ft_inp
        ws2.cell(idx, 2).border = b_cell
        ws2.cell(idx, 3, float(b5_c3x.loc[hname, "MAE_hours_mean"])).number_format = "0.0000"
        ws2.cell(idx, 3).font = ft_inp
        ws2.cell(idx, 3).border = b_cell
        ws2.cell(idx, 4, f"=B{idx}-C{idx}").number_format = "0.0000"
        ws2.cell(idx, 4).font = ft_frm_b
        ws2.cell(idx, 4).border = b_cell
        ws2.cell(idx, 5, f"=IF(B{idx}=0,0,D{idx}/B{idx})").number_format = "0.00%"
        ws2.cell(idx, 5).border = b_cell
        ws2.cell(idx, 6, float(b5_b0x.loc[hname, "Within_3h_pct_mean"]) / 100.0).number_format = "0.00%"
        ws2.cell(idx, 6).font = ft_inp
        ws2.cell(idx, 6).border = b_cell
        ws2.cell(idx, 7, float(b5_c3x.loc[hname, "Within_3h_pct_mean"]) / 100.0).number_format = "0.00%"
        ws2.cell(idx, 7).font = ft_inp
        ws2.cell(idx, 7).border = b_cell
        ws2.cell(idx, 8, float(b5_c2x.loc[hname, "MAE_hours_mean"])).number_format = "0.0000"
        ws2.cell(idx, 8).font = ft_inp
        ws2.cell(idx, 8).border = b_cell

    # Table 3 (Rows 27..35): M7+ Safe Conformal 7-model mean (E0_M7_Adaptive vs E4_Asym_Norm_0.030_0.070)
    ws2["A27"] = "3. ĐỐI SÁNH M7+ SAFE CONFORMAL (TB 7 MÔ HÌNH): E0_M7_ADAPTIVE VS E4_ASYM_NORM_0.030_0.070"
    ws2["A27"].font = ft_sec
    h2c = [
        "Khoảng / Tầng đánh giá",
        "E0_Adapt PICP (%)",
        "E0_Adapt MPIW (h)",
        "E0_Adapt ExpCost (USD)",
        "E4_Norm PICP (%)",
        "E4_Norm MPIW (h)",
        "E4_Norm ExpCost (USD)",
        "Thu hẹp MPIW (h)",
        "Giảm ExpCost (USD)",
        "Giảm ExpCost (%)",
    ]
    for c, h in enumerate(h2c, 1):
        ws2.cell(28, c, h)
    style_hdr(ws2, 28, len(h2c))

    m7_strata = ["H1_LE_24h", "H2a_24_48h", "H2b_48_72h", "H3_72_168h", "LE_168h", "H4_GT_168h", "All"]
    for idx, st in enumerate(m7_strata, 29):
        e0 = m7p_mean.loc[("E0_M7_Adaptive", st)]
        e4 = m7p_mean.loc[("E4_Asym_Norm_0.030_0.070", st)]
        ws2.cell(idx, 1, st).border = b_cell
        vals_m7 = [
            (2, float(e0["PICP_pct_mean"]) / 100.0, "0.00%"),
            (3, float(e0["MPIW_hours_mean"]), "#,##0.00"),
            (4, float(e0["Exp_Berth_Cost_USD_mean"]), "$#,##0.00"),
            (5, float(e4["PICP_pct_mean"]) / 100.0, "0.00%"),
            (6, float(e4["MPIW_hours_mean"]), "#,##0.00"),
            (7, float(e4["Exp_Berth_Cost_USD_mean"]), "$#,##0.00"),
        ]
        for ci, val, nf in vals_m7:
            c = ws2.cell(idx, ci, val)
            c.font = ft_inp
            c.number_format = nf
            c.border = b_cell
        c8 = ws2.cell(idx, 8, f"=C{idx}-F{idx}")
        c8.number_format = "#,##0.00"
        c8.font = ft_frm_b
        c8.border = b_cell
        c9 = ws2.cell(idx, 9, f"=D{idx}-G{idx}")
        c9.number_format = "$#,##0.00"
        c9.font = ft_frm_b
        c9.border = b_cell
        c10 = ws2.cell(idx, 10, f"=IF(D{idx}=0,0,I{idx}/D{idx})")
        c10.number_format = "0.00%"
        c10.font = ft_frm_b
        c10.border = b_cell
        if st == "H4_GT_168h":
            ws2.cell(idx, 7).fill = f_warn
            c9.fill = f_warn

    # Table 4 (Rows 37..41): Unified LE_168h M7 CatBoost Global vs Adaptive from benchmark_5horizons_mean_std.csv
    ws2["A37"] = "4. ĐỐI SÁNH MPIW TẦNG LE_168H CHO ĐÒN BẨY M7 (CATBOOST, TỪ BENCHMARK_5HORIZONS_MEAN_STD.CSV)"
    ws2["A37"].font = ft_sec
    h2d = ["Biến thể", "Mô hình", "Phạm vi", "PICP_90 LE_168h (%)", "MPIW LE_168h (h)"]
    for c, h in enumerate(h2d, 1):
        ws2.cell(38, c, h)
    style_hdr(ws2, 38, len(h2d))
    for r_i, v_name in [(39, "M7_Global"), (40, "M7_Adaptive")]:
        ws2.cell(r_i, 1, v_name).border = b_cell
        ws2.cell(r_i, 2, "CatBoost").border = b_cell
        ws2.cell(r_i, 3, "LE_168h").border = b_cell
        c_picp = ws2.cell(r_i, 4, float(b5_cb_m7_le168.loc[v_name, "PICP_90_pct_mean"]) / 100.0)
        c_picp.font = ft_inp
        c_picp.number_format = "0.00%"
        c_picp.border = b_cell
        c_mpiw = ws2.cell(r_i, 5, float(b5_cb_m7_le168.loc[v_name, "MPIW_hours_mean"]))
        c_mpiw.font = ft_inp
        c_mpiw.number_format = "#,##0.0000"
        c_mpiw.border = b_cell
    ws2.cell(41, 1, "Thu hẹp MPIW LE_168h (Global - Adaptive)").font = ft_frm_b
    ws2.cell(41, 1).border = b_tot
    ws2.cell(41, 2, "").border = b_tot
    ws2.cell(41, 3, "LE_168h").border = b_tot
    ws2.cell(41, 4, "").border = b_tot
    c_diff = ws2.cell(41, 5, "=E39-E40")
    c_diff.font = ft_frm_b
    c_diff.fill = f_tot
    c_diff.border = b_tot
    c_diff.number_format = "#,##0.0000"

    # =========================================================================
    # SHEET 3: ROI_Business_Value
    # =========================================================================
    ws3 = wb.create_sheet("ROI_Business_Value")
    ws3["A1"] = "QUY ĐỔI GIÁ TRỊ KINH TẾ & ROI HÀNG NĂM (ENGINE V2.1 - 3 SEEDS - 5 KHOẢNG RỜI)"
    ws3["A1"].font = ft_title
    ws3["A2"] = "Liên kết 100% bằng công thức động tới Assumptions_Inputs & Model_Comparison_3Seeds."

    ws3["A3"] = "1. MÔ HÌNH ROI CHÍNH THEO 5 KHOẢNG RỜI + M6 + M7_ADAPTIVE"
    ws3["A3"].font = ft_sec
    h3 = ["Đòn bẩy giá trị (Value Lever)", "Phạm vi 5 khoảng rời", "Chênh lệch kỹ thuật", "Số lượt hưởng lợi/năm", "Đơn giá quy đổi", "Giá trị kinh tế gộp (USD/năm)"]
    for c, h in enumerate(h3, 1):
        ws3.cell(4, c, h)
    style_hdr(ws3, 4, len(h3))

    levers = [
        (
            "1a. C3 XGBoost: Giảm chờ nhân công ILWU (H1 <=24h)",
            "H1_LE_24h [0,24]h",
            "=Model_Comparison_3Seeds!D21",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15",
            "=Assumptions_Inputs!F33",
            "=C5*D5*E5",
            "0.0000",
        ),
        (
            "1b. C3 XGBoost: Giảm chờ hoa tiêu/tàu lai (H1 <=24h)",
            "H1_LE_24h [0,24]h",
            "=Model_Comparison_3Seeds!D21",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15",
            "=Assumptions_Inputs!F20*0.15",
            "=C6*D6*E6",
            "0.0000",
        ),
        (
            "1c. C3 XGBoost: Tối ưu khóa ca trực STS (H2a 24-48h)",
            "H2a_24_48h (24,48]h",
            "=Model_Comparison_3Seeds!D22",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F16",
            "=Assumptions_Inputs!F33",
            "=C7*D7*E7",
            "0.0000",
        ),
        (
            "1d. C3 XGBoost: Điều phối cầu bến & bãi (H2b 48-72h)",
            "H2b_48_72h (48,72]h",
            "=Model_Comparison_3Seeds!D23",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F17",
            "=Assumptions_Inputs!F33*0.5",
            "=C8*D8*E8",
            "0.0000",
        ),
        (
            "1e. C3 XGBoost: Slow-steaming giảm demurrage (H3 72-168h)",
            "H3_72_168h (72,168]h",
            "=Model_Comparison_3Seeds!D24",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F18",
            "=Assumptions_Inputs!F31*Assumptions_Inputs!F24",
            "=C9*D9*E9",
            "0.0000",
        ),
        (
            "1f. C2_Plus_M4_M8 XGBoost: Lập lịch viễn dương (H4 >168h)",
            "H4_GT_168h >168h",
            "=MAX(0,Model_Comparison_3Seeds!B25-Model_Comparison_3Seeds!H25)",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F19",
            "=Assumptions_Inputs!F31*0.03",
            "=C10*D10*E10",
            "0.0000",
        ),
        (
            "2. M6 V3_a2.5 CatBoost: Giảm rủi ro trễ cầu (Net Underpred)",
            "Toàn tập (All)",
            "=Model_Comparison_3Seeds!G8-Model_Comparison_3Seeds!G9",
            "=Assumptions_Inputs!F14",
            "=Assumptions_Inputs!F21-Assumptions_Inputs!F22",
            "=C11*D11*E11",
            "0.00%",
        ),
        (
            "3. M7_Adaptive CatBoost: Thu hẹp đệm tin cậy PI90 (MPIW)",
            "Cửa sổ LE_168h",
            "=Model_Comparison_3Seeds!E41",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F28",
            "=Assumptions_Inputs!F23",
            "=C12*D12*E12",
            "#,##0.0000",
        ),
    ]
    for ri, (nm, scope, dfrm, nfrm, rfrm, vfrm, cfmt) in enumerate(levers, 5):
        ws3.cell(ri, 1, nm).border = b_cell
        ws3.cell(ri, 2, scope).border = b_cell
        c3 = ws3.cell(ri, 3, dfrm)
        c3.font = ft_lnk
        c3.number_format = cfmt
        c3.border = b_cell
        c4 = ws3.cell(ri, 4, nfrm)
        c4.font = ft_lnk
        c4.number_format = "#,##0"
        c4.border = b_cell
        c5 = ws3.cell(ri, 5, rfrm)
        c5.font = ft_lnk
        c5.number_format = "$#,##0.00"
        c5.border = b_cell
        c6 = ws3.cell(ri, 6, vfrm)
        c6.font = ft_frm_b
        c6.number_format = "$#,##0"
        c6.border = b_cell

    summary_rows = [
        ("TỔNG GIÁ TRỊ KINH TẾ GỘP / NĂM (Gross Benefit)", "=SUM(F5:F12)", "$#,##0", f_tot, b_cell),
        ("CHI PHÍ TRIỂN KHAI & VẬN HÀNH MLOPS / NĂM", "=Assumptions_Inputs!F25", "$#,##0", None, b_cell),
        ("LỢI ÍCH RÒNG HÀNG NĂM (Net Benefit)", "=F13-F14", "$#,##0", f_tot, b_tot),
        ("TỶ SUẤT HOÀN VỐN ROI (%)", "=IF(F14=0,0,F15/F14)", "0.00%", None, b_cell),
        ("THỜI GIAN HOÀN VỐN (Tháng)", "=IF(F13=0,0,12*F14/F13)", "0.00", None, b_cell),
    ]
    for ri, (lbl, frm, nf, fill_s, brd) in enumerate(summary_rows, 13):
        ws3.cell(ri, 1, lbl).font = ft_frm_b
        ws3.cell(ri, 1).border = brd
        for ci in range(2, 6):
            ws3.cell(ri, ci).border = brd
        cell = ws3.cell(ri, 6, frm)
        cell.font = ft_frm_b
        cell.number_format = nf
        cell.border = brd
        if fill_s:
            cell.fill = fill_s
            ws3.cell(ri, 1).fill = fill_s

    chart = BarChart()
    chart.title = "Đóng góp Giá trị Kinh tế theo Đòn bẩy 5 Khoảng Rời (USD/năm)"
    chart.y_axis.title = "USD / năm"
    data_ref = Reference(ws3, min_col=6, min_row=4, max_row=12)
    cats_ref = Reference(ws3, min_col=1, min_row=5, max_row=12)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.legend = None
    chart.height = 10
    chart.width = 20
    ws3.add_chart(chart, "A19")

    # Part 2 on Sheet 3 (Rows 38..46): M7+ Exp_Berth_Cost_USD by 5 disjoint horizons
    ws3["A38"] = "2. HIỆU QUẢ KINH TẾ BỔ SUNG TỪ M7+ SAFE CONFORMAL (CHỈ SỐ EXP_BERTH_COST_USD, E4_ASYM_NORM VS E0_ADAPTIVE)"
    ws3["A38"].font = ft_sec
    h3b = [
        "Khoảng / Chế độ vận hành",
        "E0_Adaptive ExpCost (USD/chuyến)",
        "E4_Asym_Norm ExpCost (USD/chuyến)",
        "Giảm ExpCost / chuyến (USD)",
        "Giảm ExpCost (%)",
        "Khuyến nghị kích hoạt M7+",
    ]
    for c, h in enumerate(h3b, 1):
        ws3.cell(39, c, h)
    style_hdr(ws3, 39, len(h3b))
    m7_roi_map = [
        ("H1_LE_24h [0,24]h", 29, "Bật E4_Asym_Norm (giảm 82.73% chi phí kỳ vọng)"),
        ("H2a_24_48h (24,48]h", 30, "Bật E4_Asym_Norm (giảm 72.65% chi phí kỳ vọng)"),
        ("H2b_48_72h (48,72]h", 31, "Bật E4_Asym_Norm (giảm 62.19% chi phí kỳ vọng)"),
        ("H3_72_168h (72,168]h", 32, "Bật E4_Asym_Norm (giảm 38.29% chi phí kỳ vọng)"),
        ("LE_168h (Cửa sổ <=168h)", 33, "Bật mặc định trên toàn cửa sổ tác nghiệp <=168h"),
        ("H4_GT_168h (>168h)", 34, "KHÔNG bật E4_Asym_Norm (giữ E0_Adaptive để tránh tăng ExpCost)"),
    ]
    for idx, (lbl, src_r, note) in enumerate(m7_roi_map, 40):
        ws3.cell(idx, 1, lbl).border = b_cell
        c2 = ws3.cell(idx, 2, f"=Model_Comparison_3Seeds!D{src_r}")
        c2.font = ft_lnk
        c2.number_format = "$#,##0.00"
        c2.border = b_cell
        c3 = ws3.cell(idx, 3, f"=Model_Comparison_3Seeds!G{src_r}")
        c3.font = ft_lnk
        c3.number_format = "$#,##0.00"
        c3.border = b_cell
        c4 = ws3.cell(idx, 4, f"=Model_Comparison_3Seeds!I{src_r}")
        c4.font = ft_lnk
        c4.number_format = "$#,##0.00"
        c4.border = b_cell
        c5 = ws3.cell(idx, 5, f"=Model_Comparison_3Seeds!J{src_r}")
        c5.font = ft_lnk
        c5.number_format = "0.00%"
        c5.border = b_cell
        c6 = ws3.cell(idx, 6, note)
        c6.border = b_cell
        if src_r == 34:
            c4.fill = f_warn
            c6.fill = f_warn

    # =========================================================================
    # SHEET 4: Sensitivity_Analysis
    # =========================================================================
    ws4 = wb.create_sheet("Sensitivity_Analysis")
    ws4["A1"] = "PHÂN TÍCH ĐỘ NHẠY ROI THEO QUY MÔ CẢNG (LƯỢT/NĂM) VÀ KỊCH BẢN (5 KHOẢNG RỜI)"
    ws4["A1"].font = ft_title
    ws4["A2"] = "Mọi ô đều tính bằng công thức tham chiếu trực tiếp sang ROI_Business_Value & Assumptions_Inputs."

    h4 = ["Quy mô lượt tàu / năm", "Gross Benefit (Base)", "MLOps Cost / năm", "Net Benefit (Base)", "ROI Base (%)", "Payback (Tháng)", "Net Conservative (-35% Gross)", "Net Optimistic (+35% Gross)"]
    for c, h in enumerate(h4, 1):
        ws4.cell(4, c, h)
    style_hdr(ws4, 4, len(h4))
    scales = [1200, 1800, 2400, 3200, 4000]
    for idx, sc in enumerate(scales, 5):
        ws4.cell(idx, 1, sc).number_format = "#,##0"
        ws4.cell(idx, 1).font = ft_inp
        ws4.cell(idx, 1).border = b_cell
        ws4.cell(idx, 2, f"=ROI_Business_Value!$F$13*(A{idx}/Assumptions_Inputs!$F$14)").number_format = "$#,##0"
        ws4.cell(idx, 2).font = ft_lnk
        ws4.cell(idx, 2).border = b_cell
        ws4.cell(idx, 3, "=Assumptions_Inputs!$F$25").number_format = "$#,##0"
        ws4.cell(idx, 3).font = ft_lnk
        ws4.cell(idx, 3).border = b_cell
        ws4.cell(idx, 4, f"=B{idx}-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 4).font = ft_frm_b
        ws4.cell(idx, 4).border = b_cell
        ws4.cell(idx, 5, f"=IF(C{idx}=0,0,D{idx}/C{idx})").number_format = "0.00%"
        ws4.cell(idx, 5).font = ft_frm_b
        ws4.cell(idx, 5).border = b_cell
        ws4.cell(idx, 6, f"=IF(B{idx}=0,0,12*C{idx}/B{idx})").number_format = "0.00"
        ws4.cell(idx, 6).border = b_cell
        ws4.cell(idx, 7, f"=B{idx}*0.65-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 7).border = b_cell
        ws4.cell(idx, 8, f"=B{idx}*1.35-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 8).border = b_cell

    # =========================================================================
    # SHEET 5: Data_Provenance_Notes
    # =========================================================================
    ws5 = wb.create_sheet("Data_Provenance_Notes")
    ws5["A1"] = "NGUỒN GỐC SỐ LIỆU & QUY CHUẨN TÁI LẬP 3 SEEDS - 5 KHOẢNG RỜI (ENGINE V2.1)"
    ws5["A1"].font = ft_title
    notes = [
        ("Giao thức thực nghiệm", "Engine v2.1 (Zero Leakage): 3 Seeds [42, 100, 999] x 3 Expanding Folds, chia 80/10/10 theo trip_id."),
        ("Số lượng notebook & parity", "49/49 notebook xuất model 3-Seed hoàn tất, kiểm toán parity CPU/GPU 2,268 lượt."),
        ("Nguồn số liệu mô hình tổng", "05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/ & 10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/."),
        ("Nguồn phân tầng 5 khoảng rời", "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv."),
        ("Đòn bẩy M7_Adaptive (LE_168h)", "Đồng nhất phạm vi LE_168h từ benchmark_5horizons_mean_std.csv: CatBoost M7_Global (1,027.9834h) -> M7_Adaptive (925.3887h), thu hẹp 102.5947h."),
        ("Giả định tỷ trọng lượt tàu (Proxy)", "Mô hình ROI là ước tính theo kịch bản, sử dụng tỷ trọng bản ghi (Share_pct_mean theo 5 khoảng rời) làm đại diện ước lượng tỷ trọng số lượt tàu mỗi năm."),
        ("Nguồn kinh tế M7+ Conformal", "05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/m7_plus_summary_12strata.csv (Exp_Berth_Cost_USD)."),
        ("Ranh giới nguồn RTMA q1..q4", "Bảng 1 (09_/10_) dùng số liệu sau RTMA q1..q4; các đầu vào 5 khoảng rời và M7+ từ benchmark_5horizons/ là nguồn pre-RTMA 2026-12-10 (không trộn chéo với 09_/10_)."),
        ("Nguyên tắc không cộng dồn (No Double-Counting)", "Không cộng dồn Đòn bẩy 3 (M7_Adaptive CatBoost = 1,167,925.19 USD/năm trên LE_168h) với mức giảm M7+ E4_Asym_Norm Exp_Berth_Cost_USD."),
        ("Chuẩn mực đơn giá cảng biển", "ILWU-PMA Wage 56.85 USD/h (tổ 12 người = 682.20 USD/h), Cargo 15,800-35,000 USD/ngày, Tanker 35,000-90,500 USD/ngày."),
    ]
    for r_i, (k, v) in enumerate(notes, 3):
        ws5.cell(r_i, 1, k).font = ft_frm_b
        ws5.cell(r_i, 1).border = b_cell
        ws5.cell(r_i, 2, v).border = b_cell

    for ws in wb.worksheets:
        ws.views.sheetView[0].showGridLines = True
        for col in ws.columns:
            max_l = max((len(str(c.value or "")) for c in col if not str(c.value or "").startswith("=")), default=12)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_l + 4, 15), 52)

    for dest in [DEST_TV06_3S, DEST_TV06_COMPAT, DEST_SUP11, DEST_RESULTS]:
        dest.parent.mkdir(parents=True, exist_ok=True)
    wb.save(DEST_TV06_3S)
    for dest in [DEST_TV06_COMPAT, DEST_SUP11, DEST_RESULTS]:
        shutil.copy2(DEST_TV06_3S, dest)
    print(f"[OK] Built & synced 5-horizon + M7+ ROI workbook to 4 locations (primary: {DEST_TV06_3S.name})")


if __name__ == "__main__":
    build_roi_workbook()
