# Bàn Giao Trọng Số & Số Liệu Demo: `CatBoost · quantile_log`

- **Người bàn giao:** Võ Đình Kiên (`DinhKien`)
- **Người nhận:** Đỗ Văn Lộc (`TV02` - Phụ trách Chương trình Demo)
- **Tên đầy đủ cấu hình:** `C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p)` (nhãn ngắn: `CatBoost · quantile_log`)
- **Key cấu hình trong `demo_app/config.yaml`:** `c3_full_catboost_quantile`
- **Tác vụ:** Thực nghiệm 27 ([27_CatBoost_Quantile_Demo_Export](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/27_CatBoost_Quantile_Demo_Export/summarize_exp27.py)) - huấn luyện chuẩn 3-Seed (`42, 100, 999`) trên `C3 Full` (`57` đặc trưng, `M2/M3/M4/M8`) với hàm mất mát `Quantile:alpha=0.5` trên `log1p(Target_Hours)`, kèm bộ hiệu chuẩn `M7+` riêng cho phần dư Quantile.

---

## 1. Vị Trí Trọng Số, Tiền Xử Lý & Bộ Hiệu Chuẩn Đã Cấp

Tất cả tệp nhẹ (`<= 1.18 MB/tệp`, không vượt ngưỡng GitHub) đã được đặt đúng chuẩn ở cả `05_Model/` và `demo_app/saved_models/`:

- **Trọng số suy luận Demo (Seed 42 - Fold 3, Eval `Q4`):**
  - `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/saved_models/combined_modules_c3_quantile_log_Fold_3_CatBoost.cbm` (`1,236,416` bytes)
  - `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/10_Combined_Enrichment/Ket_Hop_Module_3Seeds/saved_models/seed_42/combined_modules_c3_quantile_log_Fold_3_CatBoost.cbm`
- **Metadata 57 đặc trưng (`target_mode="log1p"`, `smearing_factor=1.0`, `is_custom_objective=false`):**
  - `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/10_Combined_Enrichment/Ket_Hop_Module_3Seeds/parameters/seed_42/combined_modules_c3_quantile_log_Fold_3_CatBoost_meta.json`
  - Đã lưu đủ trọn bộ `9` tệp `.cbm` và `9` tệp `_meta.json` cho cả `Fold_1..3` × `seed_{42,100,999}` tại `05_Model/.../Ket_Hop_Module_3Seeds/`.
- **Bộ tiền xử lý M2/M8 (`preprocessors.joblib` cho Fold 1..3 Seed 42):**
  - `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/saved_models/combined_modules_c3_quantile_log_Fold_3_preprocessors.joblib` (`325,008` bytes)
  - `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/10_Combined_Enrichment/Ket_Hop_Module_3Seeds/parameters/seed_42/combined_modules_c3_quantile_log_Fold_{1,2,3}_preprocessors.joblib`
- **Bộ hiệu chuẩn Conformal `M7+` riêng cho `CatBoost · quantile_log` (KHÔNG ghi đè `m7_plus_demo_calibrator_seed42_fold3.joblib` của nhánh MSE):**
  - `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/saved_models/m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib` (`598,060` bytes)
  - `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/parameters/m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`

---

## 2. Kết Quả Đánh Giá 3-Seed Trên 3 Fold (`eval_sha256` khớp 100%)

