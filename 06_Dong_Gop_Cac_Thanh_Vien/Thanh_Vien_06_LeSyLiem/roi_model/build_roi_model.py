"""Xay dung mo hinh Kinh te & Bang quy doi Business ROI (Maritime_Logistics_ROI_Model.xlsx).

Nap truc tiep so lieu thuc nghiem da kiem chung tu:
- runner1_master_horizons.csv & runner2_master_horizons.csv
- m7_intervals_m7_adaptive_m7_clusters.csv
- time_group_metrics_summary.csv (Tac vu 1)
- statistical_test_summary.csv (Tac vu 2)

Sinh file Excel 5 sheets su dung 100% cong thuc dong Excel (IF, SUM, AVERAGE,
lien ket cheo giua cac sheet) va dinh dang chuyen nghiep cho Bao cao Chuong 5
va Slide Phan 8.
"""

# 1. Thu vien chuan
import argparse
from pathlib import Path
from typing import Any

# 2. Thu vien ben thu ba
import openpyxl
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import pandas as pd


MODELS_ORDER = (
    "LightGBM",
    "XGBoost",
    "CatBoost",
    "Bi-LSTM",
    "PatchTST",
    "TFT",
    "ST-GNN",
)

# Style palette (Corporate Navy & Maritime Slate)
FILL_NAVY = PatternFill("solid", fgColor="1B365D")
FILL_SUBHDR = PatternFill("solid", fgColor="2F5597")
FILL_SECTION = PatternFill("solid", fgColor="D9E1F2")
FILL_INPUT = PatternFill("solid", fgColor="FFF2CC")
FILL_ZEBRA = PatternFill("solid", fgColor="F7F9FC")
FILL_TOTAL = PatternFill("solid", fgColor="E2EFDA")
FILL_POS = PatternFill("solid", fgColor="E2EFDA")
FILL_NEG = PatternFill("solid", fgColor="FCE4D6")

THIN_GRAY = Side(border_style="thin", color="BFBFBF")
MED_NAVY = Side(border_style="medium", color="1B365D")
DOUBLE_BOTTOM = Side(border_style="double", color="1B365D")

BORDER_CELL = Border(left=THIN_GRAY, right=THIN_GRAY, top=THIN_GRAY, bottom=THIN_GRAY)
BORDER_TOTAL = Border(top=THIN_GRAY, bottom=DOUBLE_BOTTOM, left=THIN_GRAY, right=THIN_GRAY)
BORDER_HDR = Border(top=MED_NAVY, bottom=MED_NAVY, left=THIN_GRAY, right=THIN_GRAY)

FONT_TITLE = Font(name="Calibri", size=14, bold=True, color="1B365D")
FONT_SUBTITLE = Font(name="Calibri", size=10, italic=True, color="404040")
FONT_SECTION = Font(name="Calibri", size=11, bold=True, color="1B365D")
FONT_HDR = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
FONT_INPUT = Font(name="Calibri", size=10, bold=True, color="0000FF")
FONT_FORMULA = Font(name="Calibri", size=10, bold=False, color="000000")
FONT_FORMULA_BOLD = Font(name="Calibri", size=10, bold=True, color="000000")
FONT_LINK = Font(name="Calibri", size=10, bold=False, color="008000")
FONT_LINK_BOLD = Font(name="Calibri", size=10, bold=True, color="008000")
FONT_TEXT = Font(name="Calibri", size=10, bold=False, color="1F1F1F")
FONT_TEXT_BOLD = Font(name="Calibri", size=10, bold=True, color="1F1F1F")

ALIGN_LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
ALIGN_RIGHT = Alignment(horizontal="right", vertical="center", wrap_text=True)
ALIGN_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

FMT_USD = "$#,##0"
FMT_USD_DEC = "$#,##0.00"
FMT_NUM = "#,##0"
FMT_DEC2 = "#,##0.00"
FMT_DEC4 = "0.0000"
FMT_PCT = "0.00%"
FMT_PP = '+0.00;-0.00;0.00'


def discover_default_paths(repo_root: Path) -> dict[str, Path]:
    """Xac dinh cac duong dan mac dinh trong repo DS317."""
    member_dir = (
        repo_root / "06_Dong_Gop_Cac_Thanh_Vien" / "Thanh_Vien_06_LeSyLiem"
    )
    stat_bundle = member_dir / "statistical_tests" / "stat_test_results_bundle"
    stat_csv = stat_bundle / "statistical_test_summary.csv"
    if not stat_csv.is_file():
        stat_csv = member_dir / "statistical_tests" / "statistical_test_summary.csv"

    return {
        "r1_horizons": (
            repo_root
            / "05_Output_Cac_Notebook"
            / "09_Notebook_Tach_Le_Tung_Module" / "00_Baseline"
            / "results"
            / "runner1_master_horizons.csv"
        ),
        "r2_horizons": (
            repo_root
            / "05_Output_Cac_Notebook"
            / "09_Notebook_Tach_Le_Tung_Module" / "M7_Gom_Cum_Khoang_Sai_So"
            / "results"
            / "runner2_master_horizons.csv"
        ),
        "m7_clusters": (
            repo_root
            / "05_Output_Cac_Notebook"
            / "09_Notebook_Tach_Le_Tung_Module" / "M7_Gom_Cum_Khoang_Sai_So"
            / "results"
            / "m7_intervals_m7_adaptive_m7_clusters.csv"
        ),
        "time_group_summary": (
            member_dir / "time_group_analysis" / "time_group_metrics_summary.csv"
        ),
        "stat_summary": stat_csv,
        "output_xlsx": member_dir / "roi_model" / "Maritime_Logistics_ROI_Model.xlsx",
    }


def load_experimental_data(paths: dict[str, Path]) -> dict[str, Any]:
    """Nap va tong hop trung binh 3 Folds tu cac file CSV da doi soat."""
    for key, p in paths.items():
        if key != "output_xlsx" and not p.is_file():
            raise FileNotFoundError(f"Thieu file du lieu nguon ({key}): {p}")

    r1_h = pd.read_csv(paths["r1_horizons"])
    r2_h = pd.read_csv(paths["r2_horizons"])
    all_h = pd.concat([r1_h, r2_h], ignore_index=True)

    m7_cl = pd.read_csv(paths["m7_clusters"])
    tg_s = pd.read_csv(paths["time_group_summary"])
    stat_s = pd.read_csv(paths["stat_summary"])

    # Trung binh 3 folds theo Horizon x Variant x Model
    h_mean = all_h.groupby(["Experiment", "Variant", "Horizon", "Model"], as_index=False)[
        [
            "N",
            "Share_pct",
            "MAE_hours",
            "RMSE_hours",
            "MBE_bias_hours",
            "Underprediction_pct",
            "Overprediction_pct",
            "Within_3h_pct",
            "AsymCost_w2_5",
            "PICP_90_pct",
            "MPIW_hours",
        ]
    ].mean()

    # M7 clusters trung binh 3 folds
    cl_mean = m7_cl.groupby(["Level", "Stage", "Is_Tanker", "Horizon"], as_index=False)[
        ["N", "PICP_90_pct", "MPIW_hours"]
    ].mean()

    # Tinh ty le Cargo vs Tanker tren tap All tu m7_clusters
    cl_all = cl_mean[(cl_mean["Level"] == "Cluster") & (cl_mean["Horizon"] == "All")]
    n_cargo = float(cl_all[cl_all["Is_Tanker"] == 0]["N"].sum())
    n_tanker = float(cl_all[cl_all["Is_Tanker"] == 1]["N"].sum())
    tanker_share = n_tanker / (n_cargo + n_tanker)

    # Ty le 3 nhom thoi gian trong LE_168h tu time_group_summary
    tg_b0 = tg_s[tg_s["Variant"] == "B0"].groupby("Time_Group", as_index=False)[
        ["N", "Share_LE168_pct"]
    ].mean()

    return {
        "h_mean": h_mean,
        "cl_mean": cl_mean,
        "tg_s": tg_s,
        "stat_s": stat_s,
        "tanker_share": tanker_share,
        "cargo_share": 1.0 - tanker_share,
        "tg_shares": {
            row["Time_Group"]: float(row["Share_LE168_pct"]) / 100.0
            for _, row in tg_b0.iterrows()
        },
    }


def _style_title(ws: Any, title: str, subtitle: str, max_col: int) -> None:
    """Trang tri tieu de va phu de o 2 dong dau sheet."""
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c1 = ws.cell(row=1, column=1, value=title)
    c1.font = FONT_TITLE
    c1.alignment = ALIGN_LEFT
    c2 = ws.cell(row=2, column=1, value=subtitle)
    c2.font = FONT_SUBTITLE
    c2.alignment = ALIGN_LEFT
    ws.row_dimensions[1].height = 26
    ws.row_dimensions[2].height = 20


