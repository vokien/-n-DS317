# Nhận xét kiểm tra chéo - TV05: Nguyễn Hữu Bảo Lộc (24520983)

## 1. Phản hồi 3 mục Bảo Lộc nhờ kiểm chéo (từ Trần Hồng Lĩnh - TV07)

1. **M6 trong `ThuyetMinh` (trang 7) - Khớp 100%:**
   - Các số `w = 1 + alpha`, `alpha = 2.5`, CatBoost `Under_pct: 49.91% -> 40.73%`, `AsymCost(w=2.5): 177,348.21 -> 169,712.74` (giảm `4.31%` so với `V0c`) khớp hoàn toàn với báo cáo M6 và CSV gốc.
   - *Lưu ý diễn đạt:* Ghi rõ đây là kết quả **tầng toàn tập (`All`)** và phân biệt `w_early = 1 + alpha = 3.5` (trọng số **huấn luyện** của `V3_a2.5`) với `AsymCost(w=2.5)` (độ đo **đánh giá** cố định `w = 2.5`) để tránh hiểu nhầm.

2. **`BT4 - Phân loại phương thức học của các thuật toán dự kiến.docx` - Cần sửa cả 2 chỗ:**
   - Lưới `alpha` ở M6: xác nhận đúng là **`{0.0, 0.5, 1.0, 1.5, 2.0, 2.5}`** (6 mức: `V0c_a0.0`, `A0.5_a0.5`, `V1_a1.0`, `V2_a1.5`, `A2.0_a2.0`, `V3_a2.5`).
   - Số biến thể: **`35 biến thể độc lập (49 notebook xuất model 3-seed)`** là đúng cho bộ `B0, M1-M8, C1-C3` (`36` cấu hình gốc khi tách `M7_Global`/`M7_Adaptive`), nhưng cần **bỏ cụm cũ `B0 & M1-M7 (13 biến thể/Runner)`** và bổ sung **`+ 7 biến thể M7+ Safe Conformal`** (tổng `43` cấu hình trên `benchmark_5horizons`).

3. **Số liệu đồng bộ Slides & Kịch bản Lab 3 - Khớp 100%:**
   - Đã khớp: `96,998,859` dòng `PREP_27` (`72,806,385` Q1-Q3 + `24,192,474` Q4), `102,050` chuyến, `11,632` tàu; `Engine v2.1`, `7` mô hình, `3 seeds x 3 folds`, 5 khoảng rời `H1 / H2a / H2b / H3 / H4`; đã loại bỏ các số cũ (`15.79h`, `80.78M`, `<= 6.0h`, `+-14.09h`, `24-72h`).

---

## 2. Các điểm còn tồn đọng cần hoàn thiện (chỉ nêu mục có vấn đề)

- **Output `DS317_03` (`05_Output_Cac_Notebook/03_DS317_03_Kiem_Chung_Dac_Trung/`):** Hiện trống (chỉ có `.gitkeep`), notebook `DS317_03` không còn output thực thi -> cần bổ sung kết quả hoặc ghi chú rõ đã gộp output sang `06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/TASK03*`.
- **Kaggle `GPU10` (`pull_inventory_49_notebooks.md`):** Trạng thái trên Kaggle báo `ERROR` (dù đã kéo 114 file) -> cần kiểm tra/xác nhận đủ artifacts không lỗi.
- **Báo cáo M5 (`BaoCao_M5.docx`):** Nội dung phân tích còn ngắn và **chưa có bảng phân rã 5 khoảng rời (`H1..H4`)** theo yêu cầu `TV05-D1-03`.
- **Khai báo AI (`Ban_Khai_Bao_Su_Dung_AI.md/.docx`):** Mới có `1/7` thành viên, mục `3.1` còn sót placeholder `[Bảo Lộc xác nhận lại...]`, `[ ]` -> cần xóa sạch placeholder và đôn đốc gom đủ 7/7 thành viên.
- **Pháp lý & Đạo đức AI (`nghien_cuu_phap_ly_nguon.md`):** Sửa 7 dấu gạch ngang dài sang `-` ASCII; phối hợp chốt dứt điểm lỗi lộ `mmsi`/`trip_id` và thuật ngữ `"bút danh hóa"`.
- **Đồng bộ BTVN (`BT1`, `BT3`, `BT4`) & Sản phẩm chốt cuối kỳ (Mốc 15/12):**
  - Rà soát lại trên bản mới nhất để chắc chắn đã sạch: lỗi copy-paste PA1->PA2/PA3 & `Q1 0% missing` (`BT1/Bước 4`), `DS317.P11` & `"ẩn danh"` & `.pdf` (`BT1/DeXuat`), sheet Bảo Lộc (`BT1/Bước 1.xlsx`), tên Khoa & tổng `100.00%` (`BT3/PhanCong`), `17` typo `Engine v2.1 (3 seeds).1` (`BT4/Phân loại...`).
  - Hoàn thiện đúng hạn Mốc 15/12: **Chương 2 (SOTA)**, **Chương 7** và **tổng biên tập Báo cáo 7 Chương (`.docx` & `.pdf`)**.
