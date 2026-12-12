# 12 - Output Tái Lập Các Bài Báo Nền Tảng Trên Tập Q1 (`Optuna Q1`)

- **Nguồn Kaggle Kernel:** [`tuankietquach/run-kichbang`](https://www.kaggle.com/code/tuankietquach/run-kichbang/output?scriptVersionId=380628495)
- **Notebook nguồn:** [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb)
- **Fingerprint thực nghiệm:** `c2379bd2f3202777c6900ea191e6d412e01f7516e46df707104dd207c432d0ad`

---

## 1. Danh Mục Tệp Output Đã Kéo Về

| Tệp / Thư mục | Dung lượng | Vai trò |
| :--- | :---: | :--- |
| `run-kichbang.log` | `8.86 KB` | Nhật ký thực thi đầy đủ trên Kaggle CPU (`42,858.8s`, đã khôi phục checkpoint từ `checkpoint-optuna-v1` và chạy hoàn tất `GRU`). |
| `optuna_sota_q1/.../optuna_sota_summary.csv` | `0.60 KB` | Bảng tổng hợp 9 mô hình trên `Val_Optuna` Q1 (`MAE`, `RMSE`, `R2`, `AsymCost_w2_5`, `Sec`). |
| `optuna_sota_q1/.../best_hyperparams_sota_q1.json` | `1.59 KB` | Bộ siêu tham số tốt nhất của 8 mô hình tinh chỉnh bằng Optuna (`25` trials/mô hình). |
| `optuna_sota_q1/.../checkpoint_reports.json` | `3.52 KB` | Checkpoint nguyên tử lưu cả `records` kết quả lẫn `params` tốt nhất kèm fingerprint. |
| `optuna_sota_q1/.../experiment_manifest.json` | `1.00 KB` | Manifest cấu hình (`code_sha256`, phiên bản thư viện, `seed=42`, `20` features, `ATA_trip_70_15_15`). |
| `optuna_sota_q1/.../all_missing_fit_features.json` | `0.00 KB` | Danh sách cột toàn NaN trên tập `Fit` (`[]` - không có cột nào rỗng hoàn toàn). |
| `optuna_sota_q1/.../sota_q1_GRU_trials.csv` | `6.83 KB` | Lịch sử các trial Optuna của `GRU` trong phiên hoàn tất cuối. |
| `optuna_sota_q1/.../optuna_sota_q1.db` | `360.00 KB` | CSDL SQLite Optuna chứa đầy đủ 8 studies (`LightGBM`, `XGBoost`, `CatBoost`, `RandomForest`, `VATP_CNN_Attn_LSTM`, `BiLSTM_Attention`, `TCN`, `GRU`). |
| `optuna_sota_q1/.../split_trips.csv` | `69.11 KB` | Bảng ánh xạ `trip_id -> split` (`fit`/`es`/`optuna`, `2,500` trips Q1; giữ tại kho `05_Output_Cac_Notebook/`, không đồng bộ sang `06_Results/` để tránh lộ tiền tố MMSI trong `trip_id`). |

*(Ghi chú: Thư mục `catboost_info/` từ output Kaggle được loại trừ theo quy tắc `.gitignore` của kho.)*

---

## 2. Kết Quả Tóm Tắt Trên `Val_Optuna` Q1 (`375` trips, `605,995` dòng)

| Nhóm | Mô hình | Thời gian refit/eval (`Sec`) | `MAE` (h) | `RMSE` (h) | $R^2$ | `AsymCost (w=2.5)` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `DL_SOTA` | `VATP_CNN_Attn_LSTM` | `1,632.42` | `125.7029` | `286.1190` | `0.2774` | `198,691.51` |
| `DL_SOTA` | `TCN` | `1,183.47` | `130.2105` | `289.0592` | `0.2625` | `201,025.01` |
| `Tabular_SOTA` | `LightGBM` | `66.10` | `131.5928` | `277.1435` | `0.3221` | `186,702.12` |
| `Tabular_SOTA` | `XGBoost` | `93.15` | `131.7124` | `281.3729` | `0.3012` | `192,455.08` |
| `Tabular_SOTA` | `CatBoost` | `68.18` | `132.7468` | `280.4867` | `0.3056` | `191,323.70` |
| `DL_SOTA` | `GRU` | `846.78` | `133.1546` | `297.6350` | `0.2181` | `214,635.01` |
| `DL_SOTA` | `BiLSTM_Attention` | `963.34` | `133.5165` | `294.7445` | `0.2332` | `208,143.47` |
| `Tabular_SOTA` | `RandomForest` | `2,437.58` | `133.5412` | `285.7444` | `0.2793` | `198,331.97` |
| `Ensemble_SOTA` | `Stacked_Ensemble_GBDT` | `0.10` | `138.3948` | `254.1392` | `0.4299` | `143,186.49` |