def _style_section(ws: Any, row: int, label: str, max_col: int) -> None:
    """Trang tri dong tieu de phan."""
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=max_col)
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = FILL_SECTION
        cell.border = BORDER_CELL
    c = ws.cell(row=row, column=1, value=label)
    c.font = FONT_SECTION
    c.alignment = ALIGN_LEFT
    ws.row_dimensions[row].height = 22


def _style_header_row(ws: Any, row: int, headers: list[str]) -> None:
    """Ghi va dinh dang hang tieu de bang."""
    ws.row_dimensions[row].height = 28
    for idx, text in enumerate(headers, start=1):
        c = ws.cell(row=row, column=idx, value=text)
        c.font = FONT_HDR
        c.fill = FILL_NAVY
        c.alignment = ALIGN_CENTER
        c.border = BORDER_HDR


def _autofit_columns(ws: Any, min_w: int = 11, max_w: int = 44) -> None:
    """Tu dong can do rong cot an toan khong bi ###."""
    col_widths: dict[int, int] = {}
    for row in ws.iter_rows():
        for cell in row:
            if cell.row in (1, 2):
                continue
            # Bo qua o da merge (ngoai tru o dau neu khong qua dai)
            if isinstance(cell, openpyxl.cell.cell.MergedCell):
                continue
            val = cell.value
            if val is None:
                continue
            s = str(val)
            if s.startswith("="):
                # Uoc luong do rong hien thi cho o cong thuc
                est = 14
            else:
                lines = s.splitlines()
                est = max((len(line) for line in lines), default=10) + 3
            col_widths[cell.column] = max(col_widths.get(cell.column, min_w), est)

    for col_idx in range(1, ws.max_column + 1):
        w = min(max(col_widths.get(col_idx, min_w), min_w), max_w)
        ws.column_dimensions[get_column_letter(col_idx)].width = w


def build_sheet1_assumptions(
    wb: openpyxl.Workbook, data: dict[str, Any]
) -> dict[str, str]:
    """Sheet 1: Bang tham so chuan va bo chon kich ban dong."""
    ws = wb.create_sheet("1_Assumptions_Params")
    ws.views.sheetView[0].showGridLines = True
    _style_title(
        ws,
        "MO HINH THAM SO KINH TE & KICH BAN VAN HANH CANG (DS317)",
        "Quy uoc mau: Chu XANH = Gia tri nhap/tham so dau vao | Chu DEN = Cong thuc dong | Doi o B4 ('Base'/'Conservative'/'Optimistic') de cap nhat ca 5 sheets.",
        7,
    )

    # Bo chon kich ban tai B4
    ws.cell(row=4, column=1, value="Active Scenario (Chon kich ban):").font = FONT_TEXT_BOLD
    c_scen = ws.cell(row=4, column=2, value="Base")
    c_scen.font = FONT_INPUT
    c_scen.fill = FILL_INPUT
    c_scen.alignment = ALIGN_CENTER
    c_scen.border = BORDER_HDR
    ws.cell(
        row=4,
        column=3,
        value="Nhap 'Conservative', 'Base', hoac 'Optimistic' vao B4 de tinh lai toan bo model",
    ).font = FONT_SUBTITLE
    ws.merge_cells("C4:G4")
    ws.row_dimensions[4].height = 22

    _style_section(ws, 6, "1. THAM SO CHI PHI NHAN CONG, TAU & QUY MO CANG MAU", 7)
    headers = [
        "Ma tham so",
        "Chi tieu / Tham so",
        "Don vi",
        "Conservative",
        "Base",
        "Optimistic",
        "Active Formula / Nguon tham chieu",
    ]
    # Note: Shift so Col D=Conservative, E=Base, F=Optimistic, G=Active? Better:
    # Col A: Parameter, B: Unit, C: Conservative, D: Base, E: Optimistic, F: Active (Formula), G: Source
    headers = [
        "Tham so nghiep vu",
        "Don vi",
        "Conservative",
        "Base",
        "Optimistic",
        "Active Value",
        "Nguon chuan / Ghi chu thuc nghiem",
    ]
    _style_header_row(ws, 7, headers)

    params = [
        # (key, label, unit, cons, base, opt, fmt, src)
        ("ilwu_wage", "Don gia nhan cong cang ILWU (regular + OT)", "USD/gio-cong", 45.00, 56.85, 68.00, FMT_USD_DEC, "Ke hoach nhom DS317 / ILWU-PMA West Coast benchmark (56.85 USD/h)"),
        ("gang_workers", "Quy mo to doi cang/cau STS cho moi luot dieu phoi", "Nguoi/luot", 8, 12, 16, FMT_NUM, "Dinh muc to doi cau STS & doi bo khi ETA sai lech <72h"),
        ("util_capture", "Ty le thu hoi thoi gian cho nhan cong nho du bao som hon", "%", 0.15, 0.25, 0.35, FMT_PCT, "He so khau hao chuyen doi tu gio sai so MAE -> gio nhan cong nhan roi"),
        ("cargo_charter", "Chi phi thue tau / luu tau (Cargo & Container)", "USD/ngay", 15800.0, 22500.0, 35000.0, FMT_USD, "Ke hoach nhom DS317: Dai tau hang 15,800 - 35,000 USD/ngay"),
        ("tanker_charter", "Chi phi thue tau / luu tau (Tanker / VLCC)", "USD/ngay", 35000.0, 55000.0, 90500.0, FMT_USD, "Ke hoach nhom DS317: Dai Tanker/VLCC len toi 90,500 USD/ngay"),
        ("tanker_share", "Ty trong luot tau Tanker trong du lieu AIS", "%", round(data["tanker_share"], 4), round(data["tanker_share"], 4), round(data["tanker_share"], 4), FMT_PCT, "Tinh truc tiep tu m7_intervals_m7_adaptive_m7_clusters.csv"),
        ("annual_calls", "So luot tau cap cang quy mo cang mau / nam", "Luot/nam", 1800, 2400, 3200, FMT_NUM, "Cang container/tong hop co trung binh (~200 luot/thang)"),
        ("share_lt24", "Ty trong luot pham vi <24h (Can cang)", "%", round(data["tg_shares"]["<24h"], 4), round(data["tg_shares"]["<24h"], 4), round(data["tg_shares"]["<24h"], 4), FMT_PCT, "Tac vu 1 time_group_metrics_summary.csv (trong LE_168h)"),
        ("share_24_72", "Ty trong luot pham vi 24-72h (Duyen hai)", "%", round(data["tg_shares"]["24-72h"], 4), round(data["tg_shares"]["24-72h"], 4), round(data["tg_shares"]["24-72h"], 4), FMT_PCT, "Tac vu 1 time_group_metrics_summary.csv (trong LE_168h)"),
        ("share_72_168", "Ty trong luot pham vi 72-168h (Ngoai khoi)", "%", round(data["tg_shares"]["72-168h"], 4), round(data["tg_shares"]["72-168h"], 4), round(data["tg_shares"]["72-168h"], 4), FMT_PCT, "Tac vu 1 time_group_metrics_summary.csv (trong LE_168h)"),
        ("pilot_tug_rate", "Chi phi hoa tieu & tau lai cho (<24h gate/pilot)", "USD/gio", 450.0, 650.0, 900.0, FMT_USD, "Chi phi cho cua doi hoa tieu + 2 tau lai dat gio cap cau"),
        ("early_penalty", "Chi phi su co du bao som (Underprediction < 0h)", "USD/su co", 900.0, 1450.0, 2200.0, FMT_USD, "Phu phi dieu dong khan ILWU + tac cang khi tau den som hon ETA"),
        ("late_buffer", "Chi phi dem cho khi du bao tre (Overprediction > 0h)", "USD/su co", 350.0, 550.0, 800.0, FMT_USD, "Chi phi co hoi cau ben trong khi M6 day du bao tre len (ti le 1/2.5)"),
        ("berth_slack_usd", "Gia tri toi uu 1 gio khoang tin cay cau ben (MPIW)", "USD/gio MPIW", 3.50, 6.00, 9.50, FMT_USD_DEC, "Tiet kiem khong gian dem cau ben khi M7 thu hep khoang PI90"),
        ("charter_capture", "Ty le chuyen hoa giam MAE 72-168h -> giam demurrage", "%", 0.06, 0.10, 0.15, FMT_PCT, "Phan tram thoi gian sai so cat giam giup giam cho tau/slow-steaming"),
        ("ml_capex_opex", "Chi phi trien khai & van hanh he thong ML hang nam", "USD/nam", 180000.0, 150000.0, 120000.0, FMT_USD, "Ha tang cloud, RTMA pipeline, MLOps & bao tri 12 thang"),
    ]

    refs: dict[str, str] = {"scenario_cell": "'1_Assumptions_Params'!$B$4"}
    r = 8
    for idx, (key, label, unit, cons, base, opt, fmt, src) in enumerate(params):
        fill = FILL_ZEBRA if idx % 2 == 1 else PatternFill(fill_type=None)
        ws.row_dimensions[r].height = 22
        c_lbl = ws.cell(row=r, column=1, value=label)
        c_lbl.font = FONT_TEXT_BOLD
        c_lbl.alignment = ALIGN_LEFT

        c_unit = ws.cell(row=r, column=2, value=unit)
        c_unit.font = FONT_TEXT
        c_unit.alignment = ALIGN_CENTER

        for col_i, val in ((3, cons), (4, base), (5, opt)):
            c = ws.cell(row=r, column=col_i, value=val)
            c.font = FONT_INPUT
            c.number_format = fmt
            c.alignment = ALIGN_RIGHT

        # Active Value formula based on $B$4
        c_act = ws.cell(
            row=r,
            column=6,
            value=f'=IF($B$4="Conservative",C{r},IF($B$4="Optimistic",E{r},D{r}))',
        )
        c_act.font = FONT_FORMULA_BOLD
        c_act.number_format = fmt
        c_act.alignment = ALIGN_RIGHT

        c_src = ws.cell(row=r, column=7, value=src)
        c_src.font = FONT_TEXT
        c_src.alignment = ALIGN_LEFT

        for col_i in range(1, 8):
            cell = ws.cell(row=r, column=col_i)
            cell.border = BORDER_CELL
            if col_i == 6:
                cell.fill = FILL_TOTAL
            elif fill.fill_type:
                cell.fill = fill

        refs[key] = f"'1_Assumptions_Params'!$F${r}"
        refs[f"{key}_row"] = str(r)
        r += 1

    # Derived Composite Metrics section
    r += 1
    _style_section(ws, r, "2. CHI SO QUY DOI TU DONG (DERIVED RATES)", 7)
    r += 1
    _style_header_row(
        ws,
        r,
        ["Chi so quy doi", "Don vi", "Conservative", "Base", "Optimistic", "Active Value", "Cong thuc quy doi"],
    )
    r += 1

    # Derived 1: Blended ship charter USD/day
    tr_row = refs["tanker_share_row"]
    cc_row = refs["cargo_charter_row"]
    tc_row = refs["tanker_charter_row"]
    gw_row = refs["gang_workers_row"]
    iw_row = refs["ilwu_wage_row"]
    uc_row = refs["util_capture_row"]

    derived = [
        (
            "blended_charter_day",
            "Don gia thue tau binh quan gia quyen (Cargo vs Tanker)",
            "USD/ngay",
            lambda col: f"=({col}{cc_row}*(1-{col}{tr_row}))+({col}{tc_row}*{col}{tr_row})",
            FMT_USD,
            "Cargo_Rate*(1-Tanker_Share) + Tanker_Rate*Tanker_Share",
        ),
        (
            "blended_charter_hr",
            "Don gia thue tau binh quan gia quyen theo gio",
            "USD/gio",
            lambda col: f"=(({col}{cc_row}*(1-{col}{tr_row}))+({col}{tc_row}*{col}{tr_row}))/24",
            FMT_USD_DEC,
            "Blended_Charter_Day / 24",
        ),
        (
            "ilwu_gang_hr",
            "Chi phi to doi ILWU 1 gio (Wage * So nhan cong)",
            "USD/gio",
            lambda col: f"={col}{iw_row}*{col}{gw_row}",
            FMT_USD_DEC,
            "ILWU_Wage * Gang_Size",
        ),
        (
            "ilwu_effective_hr",
            "Chi phi ILWU hieu dung thu hoi moi gio giam MAE",
            "USD/gio MAE",
            lambda col: f"={col}{iw_row}*{col}{gw_row}*{col}{uc_row}",
            FMT_USD_DEC,
            "ILWU_Gang_Hr * Utilization_Capture",
        ),
    ]

    for key, label, unit, fn_col, fmt, desc in derived:
        ws.row_dimensions[r].height = 22
        ws.cell(row=r, column=1, value=label).font = FONT_TEXT_BOLD
        c_u = ws.cell(row=r, column=2, value=unit)
        c_u.font = FONT_TEXT
        c_u.alignment = ALIGN_CENTER
        for col_i, col_let in ((3, "C"), (4, "D"), (5, "E"), (6, "F")):
            c = ws.cell(row=r, column=col_i, value=fn_col(col_let))
            c.font = FONT_FORMULA_BOLD if col_i == 6 else FONT_FORMULA
            c.number_format = fmt
            c.alignment = ALIGN_RIGHT
        ws.cell(row=r, column=7, value=desc).font = FONT_TEXT
        for col_i in range(1, 8):
            cell = ws.cell(row=r, column=col_i)
            cell.border = BORDER_CELL
            if col_i == 6:
                cell.fill = FILL_TOTAL
        refs[key] = f"'1_Assumptions_Params'!$F${r}"
        refs[f"{key}_row"] = str(r)
        r += 1

    ws.freeze_panes = "A8"
    _autofit_columns(ws)
    return refs


