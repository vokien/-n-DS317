# Thư Mục Làm Việc Cá Nhân - Thành Viên 06 (Lê Sỹ Liêm)

## 1. Thông Tin Thành Viên
- **Họ và tên:** Lê Sỹ Liêm
- **Mã số sinh viên (MSSV):** `24520951`
- **Vai trò trong đồ án (`DS317.R11` - Chuẩn `Engine v2.1`, 3 Seeds `[42, 100, 999]`):** Chuyên viên phân tích 5 khoảng rời, Kiểm định thống kê `Wilcoxon-Holm`, Mô hình tài chính ROI & `M7+`, Đồng bộ `BT1/BT4`, Chương 2 (Cơ sở toán học), Chương 4, Chương 5, Phụ lục thực nghiệm mở rộng Đợt `07-26` & Nội dung Slide Phần `6` và `8`.
- **Tài liệu điều phối áp dụng:** [Phân công hoàn thiện BTVN và Đồ án cuối kỳ.md](../../00_Quan_Ly_Va_Tai_Lieu_Chung/Ph%C3%A2n%20c%C3%B4ng%20ho%C3%A0n%20thi%E1%BB%87n%20BTVN%20v%C3%A0%20%C4%90%E1%BB%93%20%C3%A1n%20cu%E1%BB%91i%20k%E1%BB%B3.md), [Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md](../../00_Quan_Ly_Va_Tai_Lieu_Chung/B%C3%A1o%20c%C3%A1o%20ki%E1%BB%83m%20to%C3%A1n%20s%E1%BB%91%20li%E1%BB%87u%20thi%E1%BA%BFu%20v%C3%A0%20b%E1%BA%A5t%20%C4%91%E1%BB%93ng%20b%E1%BB%99.md) và [Hướng dẫn cập nhật số liệu sau RTMA q1..q4.md](../../00_Quan_Ly_Va_Tai_Lieu_Chung/H%C6%B0%E1%BB%9Bng%20d%E1%BA%ABn%20th%C3%A0nh%20vi%C3%AAn%20c%E1%BA%ADp%20nh%E1%BA%ADt%20s%E1%BB%91%20li%E1%BB%87u%20b%C3%A1o%20c%C3%A1o%20sau%20RTMA%20q1..q4.md).

---

## 2. Danh Mục Sản Phẩm Đợt 1 (Đã Hoàn Thành & Đồng Bộ RTMA `q1..q4`)

- [x] **`TV06-D1-01` - Hệ thống phân tích 5 khoảng rời (`H1`, `H2a`, `H2b`, `H3`, `H4`) & Kiểm định `Wilcoxon-Holm`:**
  - Script xuất bảng: [`export_5horizons_tables.py`](time_group_analysis/export_5horizons_tables.py)
  - Các bảng CSV tổng hợp: [`summary_5horizons_best_by_module.csv`](time_group_analysis/summary_5horizons_best_by_module.csv), [`summary_5horizons_b0_vs_c3_7models.csv`](time_group_analysis/summary_5horizons_b0_vs_c3_7models.csv), [`summary_m7_plus_12strata_7models.csv`](time_group_analysis/summary_m7_plus_12strata_7models.csv), [`summary_wape_mase_stability_9runs.csv`](time_group_analysis/summary_wape_mase_stability_9runs.csv), [`wilcoxon_5horizons_executive_summary.csv`](statistical_tests/wilcoxon_5horizons_executive_summary.csv)
  - Báo cáo tổng hợp & bàn giao cho TV04/TV05/TV07: [`Phan_Tich_5_Khoang_Roi_Va_M7Plus_3Seeds.md`](time_group_analysis/Phan_Tich_5_Khoang_Roi_Va_M7Plus_3Seeds.md) và [`Tong_Hop_Kiem_Dinh_Wilcoxon_Holm_5KhoangRoi_M7Plus.md`](statistical_tests/Tong_Hop_Kiem_Dinh_Wilcoxon_Holm_5KhoangRoi_M7Plus.md) *(ghi rõ ranh giới `pre-RTMA 2026-12-10` cho `benchmark_5horizons/` & `m7_plus_summary_12strata.csv`)*
- [x] **`TV06-D1-02` - Mô hình Tài chính & ROI 5 Khoảng Rời + `M7+ Exp_Berth_Cost_USD`:**
  - Mã nguồn: [`build_roi_model.py`](roi_model/build_roi_model.py)
  - Bảng tính Excel (đồng bộ 4 bản): [`Maritime_Logistics_ROI_Model_3Seeds.xlsx`](roi_model/Maritime_Logistics_ROI_Model_3Seeds.xlsx), [`Maritime_Logistics_ROI_Model.xlsx`](roi_model/Maritime_Logistics_ROI_Model.xlsx), bản sao tại `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/` và `DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/`
  - Hướng dẫn đọc nhanh: [`Huong_Dan_Doc_Mo_Hinh_ROI.md`](roi_model/Huong_Dan_Doc_Mo_Hinh_ROI.md)