Trung bình đều 3 seed (`42, 100, 999`) trên tập `Eval` (đơn vị MAE: **giờ**):

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` | 4.138 | 14.099 | 25.673 | 56.519 | 20.876 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` | 3.379 | 12.563 | 23.735 | 56.410 | 19.600 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` | 3.295 | 13.309 | 25.210 | 55.955 | 20.272 |

---

## 3. Chỉ Số Chi Tiết Trọng Số Demo (`Seed 42 - Fold 3`, `Q4`) & Conformal M7+

Trích từ `strata12_conformal.csv` (`Seed=42, Fold=Fold_3`):

| Chế độ Conformal | Phân tầng | MAE (h) | MedAE (h) | $R^2$ | Within 3h | PICP (%) | MPIW (h) | Winkler (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `E4_Asym_Norm_0.030_0.070` | `All` | 102.604 | 13.242 | -0.0010 | 27.61% | 90.19% | 446.40 | 989.98 |
| `E4_Asym_Norm_0.030_0.070` | `LE_168h` | 20.209 | 7.259 | 0.2534 | 34.30% | 96.53% | 361.52 | 366.31 |
| `E4_Asym_Norm_0.030_0.070` | `H1_LE_24h` | 3.264 | 1.397 | 0.3260 | 66.63% | 95.40% | 209.14 | 211.30 |
| `E4_Asym_Norm_0.030_0.070` | `H2a_24_48h` | 12.834 | 9.732 | -4.7780 | 18.61% | 97.52% | 348.00 | 350.47 |
| `E4_Asym_Norm_0.030_0.070` | `H2b_48_72h` | 25.157 | 22.886 | -19.2004 | 9.20% | 97.69% | 438.64 | 441.74 |
| `E4_Asym_Norm_0.030_0.070` | `H3_72_168h` | 54.421 | 48.431 | -5.5988 | 4.45% | 97.02% | 603.56 | 616.11 |
| `E4_Asym_Norm_0.030_0.070` | `H4_GT_168h` | 437.811 | 285.420 | -1.3482 | 0.41% | 64.41% | 791.72 | 3527.25 |
| `E0_M7_Adaptive` | `LE_168h` | 20.209 | 7.259 | 0.2534 | 34.30% | 94.21% | 976.49 | 990.28 |
| `E0_M7_Adaptive` | `H1_LE_24h` | 3.264 | 1.397 | 0.3260 | 66.63% | 91.59% | 874.87 | 880.10 |

---

## 4. Tích Hợp Vào `demo_app` & Kiểm Chứng Trên `demo_sample_3000.parquet`

- Đã khai báo candidate `c3_full_catboost_quantile` trong [config.yaml](../03_SourceCode/demo_app/config.yaml) và bổ sung hỗ trợ `calibrator_rel` / `calibrator_name` theo từng candidate trong [model_inference.py](../03_SourceCode/demo_app/components/model_inference.py) (các mô hình cũ vẫn dùng mặc định `m7_plus_demo_calibrator_seed42_fold3.joblib`, không ảnh hưởng tương thích ngược).
- Kết quả chạy kiểm chứng trực tiếp `predict_eta_hours()` trên `3,000` dòng của [demo_sample_3000.parquet](../04_Data/demo_sample_3000.parquet):
  - `operational_mode=True` (`M7+ E4_Asym_Norm (CatBoost)`): chế độ `real_weights`, thời gian `781.5 ms`, `0` NaN, `Conformal_Lower_h <= Pred_Hours <= Conformal_Upper_h` đạt `100%`, `H1 <= 24h MAE = 0.26h`, `<= 168h MAE = 22.27h`, `Cov <= 168h = 99.23%`, `MPIW <= 168h = 300.45h`.
  - `operational_mode=False` (`E0_M7_Adaptive (CatBoost)`): `332.9 ms`, `Cov <= 168h = 96.03%`, `MPIW <= 168h = 930.09h`.
- **Ghi chú cho Văn Lộc:** Nếu muốn chọn `c3_full_catboost_quantile` làm mô hình mở đầu mặc định khi khởi chạy Streamlit, chỉ cần đổi `models.default_key: "c3_full_catboost_quantile"` trong [config.yaml](../03_SourceCode/demo_app/config.yaml). Lưu ý giữ nguyên hai tệp calibrator tách biệt (`m7_plus_demo_calibrator_seed42_fold3.joblib` cho MSE và `m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib` cho Quantile) vì cả hai dùng cùng khóa `"CatBoost"` trong `conformal_states`.