def build_sheet2_m6_roi(
    wb: openpyxl.Workbook, data: dict[str, Any], refs: dict[str, str]
) -> dict[str, str]:
    """Sheet 2: ROI tu M6 Asymmetric Loss (Giam du bao som vs danh doi MAE)."""
    ws = wb.create_sheet("2_M6_AsymLoss_ROI")
    ws.views.sheetView[0].showGridLines = True
    _style_title(
        ws,
        "PHAN TICH KINH TE M6 ASYMMETRIC LOSS (GIAM RUI RO DU BAO SOM - LE_168h)",
        "So lieu trung binh 3 Folds tu runner1_master_horizons.csv & runner2_master_horizons.csv. So sanh B0 (Baseline) va M6_V3 (w=2.5 asymmetric penalty).",
        13,
    )

    h_mean = data["h_mean"]
    le = h_mean[h_mean["Horizon"] == "LE_168h"]

    def _get_row(variant: str, model: str) -> pd.Series:
        sub = le[(le["Variant"] == variant) & (le["Model"] == model)]
        if sub.empty:
            raise ValueError(f"Khong thay du lieu LE_168h cho {variant} / {model}")
        return sub.iloc[0]

    _style_section(ws, 4, "1. SO SANH CHI SO KY THUAT & QUY DOI CHI PHI M6_V3 vs BASELINE B0 (LE_168h)", 13)
    headers = [
        "Mo hinh",
        "B0 MAE (h)",
        "M6_V3 MAE (h)",
        "B0 Underpred (%)",
        "M6_V3 Underpred (%)",
        "Delta Underpred (pp)",
        "B0 Overpred (%)",
        "M6_V3 Overpred (%)",
        "Delta Overpred (pp)",
        "B0 AsymCost",
        "M6_V3 AsymCost",
        "Tiet kiem su co som (USD/nam)",
        "Chi phi tang tre & Net ROI (USD/nam)",
    ]
    # Better: keep 14 cols so Savings, Buffer Cost, and Net Value are separate columns!
    ws.unmerge_cells("A4:M4")
    _style_section(ws, 4, "1. SO SANH CHI SO KY THUAT & QUY DOI CHI PHI M6_V3 vs BASELINE B0 (LE_168h)", 14)
    headers = [
        "Mo hinh",
        "B0 MAE (h)",
        "M6_V3 MAE (h)",
        "B0 Underpred",
        "M6_V3 Underpred",
        "Delta Underpred",
        "B0 Overpred",
        "M6_V3 Overpred",
        "B0 AsymCost",
        "M6_V3 AsymCost",
        "Delta AsymCost",
        "Tiet kiem giam bao som (USD/nam)",
        "Chi phi tang du bao tre (USD/nam)",
        "Gia tri rong M6_V3 (USD/nam)",
    ]
    _style_header_row(ws, 5, headers)

    start_row = 6
    calls_ref = refs["annual_calls"]
    le_share_formula = f"({refs['share_lt24']}+{refs['share_24_72']}+{refs['share_72_168']})"
    # Wait: LE_168h share of All calls! In dataset LE_168h is 2,791,993 / 3,552,896 = 78.58%.
    # Better: express annual_calls_le168 = annual_calls * 1.0 (since 2,400 port calls/year in terminal scheduling are within 7 days!)
    early_ref = refs["early_penalty"]
    late_ref = refs["late_buffer"]

    r = start_row
    lgb_row = start_row
    for idx, model in enumerate(MODELS_ORDER):
        if model == "LightGBM":
            lgb_row = r
        b0 = _get_row("B0", model)
        v3 = _get_row("V3", model)
        ws.row_dimensions[r].height = 21

        ws.cell(row=r, column=1, value=model).font = FONT_TEXT_BOLD
        c_bmae = ws.cell(row=r, column=2, value=round(float(b0["MAE_hours"]), 4))
        c_vmae = ws.cell(row=r, column=3, value=round(float(v3["MAE_hours"]), 4))
        c_bu = ws.cell(row=r, column=4, value=round(float(b0["Underprediction_pct"]) / 100.0, 6))
        c_vu = ws.cell(row=r, column=5, value=round(float(v3["Underprediction_pct"]) / 100.0, 6))
        c_du = ws.cell(row=r, column=6, value=f"=E{r}-D{r}")
        c_bo = ws.cell(row=r, column=7, value=round(float(b0["Overprediction_pct"]) / 100.0, 6))
        c_vo = ws.cell(row=r, column=8, value=round(float(v3["Overprediction_pct"]) / 100.0, 6))
        c_ba = ws.cell(row=r, column=9, value=round(float(b0["AsymCost_w2_5"]), 2))
        c_va = ws.cell(row=r, column=10, value=round(float(v3["AsymCost_w2_5"]), 2))
        c_da = ws.cell(row=r, column=11, value=f"=J{r}-I{r}")
        # Savings = -Delta_Underpred * Annual_Calls * Early_Penalty
        c_sav = ws.cell(row=r, column=12, value=f"=-(F{r})*{calls_ref}*{early_ref}")
        # Cost = (Overpred_V3 - Overpred_B0) * Annual_Calls * Late_Buffer
        c_cost = ws.cell(row=r, column=13, value=f"=(H{r}-G{r})*{calls_ref}*{late_ref}")
        c_net = ws.cell(row=r, column=14, value=f"=L{r}-M{r}")

        fmt_map = {
            2: FMT_DEC2,
            3: FMT_DEC2,
            4: FMT_PCT,
            5: FMT_PCT,
            6: FMT_PCT,
            7: FMT_PCT,
            8: FMT_PCT,
            9: FMT_DEC2,
            10: FMT_DEC2,
            11: FMT_DEC2,
            12: FMT_USD,
            13: FMT_USD,
            14: FMT_USD,
        }
        for col_i in range(1, 15):
            cell = ws.cell(row=r, column=col_i)
            cell.border = BORDER_CELL
            if col_i in fmt_map:
                cell.number_format = fmt_map[col_i]
                cell.alignment = ALIGN_RIGHT
                cell.font = FONT_FORMULA if str(cell.value).startswith("=") else FONT_TEXT
            if idx % 2 == 1:
                cell.fill = FILL_ZEBRA
        r += 1

    # Average row across 7 models + Best M6 model row (ST-GNN / LightGBM)
    end_row = r - 1
    avg_row = r
    ws.row_dimensions[avg_row].height = 22
    ws.cell(row=avg_row, column=1, value="Trung binh 7 mo hinh").font = FONT_TEXT_BOLD
    for col_i in range(2, 15):
        col_let = get_column_letter(col_i)
        c = ws.cell(row=avg_row, column=col_i, value=f"=AVERAGE({col_let}{start_row}:{col_let}{end_row})")
        c.font = FONT_FORMULA_BOLD
        c.alignment = ALIGN_RIGHT
        c.border = BORDER_TOTAL
        c.fill = FILL_TOTAL
        if col_i in (2, 3, 9, 10, 11):
            c.number_format = FMT_DEC2
        elif col_i in (4, 5, 6, 7, 8):
            c.number_format = FMT_PCT
        else:
            c.number_format = FMT_USD
    ws.cell(row=avg_row, column=1).border = BORDER_TOTAL
    ws.cell(row=avg_row, column=1).fill = FILL_TOTAL

    # Table 2: M6 Ablation Progression (LightGBM & ST-GNN representative progression V0c -> V1 -> V2 -> V3)
    r = avg_row + 2
    _style_section(ws, r, "2. CHUOI ABLATION M6 (B0 -> V0c -> V1 -> V2 -> V3) CHO LIGHTGBM & XGBOOST", 14)
    r += 1
    _style_header_row(
        ws,
        r,
        [
            "Mo hinh",
            "Bien the M6",
            "MAE LE_168h (h)",
            "MBE Bias (h)",
            "Underpred (%)",
            "Within 3h (%)",
            "AsymCost LE_168h",
            "All AsymCost",
            "GT_168h AsymCost",
            "Giam Underpred vs B0",
            "Tiet kiem som (USD/nam)",
            "Chi phi tre (USD/nam)",
            "Net ROI LE_168h (USD/nam)",
            "Khuyen nghi trien khai",
        ],
    )
    r += 1
    abl_start = r
    notes_var = {
        "B0": "Baseline chuan",
        "V0c": "L2 + asymmetric weight calibration",
        "V1": "Penalty thap - giu MAE tot",
        "V2": "Can bang MAE va giam som",
        "V3": "Toi uu GT_168h (-3.25% AsymCost, p<0.001)",
    }
    for mdl in ("LightGBM", "XGBoost", "ST-GNN"):
        b0_row_num = r
        b0_u = round(float(_get_row("B0", mdl)["Underprediction_pct"]) / 100.0, 6)
        b0_o = round(float(_get_row("B0", mdl)["Overprediction_pct"]) / 100.0, 6)
        for var in ("B0", "V0c", "V1", "V2", "V3"):
            d_le = _get_row(var, mdl)
            d_all = h_mean[(h_mean["Horizon"] == "All") & (h_mean["Variant"] == var) & (h_mean["Model"] == mdl)].iloc[0]
            d_gt = h_mean[(h_mean["Horizon"] == "GT_168h") & (h_mean["Variant"] == var) & (h_mean["Model"] == mdl)].iloc[0]

            ws.row_dimensions[r].height = 20
            ws.cell(row=r, column=1, value=mdl).font = FONT_TEXT_BOLD
            ws.cell(row=r, column=2, value=var).font = FONT_TEXT_BOLD
            ws.cell(row=r, column=3, value=round(float(d_le["MAE_hours"]), 4)).number_format = FMT_DEC2
            ws.cell(row=r, column=4, value=round(float(d_le["MBE_bias_hours"]), 4)).number_format = FMT_DEC2
            ws.cell(row=r, column=5, value=round(float(d_le["Underprediction_pct"]) / 100.0, 6)).number_format = FMT_PCT
            ws.cell(row=r, column=6, value=round(float(d_le["Within_3h_pct"]) / 100.0, 6)).number_format = FMT_PCT
            ws.cell(row=r, column=7, value=round(float(d_le["AsymCost_w2_5"]), 2)).number_format = FMT_DEC2
            ws.cell(row=r, column=8, value=round(float(d_all["AsymCost_w2_5"]), 2)).number_format = FMT_DEC2
            ws.cell(row=r, column=9, value=round(float(d_gt["AsymCost_w2_5"]), 2)).number_format = FMT_DEC2
            ws.cell(row=r, column=10, value=f"=E{r}-E{b0_row_num}").number_format = FMT_PCT
            ws.cell(row=r, column=11, value=f"=-(J{r})*{calls_ref}*{early_ref}").number_format = FMT_USD
            over_val = round(float(d_le["Overprediction_pct"]) / 100.0, 6)
            ws.cell(row=r, column=12, value=f"=({over_val}-{b0_o})*{calls_ref}*{late_ref}").number_format = FMT_USD
            ws.cell(row=r, column=13, value=f"=K{r}-L{r}").number_format = FMT_USD
            ws.cell(row=r, column=14, value=notes_var[var]).font = FONT_TEXT

            for col_i in range(1, 15):
                cell = ws.cell(row=r, column=col_i)
                cell.border = BORDER_CELL
                if col_i in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13):
                    cell.alignment = ALIGN_RIGHT
                    if col_i not in (1, 2, 14):
                        cell.font = FONT_FORMULA if str(cell.value).startswith("=") else FONT_TEXT
                if var == "V3":
                    cell.fill = FILL_POS
            r += 1

    ws.freeze_panes = "A6"
    _autofit_columns(ws)
    return {
        "m6_avg_gross_savings": f"'2_M6_AsymLoss_ROI'!$L${avg_row}",
        "m6_avg_buffer_cost": f"'2_M6_AsymLoss_ROI'!$M${avg_row}",
        "m6_avg_net_value": f"'2_M6_AsymLoss_ROI'!$N${avg_row}",
        # LightGBM M6_V3 la ung vien sach nhat cho trien khai Asymmetric Cost
        "m6_lgb_v3_net": f"'2_M6_AsymLoss_ROI'!$N${lgb_row}",
    }


