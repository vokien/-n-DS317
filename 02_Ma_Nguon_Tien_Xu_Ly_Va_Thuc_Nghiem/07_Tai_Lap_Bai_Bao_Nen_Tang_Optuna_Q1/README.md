# 07 - Tái Lập & Tinh Chỉnh Các Mô Hình Nền Tảng SOTA Trên Tập Q1 (`Optuna Q1`)

- **Nguồn Kaggle Kernel:** [`tuankietquach/run-kichbang`](https://www.kaggle.com/code/tuankietquach/run-kichbang/output?scriptVersionId=380628495) (tiêu đề notebook: *DS317 Optuna Q1: runtime and checkpoint fixes*, kế thừa từ `DS317_Optuna_SOTA_Papers_Q1.before_review_fix.ipynb`).
- **Tác giả thực hiện trên Kaggle:** Quách Tuấn Kiệt (`tuankietquach`).
- **Kho output tương ứng:** [`05_Output_Cac_Notebook/12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](../../05_Output_Cac_Notebook/12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md).
- **Báo cáo tổng hợp:** [`03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1.md`](../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1.md).

---

## 1. Cấu Trúc Thư Mục

- `run-kichbang.ipynb`: Notebook nguồn chạy Optuna `25` trials/mô hình trên dữ liệu Quý 1 (`Q1`) của NOAA AIS 2025.
- `kernel-metadata.json`: Tệp metadata cấu hình Kaggle Kernel (`enable_gpu: false`, `device: cpu`, nguồn dataset `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng` & `kienvo134/dataset-noaa-rtma-2025`).

## 2. Thiết Lập Thực Nghiệm Trong Notebook

- **Dữ liệu & đặc trưng:** Quý 1 (`Q1`, `2,500` chuyến hành trình `trip_id`), `20` đặc trưng nền tảng (`BASELINE_20_FEATURES`), bật khôi phục NaN gốc Q1 (`mode=from_01_raw_18_unfiltered`), `seed = 42`, `seq_len = 12`, `epochs = 15`, `patience = 3`.
- **Chiến lược chia dữ liệu:** Chia theo nguyên chuyến hành trình (`trip_id`) sắp xếp theo `ata_time` với tỷ lệ **`70% Fit / 15% Val_ES / 15% Val_Optuna`**:
  - `Fit`: `2,075,002` dòng (`1,750` trips)
  - `Val_ES`: `512,951` dòng (`375` trips)
  - `Val_Optuna`: `605,995` dòng (`375` trips)
- **9 mô hình tái lập & tinh chỉnh từ các bài báo nền tảng:**
  - **Tabular SOTA (`25` trials/mô hình):** `LightGBM`, `XGBoost`, `CatBoost`, `RandomForest` (Pani et al., 2015; Kolley et al., 2023; Chu et al., 2025).
  - **Ensemble SOTA:** `Stacked_Ensemble_GBDT` (RidgeCV stacking từ OOF của LightGBM + XGBoost + CatBoost theo Chu et al., 2025).
  - **Deep Learning SOTA (`25` trials/mô hình):** `VATP_CNN_Attn_LSTM` (Abdi & Amrit, 2024), `BiLSTM_Attention` (Guan et al., 2024), `TCN` và `GRU` (El Mekkaoui et al., 2023).

## 3. Lưu Ý Phương Pháp Luận

Như đã ghi rõ ngay trong Cell 0 và Cell 7 của `run-kichbang.ipynb`, bảng kết quả `optuna_sota_summary.csv` là **chỉ số chọn lọc trên tập `Val_Optuna` của Quý 1 (`375` trips)** (`Q1 Val_Optuna selection metrics (not an independent test benchmark)`), không phải kiểm thử độc lập trên tập Quý 4 như Engine v2.1 (3 Seeds).
