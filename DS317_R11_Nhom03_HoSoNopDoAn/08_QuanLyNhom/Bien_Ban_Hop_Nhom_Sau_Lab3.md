# Biên Bản Họp Nhóm - Nhóm 03 (DS317.R11) - Giai Đoạn Sau Lab 3 Đến Cuối Kỳ

> **Ghi chú:** Tài liệu dự thảo được chuẩn hóa từ mẫu `Mau_Bien_Ban_Hop_Nhom.md` của nhóm, ghi nhận các mốc ngày/giờ họp dự kiến theo tiến trình Git trên kho lưu trữ để phục vụ hoàn thiện hồ sơ `08_QuanLyNhom/` (chờ Nhóm trưởng Võ Đình Kiên xác nhận lại thời gian họp thực tế trước khi nộp chính thức).

---

## Phiên họp 1: Khởi động Đề tài & Kiểm toán Chất lượng Dữ liệu (BT1 - BT3)
- **Thời gian:** 20:00 - 21:30, ngày 07/11/2026 (bản nháp theo mốc BT1-BT3)
- **Hình thức:** Họp trực tuyến (Google Meet / Discord)
- **Thành viên tham dự:** 7/7 thành viên (Võ Đình Kiên, Đỗ Văn Lộc, Quách Tuấn Kiệt, Huỳnh Chí Kiên, Nguyễn Hữu Bảo Lộc, Lê Sỹ Liêm, Trần Hồng Lĩnh)
- **Nội dung chính:**
  - Thống nhất đề tài *Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo* sử dụng NOAA AIS 2025 + NOAA RTMA 2025, bối cảnh điều độ cầu bến cảng biển chuẩn IMO JIT Arrival.
  - Phân công triển khai BT1 - BT3, chuẩn hóa kiểm toán 6 chiều DAMA-DMBOK từ `208,622,888` dòng `RAW_18` (trích từ `320,776,922` dòng thô pre-split) sang `96,998,859` dòng `PREP_27`.
- **Kết luận / Giao việc:** Hoàn tất `DS317.R11_Nhom03_DeXuat.docx` và `Lab3_DS317.R11_Nhom03_ThuyetMinh.docx`; chốt phương án chia tập theo thời gian chống rò rỉ.

---

## Phiên họp 2: Chốt Giao thức Ablation Study & Chuyển sang Engine v2.1 (3 Seeds)
- **Thời gian:** 20:30 - 22:00, ngày 28/11/2026 (bản nháp theo mốc Engine v2.1)
- **Hình thức:** Họp trực tuyến (Google Meet / Discord)
- **Thành viên tham dự:** 7/7 thành viên (Võ Đình Kiên, Đỗ Văn Lộc, Quách Tuấn Kiệt, Huỳnh Chí Kiên, Nguyễn Hữu Bảo Lộc, Lê Sỹ Liêm, Trần Hồng Lĩnh)
- **Nội dung chính:**
  - Chuẩn hóa hoàn toàn giao thức `Zero-Leakage`: chia tách `80% Fit / 10% Val_ES / 10% Val_Cal` theo chuyến đi, bật `RECOVER_Q1_RAW_NANS = True`, cố định 3 hạt giống `SEEDS = [42, 100, 999]` trên `3-Fold Expanding Window` (`Q1->Q2`, `Q1-Q2->Q3`, `Q1-Q3->Q4`).
  - Xử lý cô lập biến giữa các module `M1..M8` và `C0..C3`, phân chia đều các notebook xuất mô hình (`CPU01..CPU35`, `GPU01..GPU14`) cho 7 thành viên chạy song song trên Kaggle.
- **Kết luận / Giao việc:** Toàn bộ 7 thành viên hoàn thành xuất đủ `49/49` notebook 3-seed trên Kaggle, nghiệm thu parity CPU vs GPU (`2,268` lượt).

---