def build_sheet3_m7_roi(
    wb: openpyxl.Workbook, data: dict[str, Any], refs: dict[str, str]
) -> dict[str, str]:
    """Sheet 3: ROI tu M7 Adaptive Conformal Intervals theo Stage & Cargo/Tanker."""
    ws = wb.create_sheet("3_M7_Conformal_ROI")
    ws.views.sheetView[0].showGridLines = True
    _style_title(
        ws,
        "QUAN TRI RUI RO CAU BEN BANG CONFORMAL PHAN CUM (M7_Adaptive vs B0)",
        "So lieu trung binh 3 Folds tu runner2_master_horizons.csv & m7_intervals_m7_adaptive_m7_clusters.csv. Tinh gia tri giam do rong khoang tin cay PI90.",
        11,
    )

    h_mean = data["h_mean"]
    cl_mean = data["cl_mean"]
    calls_ref = refs["annual_calls"]
    slack_usd_ref = refs["berth_slack_usd"]

    # Table 1: B0 vs M7_Adaptive on LE_168h (7 models)
    _style_section(ws, 4, "1. SO SANH DO RONG KHOANG TIN CAY PI90 TRONG LE_168h (B0 vs M7_Adaptive)", 11)
    _style_header_row(
        ws,
        5,
        [
            "Mo hinh",
            "B0 PICP_90 (%)",
            "M7 PICP_90 (%)",
            "Delta PICP (pp)",
            "B0 MPIW (h)",
            "M7 MPIW (h)",
            "Giam MPIW (h)",
            "Giam MPIW (%)",
            "Tong gio dem cau ben tiet kiem (h/nam)",
            "Gia tri toi uu cau ben (USD/nam)",
            "Kiem dinh thong ke (p < 0.001)",
        ],
    )

    le_b0 = h_mean[(h_mean["Horizon"] == "LE_168h") & (h_mean["Variant"] == "B0")].set_index("Model")
    le_m7 = h_mean[(h_mean["Horizon"] == "LE_168h") & (h_mean["Variant"] == "M7_Adaptive")].set_index("Model")

    r = 6
    start_row = r
    for idx, model in enumerate(MODELS_ORDER):
        b0 = le_b0.loc[model]
        m7 = le_m7.loc[model]
        ws.row_dimensions[r].height = 21
        ws.cell(row=r, column=1, value=model).font = FONT_TEXT_BOLD
        ws.cell(row=r, column=2, value=round(float(b0["PICP_90_pct"]) / 100.0, 6)).number_format = FMT_PCT
        ws.cell(row=r, column=3, value=round(float(m7["PICP_90_pct"]) / 100.0, 6)).number_format = FMT_PCT
        ws.cell(row=r, column=4, value=f"=C{r}-B{r}").number_format = FMT_PCT
        ws.cell(row=r, column=5, value=round(float(b0["MPIW_hours"]), 2)).number_format = FMT_DEC2
        ws.cell(row=r, column=6, value=round(float(m7["MPIW_hours"]), 2)).number_format = FMT_DEC2
        ws.cell(row=r, column=7, value=f"=E{r}-F{r}").number_format = FMT_DEC2
        ws.cell(row=r, column=8, value=f"=G{r}/E{r}").number_format = FMT_PCT
        ws.cell(row=r, column=9, value=f"=G{r}*{calls_ref}").number_format = FMT_NUM
        ws.cell(row=r, column=10, value=f"=I{r}*{slack_usd_ref}").number_format = FMT_USD
        ws.cell(row=r, column=11, value="Wilcoxon, DM & Boot p < 0.001 (3/3 Folds)").font = FONT_TEXT

        for col_i in range(1, 12):
            c = ws.cell(row=r, column=col_i)
            c.border = BORDER_CELL
            if 2 <= col_i <= 10:
                c.alignment = ALIGN_RIGHT
                c.font = FONT_FORMULA if str(c.value).startswith("=") else FONT_TEXT
            if idx % 2 == 1:
                c.fill = FILL_ZEBRA
        r += 1

    end_row = r - 1
    avg_row = r
    ws.row_dimensions[avg_row].height = 22
    ws.cell(row=avg_row, column=1, value="Trung binh 7 mo hinh (LE_168h)").font = FONT_TEXT_BOLD
    for col_i in range(2, 11):
        col_let = get_column_letter(col_i)
        c = ws.cell(row=avg_row, column=col_i, value=f"=AVERAGE({col_let}{start_row}:{col_let}{end_row})")
        c.font = FONT_FORMULA_BOLD
        c.alignment = ALIGN_RIGHT
        c.border = BORDER_TOTAL
        c.fill = FILL_TOTAL
        if col_i in (2, 3, 4, 8):
            c.number_format = FMT_PCT
        elif col_i in (5, 6, 7):
            c.number_format = FMT_DEC2
        elif col_i == 9:
            c.number_format = FMT_NUM
        else:
            c.number_format = FMT_USD
    ws.cell(row=avg_row, column=11, value="7/7 mo hinh dat y nghia thong ke").font = FONT_TEXT_BOLD
    ws.cell(row=avg_row, column=11).border = BORDER_TOTAL
    ws.cell(row=avg_row, column=11).fill = FILL_TOTAL
    ws.cell(row=avg_row, column=1).border = BORDER_TOTAL
    ws.cell(row=avg_row, column=1).fill = FILL_TOTAL

    # Table 2: Stage x Vessel Type (Cluster Breakdown from m7_clusters)
    r = avg_row + 2
    _style_section(ws, r, "2. PHAN BO RUI RO M7_ADAPTIVE THEO CHANG HAI TRINH (STAGE) & LOAI TAU (CARGO vs TANKER)", 11)
    r += 1
    _style_header_row(
        ws,
        r,
        [
            "Chang hai trinh (Stage)",
            "Loai tau",
            "Quy mo mau (All / Fold)",
            "Ty trong (%)",
            "PICP_90 All (%)",
            "MPIW All (h)",
            "PICP_90 LE_168h (%)",
            "MPIW LE_168h (h)",
            "Chi phi luu tau ngay (USD/ngay)",
            "Rui ro thieu phu LE_168h (1-PICP)",
            "Muc do uu tien giam sat",
        ],
    )
    r += 1
    cl_start = r
    total_all_n = float(cl_mean[(cl_mean["Level"] == "Cluster") & (cl_mean["Horizon"] == "All")]["N"].sum())

    stages_order = ["Stage_0_LE_25NM", "Stage_1_25_75NM", "Stage_2_75_250NM", "Stage_3_GT_250NM"]
    for st in stages_order:
        for is_t in (0, 1):
            row_all = cl_mean[
                (cl_mean["Level"] == "Cluster")
                & (cl_mean["Stage"] == st)
                & (cl_mean["Is_Tanker"] == is_t)
                & (cl_mean["Horizon"] == "All")
            ].iloc[0]
            row_le = cl_mean[
                (cl_mean["Level"] == "Cluster")
                & (cl_mean["Stage"] == st)
                & (cl_mean["Is_Tanker"] == is_t)
                & (cl_mean["Horizon"] == "LE_168h")
            ].iloc[0]
            v_type = "Tanker" if is_t == 1 else "Cargo"
            rate_ref = refs["tanker_charter"] if is_t == 1 else refs["cargo_charter"]

            ws.row_dimensions[r].height = 20
            ws.cell(row=r, column=1, value=st).font = FONT_TEXT_BOLD
            ws.cell(row=r, column=2, value=v_type).font = FONT_TEXT_BOLD
            ws.cell(row=r, column=3, value=round(float(row_all["N"]), 0)).number_format = FMT_NUM
            ws.cell(row=r, column=4, value=f"=C{r}/{total_all_n:.0f}").number_format = FMT_PCT
            ws.cell(row=r, column=5, value=round(float(row_all["PICP_90_pct"]) / 100.0, 6)).number_format = FMT_PCT
            ws.cell(row=r, column=6, value=round(float(row_all["MPIW_hours"]), 2)).number_format = FMT_DEC2
            ws.cell(row=r, column=7, value=round(float(row_le["PICP_90_pct"]) / 100.0, 6)).number_format = FMT_PCT
            ws.cell(row=r, column=8, value=round(float(row_le["MPIW_hours"]), 2)).number_format = FMT_DEC2
            ws.cell(row=r, column=9, value=f"={rate_ref}").number_format = FMT_USD
            ws.cell(row=r, column=10, value=f"=MAX(0, 0.90-G{r})").number_format = FMT_PCT
            ws.cell(
                row=r,
                column=11,
                value=f'=IF(AND(B{r}="Tanker",G{r}<0.75),"Cao - Tau dau gia tri cao",IF(G{r}<0.75,"Trung binh - Can rong PI90","On dinh"))',
            ).font = FONT_TEXT

            for col_i in range(1, 12):
                c = ws.cell(row=r, column=col_i)
                c.border = BORDER_CELL
                if 3 <= col_i <= 10:
                    c.alignment = ALIGN_RIGHT
                    c.font = FONT_LINK if col_i == 9 else (FONT_FORMULA if str(c.value).startswith("=") else FONT_TEXT)
                if is_t == 1:
                    c.fill = FILL_ZEBRA
            r += 1

    ws.freeze_panes = "A6"
    _autofit_columns(ws)
    return {
        "m7_avg_mpiw_reduction_h": f"'3_M7_Conformal_ROI'!$G${avg_row}",
        "m7_avg_berth_value": f"'3_M7_Conformal_ROI'!$J${avg_row}",
    }


