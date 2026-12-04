# 06 - Kết Quả Thực Nghiệm & Bảng Số Liệu Đo Lường (`06_Results/`)

Thư mục này là kho dữ liệu thực nghiệm trung tâm của toàn bộ hồ sơ nộp đồ án **DS317 - Khai phá dữ liệu trong doanh nghiệp** của **Nhóm 03 (Lớp DS317.R11)**. Mọi bảng số liệu đánh giá, độ đo lỗi, kết quả kiểm định thống kê và biểu đồ phân tích chính thức đều được đồng bộ và lưu trữ tại đây.

---

## 1. Cấu Trúc 4 Phân Hệ Kết Quả Thực Nghiệm

```text
06_Results/
├── Baseline_Ridge/      <- 1 bảng CSV đo lỗi của mô hình cơ sở Baseline Ridge
├── Runner_v2/           <- 84 bảng CSV số liệu thực nghiệm chính thức Engine v2 (Runner 1 & Runner 2)
├── DAMA_26_Dac_Trung/   <- 29 tệp số liệu & biểu đồ kiểm toán 6 chiều chất lượng dữ liệu DAMA
├── BTVN_TongHop/        <- 102 tệp bảng biểu, biểu đồ kiểm kê dữ liệu 3 phiên bản & BTVN
└── README.md
```

---

## 2. Bảng Thống Kê Chi Tiết Các Tệp Kết Quả

| Phân hệ kết quả | Số lượng tệp | Định dạng | Nội dung chính và Vai trò trong Báo cáo |
| :--- | :---: | :---: | :--- |
| **`Baseline_Ridge/`** | 1 tệp | CSV | `benchmark_results_raw_complete_case.csv`: Mốc đối chuẩn tối thiểu trên tập dữ liệu thô (`Dummy_Median_RawCC`: $MAE = 152.09h$, $RMSE = 288.99h$; `Ridge_Alpha1_RawCC`: $MAE = 175.34h$, $RMSE = 280.74h$, $N_{\text{test}} = 44,348,487$). Trích dẫn tại **Mục 5.1 Báo cáo**. |
| **`Runner_v2/`** | **84 tệp** | CSV | **Trọng tâm của đồ án (Engine v2):** Bao gồm đầy đủ kết quả của 7 mô hình x 26 biến thể x 3 Fold (13 biến thể/Runner) từ cả Runner 1 (42 CSV: `00_baseline_*`, `m1_*`, `m2_*`, `m3_*`, `runner1_master_*`) và Runner 2 (42 CSV: `m4_*`, `m5_*`, `m6_*`, `m7_*`, `runner2_master_*`). Trích dẫn tại **Mục 5.2 - 5.5 Báo cáo**. |
| **`DAMA_26_Dac_Trung/`** | **29 tệp** | CSV / PNG | Bảng tổng hợp điểm 6 chiều DAMA (`DAMA/dama_comparison_raw_vs_prep27.csv`), từ điển 27 thuộc tính (`DICTIONARY/`), tương quan Pearson $r = +0.35068$ full & Spearman $\rho = +0.62287$ mẫu (`CORRELATION/`), kiểm định ràng buộc (`VALIDATION/`) và 6 biểu đồ (`CHARTS/`). Trích dẫn tại **Chương 3 Báo cáo** và tích hợp trên Web Demo. |
| **`BTVN_TongHop/`** | **86 tệp** | CSV / PNG / JSON / MD | 52 bảng CSV đối chuẩn 3 phiên bản dữ liệu (`RAW18`, `Base22`, `Prep27`) (đã dọn 7 CSV DAMA Bộ A cũ), 24 biểu đồ PNG trực quan hóa, 8 tệp JSON, 2 tệp MD (`DAMA/README.md` và `REPORTS/Muc_6_5_6_6.md`). Trích dẫn tại **BTVN BT1-BT5 và Phụ lục Báo cáo**. |
| **TỔNG CỘNG** | **200 tệp** | - | **158 CSV, 30 PNG, 9 JSON, 2 MD, 1 TXT trong 4 phân hệ (chưa tính README gốc thư mục)** |

---

## 3. Bản Đồ Tra Cứu Số Liệu Cốt Lõi cho Thành Viên Viết Báo Cáo

Khi soạn thảo các mục phân tích trong Báo cáo Đồ án Cuối kỳ và Slide, các thành viên tra cứu trực tiếp theo bảng dưới đây:

- **Bảng tổng hợp đối chuẩn 7 mô hình:** Mở tệp `Runner_v2/runner2_master_summary.csv` và `Runner_v2/runner2_master_horizons.csv`.
- **Số liệu mô hình tốt nhất trên tầng hữu dụng (`Runner_v2/runner2_master_summary.csv`):**
  - Tầng $\le 168.0$ giờ (`LE_168h`): `XGBoost` (`M5_Selection T1_all20_log1p`) đạt $MAE = 21.6383h$, $RMSE = 37.1509h$, $R^2 = 0.1754$ ($MAE$ toàn cục `All` = `113.0314h`); `CatBoost` (`M5_Selection T1_all20_log1p`) đạt $MAE = 21.7041h$, $RMSE = 37.2420h$, $R^2 = 0.1712$ (`All MAE = 113.4404h`); `LightGBM` (`M5_Selection ST2_mi12_log1p`) đạt $MAE = 21.7363h$, $RMSE = 37.1702h$, $R^2 = 0.1747$.
- **Số liệu kiểm định giả thuyết ý nghĩa thống kê:** Chạy script [`DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py`](../03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py) để xuất các giá trị $p-value$ so sánh với Baseline B0.
- **Số liệu độ đo mất mát bất đối xứng (M6):** Tra cứu tại `Runner_v2/m6_asymloss_*_summary.csv` (trên `LightGBM`, `Underprediction_pct` giảm từ `48.89%` (`V0c`) xuống `41.17%` (`V3`) ở tầng `All` và `36.91% -> 27.71%` ở `LE_168h`; trên `CatBoost`, giảm từ `50.60%` (`V0c`) xuống `40.78%` (`V3`) ở `All` và `39.10% -> 27.52%` ở `LE_168h`).
- **Số liệu độ phủ Conformal Prediction (M7):** Tra cứu tại `Runner_v2/m7_intervals_m7_adaptive_summary.csv` ghi nhận độ phủ thực tế $PICP_{90}$ ở tầng `LE_168h` đạt `88.78% - 89.07%` (PatchTST/Bi-LSTM/TFT; kiểm tra chi tiết 7 mô hình trong file CSV).

---

## 4. Quy Chuẩn Đồng Bộ và Bảo Toàn Tính Toàn Vẹn

Thư mục này được đồng bộ tự động từ [`05_Output_Cac_Notebook/`](../../05_Output_Cac_Notebook/README.md) bằng lệnh:

```bash
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py
```