## Phiên họp 3: Nghiệm thu SHAP (~3.48M dòng), Wilcoxon 35 Cặp, 5 Khoảng rời & Đóng gói Cuối kỳ
- **Thời gian:** 20:00 - 21:45, ngày 11/12/2026 (bản nháp theo mốc rà soát Đợt 1 & Đợt 2)
- **Hình thức:** Họp trực tuyến (Google Meet / Discord)
- **Thành viên tham dự:** 7/7 thành viên (Võ Đình Kiên, Đỗ Văn Lộc, Quách Tuấn Kiệt, Huỳnh Chí Kiên, Nguyễn Hữu Bảo Lộc, Lê Sỹ Liêm, Trần Hồng Lĩnh)
- **Nội dung chính:**
  - Rà soát kết quả sau RTMA `q1..q4` cho `C2_Plus_M4_M8` (`XGBoost MAE_All = 106.5993 +/- 3.3704h`, `CatBoost = 106.6108 +/- 3.4547h`) và `C3_Full_Log1p` (`XGBoost LE_168h MAE = 20.9445 +/- 0.3513h`, `R2 = 0.2211`; bảng 5 khoảng rời pre-RTMA `2026-12-10` `20.9209h`).
  - Nghiệm thu 24 lượt giải thích SHAP (~3.48M dòng Eval Fold 3), `21,924` dòng kiểm định Wilcoxon (`35` cặp x `7` mô hình x `9` lượt x `6` tầng, Holm-Bonferroni), và mở rộng hệ chuẩn đánh giá lên **5 khoảng thời gian rời** (`[0,24]h`, `(24,48]h`, `(48,72]h`, `(72,168]h`, `>168h`) kèm bộ hiệu chuẩn `M7+ E4_Asym_Norm_0.030_0.070`.
  - Chốt lộ trình 2 đợt đồng bộ: Đợt 1 (13/12) chuẩn hóa số liệu 5 khoảng rời, bút danh hóa `demo_sample_3000` (`Trip_Hash_ID`), đồng bộ BTVN BT1-BT5 và bản khai báo AI; Đợt 2 (15/12) tinh gọn Web Demo `app.py` (2 tab, zoom cụm cảng, `C3_Full_Log1p - XGBoost`), hoàn tất Báo cáo 7 Chương, Slide 10 phần, Video Demo và hồ sơ `08_QuanLyNhom/`.
- **Kết luận / Giao việc:** Chốt mốc bàn giao Đợt 1 trước `23:59 ngày 13/12/2026` và tổng hợp đóng gói Đợt 2 trước `23:59 ngày 15/12/2026`.

---

## Phiên họp 4: Rà soát Thực nghiệm Mở rộng Sau M7+ (Đợt 07 - Đợt 26) & Chốt Phân tầng Báo cáo
- **Thời gian:** 20:00 - 21:00, ngày 16/12/2026 (bản nháp theo mốc cập nhật `Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md`)
- **Hình thức:** Họp trực tuyến (Google Meet / Discord)
- **Thành viên tham dự:** 7/7 thành viên (Võ Đình Kiên, Đỗ Văn Lộc, Quách Tuấn Kiệt, Huỳnh Chí Kiên, Nguyễn Hữu Bảo Lộc, Lê Sỹ Liêm, Trần Hồng Lĩnh)
- **Nội dung chính:**
  - Nghiệm thu hoàn tất chuỗi thực nghiệm mở rộng sau `M7+` tới `Đợt 26` (`Đợt 24`: `81/81` NB xác lập cấu hình dẫn đầu 1-checkpoint `xgb_tpe_macro_hours` và trộn đa checkpoint `cat_tpe_disagreement_grouped_mix` / `xgb_tpe_two_checkpoint`; `Đợt 25`: `87/87` NB, `594` dòng Eval; `Đợt 26`: `99/99` NB Kaggle + tổng hợp offline = `3,735` dòng Eval, `0` lỗi SHA-256).
  - Thống nhất áp dụng chỉ đạo của giảng viên về ranh giới báo cáo: giữ nội dung chính trong khung `30-50` trang (tập trung `M7+`, `Đợt 24`, tóm lược đối chứng SOTA `Đợt 15-16` và tóm lược `Đợt 25-26`), chuyển toàn bộ bảng chi tiết `Đợt 07-23`, `Đợt 25-26` và thí nghiệm bị dừng `Đợt 20 (BATCH_SUSPENDED)` sang Phụ lục báo cáo.
  - Thống nhất giữ nguyên hồ sơ BTVN `BT1-BT5` và `Lab 3` đã đồng bộ theo mốc `Engine v2.1 (3 Seeds)`, không đồng bộ ngược `Đợt 07-26` vào các bài tập cũ.
- **Kết luận / Giao việc:** `TV01` và `TV02` thống nhất chốt cấu hình 1-checkpoint **`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Conformal`** (`Thực nghiệm 27`, ưu tiên độ chính xác khung `0-24h` phục vụ gọi hoa tiêu & tổ bốc xếp); `TV01` bàn giao bộ trọng số `.cbm` + `m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`, `TV02` hoàn tất tích hợp `demo_app/` (giao diện 3 tab tác nghiệp), đồng bộ `07_Demo/`, Chương 6 và quay video demo; `TV05`, `TV06`, `TV04`, `TV07`, `TV03` cập nhật tương ứng Báo cáo chính, Phụ lục, Slide Phần 6 và `README.md` theo đúng bảng phân công bổ sung.