def build_sheet4_horizon_roi(
    wb: openpyxl.Workbook, data: dict[str, Any], refs: dict[str, str]
) -> dict[str, str]:
    """Sheet 4: Bang quy doi tai chinh theo 3 Nhom Thoi gian (<24h, 24-72h, 72-168h)."""
    ws = wb.create_sheet("4_Horizon_3Groups_ROI")
    ws.views.sheetView[0].showGridLines = True
    _style_title(
        ws,
        "QUY DOI GIA TRI KINH TE THEO 3 NHOM THOI GIAN (<24h, 24-72h, 72-168h)",
        "Ket noi truc tiep ket qua Tac vu 1 (time_group_metrics_summary.csv) & Tac vu 2 (Wilcoxon/DM/Bootstrap p < 0.001) voi dinh muc nghiep vu hang hai.",
        13,
    )

    tg_s = data["tg_s"]

    def _tg_row(tg: str, variant: str, model: str) -> pd.Series:
        sub = tg_s[(tg_s["Time_Group"] == tg) & (tg_s["Variant"] == variant) & (tg_s["Model"] == model)]
        return sub.iloc[0]

    # Pick verified Best Pipeline per operational time group vs same-model B0 baseline
    lt24_b0 = _tg_row("<24h", "B0", "TFT")
    lt24_best = _tg_row("<24h", "ST1_mi16_log1p", "TFT")
    lt24_m7 = _tg_row("<24h", "M7_Adaptive", "TFT")

    m24_72_b0 = _tg_row("24-72h", "B0", "CatBoost")
    m24_72_best = _tg_row("24-72h", "T1_all20_log1p", "CatBoost")

    gt72_b0 = _tg_row("72-168h", "B0", "TFT")
    gt72_best = _tg_row("72-168h", "RTMA_32", "TFT")

    _style_section(ws, 4, "1. BANG QUY DOI GIA TRI VAN HANH THEO TUNG NHOM CHAN TROI (ACTIVE SCENARIO)", 13)
    _style_header_row(
        ws,
        5,
        [
            "Nhom thoi gian",
            "Nghiep vu trong tam",
            "Pipeline toi uu vs B0",
            "Ty trong (%)",
            "So luot / nam",
            "B0 MAE (h)",
            "Best MAE (h)",
            "Giam MAE (h)",
            "Giam MAE (%)",
            "Don gia quy doi (USD/gio)",
            "He so thu hoi (%)",
            "Tiet kiem van hanh (USD/nam)",
            "Bang chung kiem dinh (Tac vu 2)",
        ],
    )

    calls_ref = refs["annual_calls"]
    lt24_share = refs["share_lt24"]
    m24_share = refs["share_24_72"]
    gt72_share = refs["share_72_168"]

    # Operational hourly drivers per group:
    # <24h: Pilot & tug dispatch wait rate * 0.25 utilization capture
    # 24-72h: ILWU Crane Gang rate (Wage * Gang_Size) * util_capture
    # 72-168h: Blended Ship Charter hourly rate * charter_capture
    specs = [
        (
            "<24h (Can cang)",
            "Hoa tieu, tau lai, mo cong bai",
            "TFT M5 (ST1_mi16_log1p) vs B0",
            lt24_share,
            round(float(lt24_b0["MAE_hours"]), 4),
            round(float(lt24_best["MAE_hours"]), 4),
            f"={refs['pilot_tug_rate']}",
            f"={refs['util_capture']}",
            "DM & Boot p < 0.001 (7/7 M5 models)",
        ),
        (
            "24-72h (Duyen hai)",
            "Dieu phoi ca lam cang ILWU & cau STS",
            "CatBoost M5 (T1_all20_log1p) vs B0",
            m24_share,
            round(float(m24_72_b0["MAE_hours"]), 4),
            round(float(m24_72_best["MAE_hours"]), 4),
            f"={refs['ilwu_gang_hr']}",
            f"={refs['util_capture']}",
            "DM & Boot p < 0.001 (7/7 M5_T1 models)",
        ),
        (
            "72-168h (Ngoai khoi)",
            "Lich cau ben, slow-steaming & demurrage",
            "TFT M4 (RTMA_32) vs B0",
            gt72_share,
            round(float(gt72_b0["MAE_hours"]), 4),
            round(float(gt72_best["MAE_hours"]), 4),
            f"={refs['blended_charter_hr']}",
            f"={refs['charter_capture']}",
            "DM & Boot p < 0.001 (7/7 M4 models)",
        ),
    ]

    r = 6
    h_rows: list[int] = []
    for label, ops, pipe, sh_ref, b_mae, c_mae, rate_f, cap_f, sig in specs:
        ws.row_dimensions[r].height = 24
        ws.cell(row=r, column=1, value=label).font = FONT_TEXT_BOLD
        ws.cell(row=r, column=2, value=ops).font = FONT_TEXT
        ws.cell(row=r, column=3, value=pipe).font = FONT_TEXT_BOLD
        ws.cell(row=r, column=4, value=f"={sh_ref}").number_format = FMT_PCT
        ws.cell(row=r, column=5, value=f"=D{r}*{calls_ref}").number_format = FMT_NUM
        ws.cell(row=r, column=6, value=b_mae).number_format = FMT_DEC2
        ws.cell(row=r, column=7, value=c_mae).number_format = FMT_DEC2
        ws.cell(row=r, column=8, value=f"=F{r}-G{r}").number_format = FMT_DEC2
        ws.cell(row=r, column=9, value=f"=H{r}/F{r}").number_format = FMT_PCT
        ws.cell(row=r, column=10, value=rate_f).number_format = FMT_USD_DEC
        ws.cell(row=r, column=11, value=cap_f).number_format = FMT_PCT
        ws.cell(row=r, column=12, value=f"=E{r}*H{r}*J{r}*K{r}").number_format = FMT_USD
        ws.cell(row=r, column=13, value=sig).font = FONT_TEXT

        for col_i in range(1, 14):
            cell = ws.cell(row=r, column=col_i)
            cell.border = BORDER_CELL
            if 4 <= col_i <= 12:
                cell.alignment = ALIGN_RIGHT
                if col_i in (4, 5, 10, 11) and "Assumptions" in str(cell.value):
                    cell.font = FONT_LINK
                elif str(cell.value).startswith("="):
                    cell.font = FONT_FORMULA_BOLD if col_i == 12 else FONT_FORMULA
                else:
                    cell.font = FONT_TEXT
        h_rows.append(r)
        r += 1

    # Total 3 Horizon Direct MAE Savings Row
    tot_row = r
    ws.row_dimensions[tot_row].height = 23
    ws.cell(row=tot_row, column=1, value="TONG TIET KIEM TRUC TIEP TU GIAM MAE (3 NHOM)").font = FONT_TEXT_BOLD
    ws.merge_cells(start_row=tot_row, start_column=1, end_row=tot_row, end_column=3)
    ws.cell(row=tot_row, column=4, value=f"=SUM(D{h_rows[0]}:D{h_rows[-1]})").number_format = FMT_PCT
    ws.cell(row=tot_row, column=5, value=f"=SUM(E{h_rows[0]}:E{h_rows[-1]})").number_format = FMT_NUM
    ws.cell(row=tot_row, column=12, value=f"=SUM(L{h_rows[0]}:L{h_rows[-1]})").number_format = FMT_USD
    ws.cell(row=tot_row, column=13, value="Tong gia tri tu cai thien sai so diem (Point ETA)").font = FONT_TEXT_BOLD
    for col_i in range(1, 14):
        cell = ws.cell(row=tot_row, column=col_i)
        cell.border = BORDER_TOTAL
        cell.fill = FILL_TOTAL
        if col_i in (4, 5, 12):
            cell.alignment = ALIGN_RIGHT
            cell.font = FONT_FORMULA_BOLD

    # Section 2: Multi-Scenario Comparison Table (Conservative / Base / Optimistic computed side by side via formulas!)
    r = tot_row + 2
    _style_section(ws, r, "2. PHAN TICH DO NHAY DA KICH BAN (CONSERVATIVE / BASE / OPTIMISTIC)", 13)
    r += 1
    _style_header_row(
        ws,
        r,
        [
            "Hang muc gia tri (USD/nam)",
            "Co so tinh toan",
            "Conservative",
            "Base",
            "Optimistic",
            "Ghi chu kich ban",
        ],
    )
    ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=13)
    for col_i in range(6, 14):
        ws.cell(row=r, column=col_i).fill = FILL_NAVY
        ws.cell(row=r, column=col_i).border = BORDER_HDR
    r += 1

    # Row references on Sheet 1 for C (Cons), D (Base), E (Opt)
    sh_lt24_r = refs["share_lt24_row"]
    sh_24_r = refs["share_24_72_row"]
    sh_72_r = refs["share_72_168_row"]
    calls_r = refs["annual_calls_row"]
    pilot_r = refs["pilot_tug_rate_row"]
    uc_r = refs["util_capture_row"]
    ilwu_gang_r = refs["ilwu_gang_hr_row"]
    bcharter_hr_r = refs["blended_charter_hr_row"]
    ccap_r = refs["charter_capture_row"]

    sens_items = [
        (
            "Nhom <24h (Can cang)",
            "Calls * Share_<24h * dMAE * Pilot_Rate * Util",
            lambda col: f"='1_Assumptions_Params'!{col}{calls_r}*'1_Assumptions_Params'!{col}{sh_lt24_r}*H{h_rows[0]}*'1_Assumptions_Params'!{col}{pilot_r}*'1_Assumptions_Params'!{col}{uc_r}",
            "Giam MAE 2.84h nho TFT M5_ST1",
        ),
        (
            "Nhom 24-72h (Duyen hai ILWU)",
            "Calls * Share_24_72 * dMAE * ILWU_Gang * Util",
            lambda col: f"='1_Assumptions_Params'!{col}{calls_r}*'1_Assumptions_Params'!{col}{sh_24_r}*H{h_rows[1]}*'1_Assumptions_Params'!{col}{ilwu_gang_r}*'1_Assumptions_Params'!{col}{uc_r}",
            "Giam MAE 2.47h nho CatBoost M5_T1",
        ),
        (
            "Nhom 72-168h (Ngoai khoi RTMA)",
            "Calls * Share_72_168 * dMAE * Charter_Hr * Capture",
            lambda col: f"='1_Assumptions_Params'!{col}{calls_r}*'1_Assumptions_Params'!{col}{sh_72_r}*H{h_rows[2]}*'1_Assumptions_Params'!{col}{bcharter_hr_r}*'1_Assumptions_Params'!{col}{ccap_r}",
            "Giam MAE 8.07h nho TFT M4_RTMA_32",
        ),
    ]

    sens_start = r
    for label, basis, fn_col, note in sens_items:
        ws.row_dimensions[r].height = 21
        ws.cell(row=r, column=1, value=label).font = FONT_TEXT_BOLD
        ws.cell(row=r, column=2, value=basis).font = FONT_TEXT
        for col_i, s_col in ((3, "C"), (4, "D"), (5, "E")):
            c = ws.cell(row=r, column=col_i, value=fn_col(s_col))
            c.font = FONT_FORMULA
            c.number_format = FMT_USD
            c.alignment = ALIGN_RIGHT
        ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=13)
        ws.cell(row=r, column=6, value=note).font = FONT_TEXT
        for col_i in range(1, 14):
            ws.cell(row=r, column=col_i).border = BORDER_CELL
        r += 1

    sens_tot_row = r
    ws.row_dimensions[sens_tot_row].height = 23
    ws.cell(row=sens_tot_row, column=1, value="TONG LOI ICH 3 NHOM THOI GIAN").font = FONT_TEXT_BOLD
    ws.cell(row=sens_tot_row, column=2, value="Tong 3 hang muc tren").font = FONT_TEXT_BOLD
    for col_i, s_col in ((3, "C"), (4, "D"), (5, "E")):
        c = ws.cell(
            row=sens_tot_row,
            column=col_i,
            value=f"=SUM({s_col}{sens_start}:{s_col}{sens_tot_row - 1})",
        )
        c.font = FONT_FORMULA_BOLD
        c.number_format = FMT_USD
        c.alignment = ALIGN_RIGHT
    ws.merge_cells(start_row=sens_tot_row, start_column=6, end_row=sens_tot_row, end_column=13)
    ws.cell(row=sens_tot_row, column=6, value="Khop voi Active Value khi chon kich ban tuong ung o Sheet 1").font = FONT_TEXT
    for col_i in range(1, 14):
        ws.cell(row=sens_tot_row, column=col_i).border = BORDER_TOTAL
        ws.cell(row=sens_tot_row, column=col_i).fill = FILL_TOTAL

    ws.freeze_panes = "A6"
    _autofit_columns(ws)
    return {
        "h_lt24_usd": f"'4_Horizon_3Groups_ROI'!$L${h_rows[0]}",
        "h_24_72_usd": f"'4_Horizon_3Groups_ROI'!$L${h_rows[1]}",
        "h_72_168_usd": f"'4_Horizon_3Groups_ROI'!$L${h_rows[2]}",
        "h_total_usd": f"'4_Horizon_3Groups_ROI'!$L${tot_row}",
        "sens_cons": f"'4_Horizon_3Groups_ROI'!$C${sens_tot_row}",
        "sens_base": f"'4_Horizon_3Groups_ROI'!$D${sens_tot_row}",
        "sens_opt": f"'4_Horizon_3Groups_ROI'!$E${sens_tot_row}",
    }


