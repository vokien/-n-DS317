# TÁI LẬP VÀ TINH CHỈNH CÁC MÔ HÌNH TỪ BÀI BÁO NỀN TẢNG TRÊN TẬP Q1 (`Optuna Q1`)

- **Nguồn thực nghiệm Kaggle:** [`tuankietquach/run-kichbang`](https://www.kaggle.com/code/tuankietquach/run-kichbang/output?scriptVersionId=380628495)
- **Mã nguồn:** [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb)
- **Dữ liệu output gốc:** [`05_Output_Cac_Notebook/12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](../05_Output_Cac_Notebook/12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md) (đã đồng bộ sang [`DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/)).

---

## 1. Mục Đích & Phạm Vi Đối Chiếu

Thực nghiệm này tái lập các kiến trúc học máy và học sâu đại diện từ các công trình liên quan về dự báo ETA hàng hải trên chính bộ dữ liệu **NOAA AIS 2025** của nhóm (Quý 1 `Q1`, `2,500` chuyến hành trình, `20` đặc trưng nền tảng `BASELINE_20_FEATURES`, khôi phục NaN gốc Q1 `mode=from_01_raw_18_unfiltered`), kết hợp tìm kiếm siêu tham số tự động bằng **Optuna** (`25` trials/mô hình, `seed = 42`, thiết bị `CPU`).

### Ánh xạ 9 mô hình với các bài báo nền tảng
1. **Nhóm Tabular SOTA:** `LightGBM`, `XGBoost`, `CatBoost`, `RandomForest` (tái lập họ mô hình cây trong Pani và cs., 2015; Kolley và cs., 2023; Chu và cs., 2025).
2. **Nhóm Ensemble SOTA:** `Stacked_Ensemble_GBDT` sử dụng meta-learner `RidgeCV` kết hợp dự báo Out-Of-Fold của `LightGBM`, `XGBoost` và `CatBoost` (tái lập ý tưởng stacking trong Chu và cs., 2025; trọng số thu được `[0.258, 0.815, 0.457]`).
3. **Nhóm Deep Learning SOTA (`seq_len = 12`, tối đa `15` epochs, `patience = 3`):**
   - `VATP_CNN_Attn_LSTM`: 1D-CNN + Additive Attention + Dropout + LSTM (tái lập kiến trúc VATP của Abdi & Amrit, 2024).
   - `BiLSTM_Attention`: Bidirectional LSTM + Temporal Attention (Guan và cs., 2024).
   - `TCN`: Temporal Convolutional Network với các tầng giãn nở `dilation = 2^i` (El Mekkaoui và cs., 2023).
   - `GRU`: Gated Recurrent Unit sequence regressor (El Mekkaoui và cs., 2023).

---

## 2. Giao Thức Tách Dữ Liệu & Mức Hoàn Thành Optuna

- **Phân tách theo nguyên chuyến sắp theo `ata_time` (`ATA_trip_70_15_15`):**
  - `Fit`: `2,075,002` dòng (`1,750` trips) — Fit `SimpleImputer(strategy='median')` và `StandardScaler` chỉ trên tập này (Zero-Leakage).
  - `Val_ES`: `512,951` dòng (`375` trips) — Dùng cho early stopping.
  - `Val_Optuna`: `605,995` dòng (`375` trips) — Dùng làm mục tiêu tối ưu Optuna (`MAE`) và xuất bảng tổng hợp.
- **Thống kê trial trong `optuna_sota_q1.db`:**
  - `sota_q1_LightGBM`: `25` trials (`25` COMPLETE), best trial MAE = `131.5928h`.
  - `sota_q1_XGBoost`: `25` trials (`25` COMPLETE), best trial MAE = `131.7124h`.
  - `sota_q1_CatBoost`: `25` trials (`25` COMPLETE), best trial MAE = `132.7468h`.
  - `sota_q1_RandomForest`: `26` trials (`25` COMPLETE, `1` FAIL do khôi phục), best trial MAE = `133.5412h`.
  - `sota_q1_VATP_CNN_Attn_LSTM`: `27` trials (`17` COMPLETE, `8` PRUNED, `2` FAIL), best trial MAE = `123.5904h` (lưu ý `trial_values` nhỏ nhất trong DB ở trial PRUNED là `119.7268h`, nhưng giá trị chọn từ trial COMPLETE tốt nhất là `123.5904h`; sau khi refit đầy đủ trên `Val_Optuna` đạt `125.7029h`).
  - `sota_q1_BiLSTM_Attention`: `28` trials (`21` COMPLETE, `4` PRUNED, `3` FAIL), best COMPLETE trial MAE = `128.0760h`.
  - `sota_q1_TCN`: `25` trials (`8` COMPLETE, `17` PRUNED), best COMPLETE trial MAE = `125.7953h`.
  - `sota_q1_GRU`: `26` trials (`19` COMPLETE, `6` PRUNED, `1` FAIL), best COMPLETE trial MAE = `128.5502h`.

---

## 3. Kết Quả Đo Lường & Siêu Tham Số Tốt Nhất (`optuna_sota_summary.csv` & `best_hyperparams_sota_q1.json`)

