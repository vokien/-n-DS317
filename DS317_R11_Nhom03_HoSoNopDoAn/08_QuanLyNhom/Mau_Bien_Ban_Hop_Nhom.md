# Mẫu Biên Bản Họp Nhóm - Nhóm 03 (DS317.R11)

> **Lưu ý:** Mẫu ghi nhận các mốc công việc thực tế trong kho lưu trữ. ĐẠI CA vui lòng bổ sung ngày/giờ họp cụ thể và thành viên tham dự từng buổi.

---

## Phiên họp 1: Khởi động Đề tài & Kiểm toán Chất lượng Dữ liệu (BT1 - BT3)
- **Thời gian:** `[Cần ĐẠI CA điền ngày/giờ họp thực tế]`
- **Hình thức:** `[Online / Trực tiếp]`
- **Thành viên tham dự:** `[Cần ĐẠI CA xác nhận 7/7 hoặc danh sách cụ thể]`
- **Nội dung chính:**
  - Chốt đề tài Dự báo ETA tàu biển (NOAA AIS 2025 + RTMA 2025), bài toán nghiệp vụ tại Cảng LA/LB.
  - Phân công BT1-BT3, kiểm toán 6 chiều DAMA-DMBOK từ `208,622,888` dòng `RAW_18` sang `96,998,859` dòng `PREP_27`.
- **Kết luận / Giao việc:** Hoàn tất `DS317.R11_Nhom03_DeXuat.docx` và `Lab3_DS317.R11_Nhom03_ThuyetMinh.docx`.

## Phiên họp 2: Chốt Giao thức Ablation Study & Chuyển sang Engine v2.1 (3 Seeds)
- **Thời gian:** `[Cần ĐẠI CA điền ngày/giờ họp thực tế]`
- **Hình thức:** `[Online / Trực tiếp]`
- **Thành viên tham dự:** `[Cần ĐẠI CA xác nhận]`
- **Nội dung chính:**
  - Chuẩn hóa Zero-Leakage: tách `80/10/10` (`Fit / Val_ES / Val_Cal`) theo `trip_id`, khôi phục NaN gốc Q1, cố định 3 hạt giống `SEEDS = [42, 100, 999]` trên 3-Fold Expanding Window.
  - Vá lỗi cô lập giữa các module `M1..M8`, phân bổ 49 notebook xuất model (`CPU01..CPU35`, `GPU01..GPU14`) lên Kaggle.
- **Kết luận / Giao việc:** Chạy đủ 49/49 notebook 3-seed, kiểm tra parity CPU vs GPU (`2,268` lượt).

## Phiên họp 3: Nghiệm thu SHAP (~3.48M dòng), Wilcoxon 35 cặp & Đóng gói Hồ sơ Cuối kỳ
- **Thời gian:** `[Cần ĐẠI CA điền ngày/giờ họp thực tế]`
- **Hình thức:** `[Online / Trực tiếp]`
- **Thành viên tham dự:** `[Cần ĐẠI CA xác nhận]`
- **Nội dung chính:**
  - Tổng hợp kết quả sau RTMA `q1..q4` cho `C2_Plus_M4_M8` (`XGBoost MAE_All = 106.5993 ± 3.3704h`, `CatBoost = 106.6108 ± 3.4548h`) và `C3_Full_Log1p` (`XGBoost LE_168h MAE = 20.9445 ± 0.3513h`, `R2 = 0.2211`).
  - Hoàn tất 24 lượt SHAP trên ~3.48M dòng Eval Fold 3 và 21,924 dòng kiểm định Wilcoxon (35 cặp x 7 mô hình x 9 lượt x 6 tầng, Holm-Bonferroni).
  - Rà soát đồng bộ toàn kho 3-seed, cập nhật Web Demo Streamlit (`demo_app/`) và chuẩn bị Báo cáo (`01_BaoCao/`), Slide (`02_Slides/`), Video Demo (`07_Demo/`).
- **Kết luận / Giao việc:** `[Cần ĐẠI CA điền mốc hạn nộp bài]`