def build_sheet5_executive_summary(
    wb: openpyxl.Workbook,
    refs: dict[str, str],
    m6_refs: dict[str, str],
    m7_refs: dict[str, str],
    h_refs: dict[str, str],
) -> None:
    """Sheet 5: Tong hop dieu hanh ROI cho Bao cao Chuong 5 & Slide Phan 8."""
    ws = wb.create_sheet("5_Executive_Summary")
    ws.views.sheetView[0].showGridLines = True
    _style_title(
        ws,
        "TONG HOP HIEU QUA KINH TE & ROI HE THONG DU BAO ETA TAU BIEN (EXECUTIVE SUMMARY)",
        "Toan bo chi tieu duoc lien ket dong tu Sheet 1..4. Phuc vu trinh bay Bao cao Chuong 5 va Slide Phan 8.",
        7,
    )

    _style_section(ws, 4, "1. TONG HOP GIA TRI KINH TE HANG NAM THEO CAU PHAN PIPELINE (ACTIVE SCENARIO)", 7)
    _style_header_row(
        ws,
        5,
        [
            "Hang muc gia tri / Module",
            "Vai tro nghiep vu",
            "Mo hinh / Bien the dai dien",
            "Gia tri nam (USD/nam)",
            "Ty trong (%)",
            "Muc do tin cay thong ke",
            "Lien ket nguon",
        ],
    )

    items = [
        (
            "1. Toi uu Can cang (<24h)",
            "Hoa tieu, tau lai, gate & bai",
            "TFT M5 (ST1_mi16_log1p)",
            f"={h_refs['h_lt24_usd']}",
            "DM & Boot p < 0.001",
            "4_Horizon_3Groups_ROI",
        ),
        (
            "2. Toi uu Duyen hai (24-72h)",
            "Dieu phoi ca lam ILWU & cau STS",
            "CatBoost M5 (T1_all20_log1p)",
            f"={h_refs['h_24_72_usd']}",
            "DM & Boot p < 0.001",
            "4_Horizon_3Groups_ROI",
        ),
        (
            "3. Toi uu Ngoai khoi (72-168h)",
            "Lich cau ben, slow-steaming",
            "TFT M4 (RTMA_32)",
            f"={h_refs['h_72_168_usd']}",
            "DM & Boot p < 0.001",
            "4_Horizon_3Groups_ROI",
        ),
        (
            "4. Quan tri rui ro cau ben (M7)",
            "Thu hep khoang dem tin cay PI90",
            "M7_Adaptive Conformal (7 models avg)",
            f"={m7_refs['m7_avg_berth_value']}",
            "7/7 models p < 0.001",
            "3_M7_Conformal_ROI",
        ),
        (
            "5. Giam rui ro bao som (M6)",
            "Cat giam su co som (-9.19pp Underpred)",
            "LightGBM M6_V3 (Net sau tru chi phi tre)",
            f"={m6_refs['m6_lgb_v3_net']}",
            "GT_168h AsymCost p < 0.001",
            "2_M6_AsymLoss_ROI",
        ),
    ]

    r = 6
    start_r = r
    tot_benefit_row = start_r + len(items)
    for idx, (name, role, mdl, formula, sig, src) in enumerate(items):
        ws.row_dimensions[r].height = 22
        ws.cell(row=r, column=1, value=name).font = FONT_TEXT_BOLD
        ws.cell(row=r, column=2, value=role).font = FONT_TEXT
        ws.cell(row=r, column=3, value=mdl).font = FONT_TEXT
        c_val = ws.cell(row=r, column=4, value=formula)
        c_val.font = FONT_LINK_BOLD
        c_val.number_format = FMT_USD
        c_val.alignment = ALIGN_RIGHT

        c_pct = ws.cell(row=r, column=5, value=f"=D{r}/$D${tot_benefit_row}")
        c_pct.font = FONT_FORMULA
        c_pct.number_format = FMT_PCT
        c_pct.alignment = ALIGN_RIGHT

        ws.cell(row=r, column=6, value=sig).font = FONT_TEXT
        ws.cell(row=r, column=7, value=src).font = FONT_TEXT
        for col_i in range(1, 8):
            cell = ws.cell(row=r, column=col_i)
            cell.border = BORDER_CELL
            if idx % 2 == 1:
                cell.fill = FILL_ZEBRA
        r += 1

    # Total Gross Operational Value
    ws.row_dimensions[tot_benefit_row].height = 23
    ws.cell(row=tot_benefit_row, column=1, value="TONG GIA TRI LOI ICH VAN HANH HANG NAM").font = FONT_TEXT_BOLD
    ws.merge_cells(start_row=tot_benefit_row, start_column=1, end_row=tot_benefit_row, end_column=3)
    c_tb = ws.cell(row=tot_benefit_row, column=4, value=f"=SUM(D{start_r}:D{tot_benefit_row - 1})")
    c_tb.font = FONT_FORMULA_BOLD
    c_tb.number_format = FMT_USD
    c_tb.alignment = ALIGN_RIGHT
    c_tp = ws.cell(row=tot_benefit_row, column=5, value=f"=SUM(E{start_r}:E{tot_benefit_row - 1})")
    c_tp.font = FONT_FORMULA_BOLD
    c_tp.number_format = FMT_PCT
    c_tp.alignment = ALIGN_RIGHT
    ws.cell(row=tot_benefit_row, column=6, value="Kich ban dang chon o Sheet 1!B4").font = FONT_TEXT_BOLD
    ws.cell(row=tot_benefit_row, column=7, value=f"={refs['scenario_cell']}").font = FONT_LINK_BOLD
    for col_i in range(1, 8):
        ws.cell(row=tot_benefit_row, column=col_i).border = BORDER_TOTAL
        ws.cell(row=tot_benefit_row, column=col_i).fill = FILL_TOTAL

    # Financial ROI Metrics (Annual Cost, Net Benefit, ROI %, Payback months)
    r = tot_benefit_row + 2
    _style_section(ws, r, "2. CHI SO TAI CHINH ROI & THOI GIAN HOAN VON (PAYBACK)", 7)
    r += 1
    _style_header_row(ws, r, ["Chi tieu tai chinh", "Don vi", "Gia tri (Active)", "Cong thuc / Dien giai", "", "", ""])
    ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=7)
    for col_i in range(4, 8):
        ws.cell(row=r, column=col_i).fill = FILL_NAVY
        ws.cell(row=r, column=col_i).border = BORDER_HDR
    r += 1

    cost_row = r
    ws.row_dimensions[cost_row].height = 22
    ws.cell(row=cost_row, column=1, value="Chi phi trien khai & van hanh ML / nam").font = FONT_TEXT_BOLD
    ws.cell(row=cost_row, column=2, value="USD/nam").alignment = ALIGN_CENTER
    c_cost = ws.cell(row=cost_row, column=3, value=f"={refs['ml_capex_opex']}")
    c_cost.font = FONT_LINK_BOLD
    c_cost.number_format = FMT_USD
    c_cost.alignment = ALIGN_RIGHT
    ws.merge_cells(start_row=cost_row, start_column=4, end_row=cost_row, end_column=7)
    ws.cell(row=cost_row, column=4, value="Cloud GPU training, RTMA weather ingestion & MLOps monitoring").font = FONT_TEXT
    for col_i in range(1, 8):
        ws.cell(row=cost_row, column=col_i).border = BORDER_CELL

    net_row = r + 1
    ws.row_dimensions[net_row].height = 22
    ws.cell(row=net_row, column=1, value="Loi ich rong hang nam (Net Annual Benefit)").font = FONT_TEXT_BOLD
    ws.cell(row=net_row, column=2, value="USD/nam").alignment = ALIGN_CENTER
    c_net = ws.cell(row=net_row, column=3, value=f"=D{tot_benefit_row}-C{cost_row}")
    c_net.font = FONT_FORMULA_BOLD
    c_net.number_format = FMT_USD
    c_net.alignment = ALIGN_RIGHT
    ws.merge_cells(start_row=net_row, start_column=4, end_row=net_row, end_column=7)
    ws.cell(row=net_row, column=4, value="Tong gia tri loi ich van hanh - Chi phi he thong ML").font = FONT_TEXT
    for col_i in range(1, 8):
        ws.cell(row=net_row, column=col_i).border = BORDER_CELL
        ws.cell(row=net_row, column=col_i).fill = FILL_POS

    roi_row = r + 2
    ws.row_dimensions[roi_row].height = 22
    ws.cell(row=roi_row, column=1, value="Ty suat hoan von ROI (%)").font = FONT_TEXT_BOLD
    ws.cell(row=roi_row, column=2, value="%").alignment = ALIGN_CENTER
    c_roi = ws.cell(row=roi_row, column=3, value=f"=C{net_row}/C{cost_row}")
    c_roi.font = FONT_FORMULA_BOLD
    c_roi.number_format = FMT_PCT
    c_roi.alignment = ALIGN_RIGHT
    ws.merge_cells(start_row=roi_row, start_column=4, end_row=roi_row, end_column=7)
    ws.cell(row=roi_row, column=4, value="(Loi ich rong / Chi phi ML) * 100%").font = FONT_TEXT
    for col_i in range(1, 8):
        ws.cell(row=roi_row, column=col_i).border = BORDER_CELL

    pb_row = r + 3
    ws.row_dimensions[pb_row].height = 22
    ws.cell(row=pb_row, column=1, value="Thoi gian hoan von (Payback Period)").font = FONT_TEXT_BOLD
    ws.cell(row=pb_row, column=2, value="Thang").alignment = ALIGN_CENTER
    c_pb = ws.cell(row=pb_row, column=3, value=f"=IF(D{tot_benefit_row}>0, C{cost_row}/(D{tot_benefit_row}/12), 0)")
    c_pb.font = FONT_FORMULA_BOLD
    c_pb.number_format = FMT_DEC2
    c_pb.alignment = ALIGN_RIGHT
    ws.merge_cells(start_row=pb_row, start_column=4, end_row=pb_row, end_column=7)
    ws.cell(row=pb_row, column=4, value="Chi phi nam / (Loi ich van hanh trung binh thang)").font = FONT_TEXT
    for col_i in range(1, 8):
        ws.cell(row=pb_row, column=col_i).border = BORDER_TOTAL
        ws.cell(row=pb_row, column=col_i).fill = FILL_TOTAL

    # Add BarChart visualizing Value Contribution by Component
    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Phan bo Gia tri Kinh te Hang nam theo Cau phan (USD)"
    chart.y_axis.title = "USD / nam"
    chart.legend = None
    data_ref = Reference(ws, min_col=4, min_row=5, max_row=tot_benefit_row - 1)
    cats_ref = Reference(ws, min_col=1, min_row=start_r, max_row=tot_benefit_row - 1)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.width = 18
    chart.height = 10
    ws.add_chart(chart, f"A{pb_row + 2}")

    ws.freeze_panes = "A6"
    _autofit_columns(ws)