| Nhóm | Mô hình | Refit/Eval (`Sec`) | `MAE` (h) | `RMSE` (h) | $R^2$ | `AsymCost (w=2.5)` | Bộ siêu tham số tốt nhất (Optuna) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `DL_SOTA` | `VATP_CNN_Attn_LSTM` | `1,632.42` | **125.7029** | `286.1190` | `0.2774` | `198,691.51` | `cnn_ch=128`, `kernel_size=3`, `lstm_hidden=64`, `num_layers=2`, `dropout=0.1113`, `lr=0.00161`, `wd=6.70e-5` |
| `DL_SOTA` | `TCN` | `1,183.47` | `130.2105` | `289.0592` | `0.2625` | `201,025.01` | `channels=64`, `kernel_size=3`, `num_levels=2`, `dropout=0.1575`, `lr=0.00039`, `wd=5.32e-4` |
| `Tabular_SOTA` | `LightGBM` | `66.10` | `131.5928` | `277.1435` | `0.3221` | `186,702.12` | `lr=0.02979`, `num_leaves=102`, `max_depth=10`, `min_child=76`, `subsample=0.6617`, `colsample=0.7195` |
| `Tabular_SOTA` | `XGBoost` | `93.15` | `131.7124` | `281.3729` | `0.3012` | `192,455.08` | `lr=0.01876`, `max_depth=10`, `min_child_weight=1`, `subsample=0.9363`, `colsample=0.7635` |
| `Tabular_SOTA` | `CatBoost` | `68.18` | `132.7468` | `280.4867` | `0.3056` | `191,323.70` | `lr=0.07577`, `depth=8`, `l2_leaf_reg=4.0836`, `random_strength=4.1750` |
| `DL_SOTA` | `GRU` | `846.78` | `133.1546` | `297.6350` | `0.2181` | `214,635.01` | `hidden_dim=128`, `num_layers=1`, `dropout=0.0695`, `lr=0.00267`, `wd=8.54e-4` |
| `DL_SOTA` | `BiLSTM_Attention` | `963.34` | `133.5165` | `294.7445` | `0.2332` | `208,143.47` | `hidden_dim=32`, `num_layers=1`, `dropout=0.3910`, `lr=0.00204`, `wd=2.66e-5` |
| `Tabular_SOTA` | `RandomForest` | `2,437.58` | `133.5412` | `285.7444` | `0.2793` | `198,331.97` | `n_estimators=350`, `max_depth=19`, `min_samples_leaf=24`, `max_features=0.6834` |
| `Ensemble_SOTA` | `Stacked_Ensemble_GBDT` | `0.10` | `138.3948` | **254.1392** | **0.4299** | **143,186.49** | Meta-learner `RidgeCV` trên OOF (`LGBM + XGB + Cat`), trọng số `[0.258, 0.815, 0.457]` |

---

## 4. Nhận Định Kỹ Thuật & Ràng Buộc Khi Trích Dẫn Vào Báo Cáo

1. **Tách biệt chỉ số chọn lọc Q1 và benchmark Engine v2.1 (3 Seeds):**
   - Toàn bộ số liệu trên được đánh giá trên `Val_Optuna` của Quý 1 (`375` trips, `605,995` dòng, chia `70/15/15` theo `ata_time`, không phải tập Hold-out Q4 hay 3-Fold Expanding Window `80/10/10` của Engine v2.1). Do phân phối độ dài hành trình và cấu trúc tách tập khác nhau, **tuyệt đối không so sánh trực tiếp trị số tuyệt đối MAE `125.70h - 138.39h` ở đây với MAE `All` `109.14h` hoặc `LE_168h` `20.89h` của Engine v2.1**.
   - Giá trị khoa học chính của thí nghiệm này là: (a) cung cấp bằng chứng tái lập 9 mô hình nền tảng từ các bài báo SOTA ngay trên cùng tập dữ liệu NOAA AIS 2025 và tập `20` đặc trưng của nhóm; (b) làm rõ đánh đổi thời gian huấn luyện CPU (`RandomForest` tốn `2,437.58s` và các mạng DL tốn `846.78s - 1,632.42s` mỗi lần refit, trong khi GBDT chỉ mất `66.10s - 93.15s`); và (c) chỉ ra sự phân tách giữa tối ưu `MAE` (`VATP_CNN_Attn_LSTM` đạt `125.7029h`) với tối ưu `RMSE` / `R2` / `AsymCost` (`Stacked_Ensemble_GBDT` đạt `RMSE = 254.1392h`, `R2 = 0.4299`, `AsymCost = 143,186.49` nhờ cơ chế tối ưu bình phương của `RidgeCV` meta-learner).
2. **Bảo mật định danh khi công bố:** Tệp `split_trips.csv` trong `05_Output_Cac_Notebook/12_.../optuna_sota_q1/.../` chứa `trip_id` nguyên bản; khi đồng bộ sang `DS317_R11_Nhom03_HoSoNopDoAn/06_Results/`, script `dong_bo_ho_so_nop.py` đã tự động loại trừ `split_trips.csv`.