- [x] **`TV06-D1-03` - Bổ sung `49` dòng `M7+ Safe Conformal` vào `experiment_log.csv` (`303 -> 352` dòng sau RTMA `q1..q4`):**
  - Script: [`update_experiment_log_m7plus.py`](time_group_analysis/update_experiment_log_m7plus.py)
  - Tệp nhật ký đồng bộ: [`06_Results/experiment_log.csv`](../../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/experiment_log.csv) và [`05_Output_Cac_Notebook/experiment_log.csv`](../../05_Output_Cac_Notebook/experiment_log.csv)
- [x] **`TV06-D1-04` - Đồng bộ ngược `BT1/Bước 3`, 3 tệp `BT4` (+ PDF `3` trang) & Khai báo sử dụng AI mục `3.6`:**
  - [`BT1/Bước 3 - Chuyển bài toán nghiệp vụ thành bài toán KPDL.docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/B%C6%B0%E1%BB%9Bc%203%20-%20Chuy%E1%BB%83n%20b%C3%A0i%20to%C3%A1n%20nghi%E1%BB%87p%20v%E1%BB%A5%20th%C3%A0nh%20b%C3%A0i%20to%C3%A1n%20KPDL.docx)
  - [`BT4/Liệt kê các độ đo đánh giá...docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/Li%E1%BB%87t%20k%C3%AA%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20v%C3%A0%20x%C3%A1c%20%C4%91%E1%BB%8Bnh%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20d%E1%BB%B1%20ki%E1%BA%BFn%20s%E1%BB%AD%20d%E1%BB%A5ng.docx) và bản [`.pdf`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/Li%E1%BB%87t%20k%C3%AA%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20v%C3%A0%20x%C3%A1c%20%C4%91%E1%BB%8Bnh%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20d%E1%BB%B1%20ki%E1%BA%BFn%20s%E1%BB%AD%20d%E1%BB%A5ng.pdf)
  - [`BT4/Kịch bản thực nghiệm.docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/K%E1%BB%8Bch%20b%E1%BA%A3n%20th%E1%BB%B1c%20nghi%E1%BB%87m.docx)
  - [`BT4/Kế hoạch giám sát mô hình.docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/K%E1%BA%BF%20ho%E1%BA%A1ch%20gi%C3%A1m%20s%C3%A1t%20m%C3%B4%20h%C3%ACnh.docx)
  - Khai báo AI mục `3.6`: [`Khai_Bao_Su_Dung_AI_TV06_LeSyLiem.md`](Khai_Bao_Su_Dung_AI_TV06_LeSyLiem.md) và [`.docx`](Khai_Bao_Su_Dung_AI_TV06_LeSyLiem.docx)

---

## 3. Danh Mục Sản Phẩm Đợt 2 (Đã Hoàn Thành - Chuẩn Sau RTMA `q1..q4`)

- [x] **`TV06-D2-01` - Chương 2: Cơ sở toán học (`7` mô hình, `log1p`, `Quantile`, `M6`, `M7/M7+`, `WAPE/MASE`, `Wilcoxon-Holm`):**
  - [`report_drafts/Chuong_02_Co_So_Toan_Hoc_M6_M7.md`](report_drafts/Chuong_02_Co_So_Toan_Hoc_M6_M7.md) và [`.docx`](report_drafts/Chuong_02_Co_So_Toan_Hoc_M6_M7.docx)
- [x] **`TV06-D2-02` - Chương 4: Phương pháp đề xuất (`5` khoảng rời, độ đo, `Optuna TPE`, `disagreement_grouped_mix`, `CatBoost quantile_log`):**
  - [`report_drafts/Chuong_04_Phuong_Phap_De_Xuat.md`](report_drafts/Chuong_04_Phuong_Phap_De_Xuat.md) và [`.docx`](report_drafts/Chuong_04_Phuong_Phap_De_Xuat.docx)
- [x] **`TV06-D2-03` - Chương 5 phần TV06 & Phụ lục thực nghiệm mở rộng Đợt `07-26`:**
  - Chương 5 (`M7/M7+`, `C0-C3`, `5` khoảng rời, `Wilcoxon-Holm`, `CV%`, `ROI`, không cộng dồn `M7/M7+`): [`report_drafts/Chuong_05_M7_C0C3_5Khoang_KiemDinh_ROI.md`](report_drafts/Chuong_05_M7_C0C3_5Khoang_KiemDinh_ROI.md) và [`.docx`](report_drafts/Chuong_05_M7_C0C3_5Khoang_KiemDinh_ROI.docx)
  - Phụ lục thực nghiệm mở rộng Đợt `07-26`: [`report_drafts/Phu_Luc_Thuc_Nghiem_Mo_Rong_Dot07_26.md`](report_drafts/Phu_Luc_Thuc_Nghiem_Mo_Rong_Dot07_26.md) và [`.docx`](report_drafts/Phu_Luc_Thuc_Nghiem_Mo_Rong_Dot07_26.docx)
- [x] **`TV06-D2-04` - Nội dung Slide Phần `6` & Phần `8` bàn giao TV07:**
  - [`Noi_Dung_Slide_Phan_6_va_8.md`](Noi_Dung_Slide_Phan_6_va_8.md) (`4` slide Phần `6` + `2` slide Phần `8`, gắn nhãn `[Cốt lõi]`/`[Tùy chọn]`, lời dẫn tiếng Việt dễ hiểu)