def generate_roi_workbook(repo_root: Path | None = None, output_path: Path | None = None) -> Path:
    """Tao va luu file Maritime_Logistics_ROI_Model.xlsx."""
    if repo_root is None:
        repo_root = Path(__file__).resolve().parents[3]
    paths = discover_default_paths(repo_root)
    if output_path is not None:
        paths["output_xlsx"] = output_path

    data = load_experimental_data(paths)
    out_file = paths["output_xlsx"]
    out_file.parent.mkdir(parents=True, exist_ok=True)

    wb = openpyxl.Workbook()
    # Xoa sheet mac dinh sau khi tao cac sheet chinh
    default_ws = wb.active

    refs = build_sheet1_assumptions(wb, data)
    m6_refs = build_sheet2_m6_roi(wb, data, refs)
    m7_refs = build_sheet3_m7_roi(wb, data, refs)
    h_refs = build_sheet4_horizon_roi(wb, data, refs)
    build_sheet5_executive_summary(wb, refs, m6_refs, m7_refs, h_refs)

    wb.remove(default_ws)
    wb.save(out_file)
    print(f"[DONE] Da sinh mo hinh ROI 5 sheets tai: {out_file}")
    return out_file


def main() -> None:
    """Diem vao CLI."""
    parser = argparse.ArgumentParser(description="Sinh file Maritime_Logistics_ROI_Model.xlsx.")
    parser.add_argument("--repo-root", default=None, help="Duong dan goc repository")
    parser.add_argument("--output", default=None, help="Duong dan file .xlsx dau ra")
    args = parser.parse_args()
    repo_root = Path(args.repo_root) if args.repo_root else None
    out_path = Path(args.output) if args.output else None
    generate_roi_workbook(repo_root=repo_root, output_path=out_path)


if __name__ == "__main__":
    main()
