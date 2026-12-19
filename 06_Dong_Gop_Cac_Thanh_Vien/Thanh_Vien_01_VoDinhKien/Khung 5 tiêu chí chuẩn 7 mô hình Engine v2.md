# KHUNG 5 TIÊU CHÍ CHUẨN CHO 7 MÔ HÌNH ENGINE V2.1 (CHUẨN 3 SEEDS) & ĐỐI CHIẾU BASELINE (CHƯƠNG 2 & CHƯƠNG 4)

- **Thành viên thực hiện:** Võ Đình Kiên (MSSV: `24520893`)
- **Mã nguồn & log thực nghiệm chuẩn 3 seeds (`[42, 100, 999]`):**
  - 9 notebook tách lẻ [`03_Notebook_Tach_Le_Tung_Module/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/README.md) (`00_Baseline` + `M1..M8`)
  - 2 notebook làm giàu & kết hợp [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) (`EXP0..EXP4`, `C0..C3`)
  - 49 notebook xuất model + 11 notebook SHAP 3.48M & Wilcoxon 35 cặp (`experiment_log.csv` `303` dòng, `parity_audit_cpu_vs_gpu_3seeds.csv` `2,268` lượt)
  - Baseline tối thiểu: [`raw_baseline_metadata.json`](../../DS317_R11_Nhom03_HoSoNopDoAn/05_Model/04_Baseline_Ridge/parameters/raw_baseline_metadata.json) (`Dummy_Median_RawCC = 152.09h`, `Ridge_Alpha1_RawCC = 175.34h`).

---

## 1. BẢNG KHUNG 5 TIÊU CHÍ CHUẨN CHO 7 MÔ HÌNH ENGINE V2.1 (3 SEEDS) & BASELINE

*(Tiêu chí **Thời gian** tuân thủ đúng định nghĩa giáo trình Chương 7 & Chương 10 gồm cả **năm công bố gốc** và **độ phức tạp / thời gian huấn luyện thực tế `Train_Sec_Mean`** trung bình 9 lượt Fold x Seed đo trong `experiment_log.csv`.)*

| Mô hình / Thuật toán | 1. Dữ liệu hỗ trợ | 2. Thời gian (Năm gốc & `Train_Sec_Mean` 3-Seed) | 3. Mục tiêu | 4. Ý tưởng cốt lõi trong Engine v2.1 (3 Seeds) | 5. Ưu điểm / Nhược điểm thực chứng |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Baseline (`Dummy` / `Ridge`)** | Bảng số sạch hoàn toàn trên `RAW_CC` (`N_test = 44,348,487`) | - Hoerl & Kennard (**1970**)<br>- Độ phức tạp: Ridge $O(N d^2 + d^3)$<br>- Engine v2.1 `B0` (20 cột): `LE_168h` `24.23h - 24.83h` | Hồi quy tuyến tính / trung vị tham chiếu tối thiểu (`MAE = 175.34h` Ridge, `152.09h` Dummy) | Chuẩn hóa tuyến tính để chứng minh phi tuyến tính và vai trò của chuỗi làm sạch DAMA + ML/DL phi tuyến. | **Ưu:** Siêu nhanh, tái lập tuyệt đối.<br>**Nhược:** Không nắm bắt phi tuyến hàng hải. |
| **1. LightGBM** | Dạng bảng lớn; hỗ trợ category và thiếu | - Ke et al. (**2017**, NeurIPS)<br>- Thực tế B0: **`58.67 s`** (toàn bộ biến thể: `38.90 - 162.08 s`) | Hồi quy (`regression_l1`/`l2`, M6 custom loss `metric='None'`, M5 `log1p`) | Leaf-wise histogram GBDT (`n_estimators=1500`, `lr=0.05`, `num_leaves=63`). | **Ưu:** `B0 LE_168h = 24.31h`, `C3 LE_168h = 21.1130h` (`C2 All = 106.7842h`).<br>**Nhược:** Đạt hội tụ chậm hơn XGBoost trên CPU (`58.67 s` B0). |
| **2. XGBoost** | Dạng bảng, xử lý NaN tự động theo hướng mặc định | - Chen & Guestrin (**2016**, KDD)<br>- Thực tế B0: **`12.08 s`** (toàn bộ biến thể: `7.23 - 37.70 s`) | Hồi quy (`reg:squarederror`, M6 custom `grad/hess`, M5 `log1p`) | Depth-wise exact/hist tree (`max_depth=6`, `tree_method='hist'`, `lr=0.05`, `subsample=0.8`). | **Ưu:** Dẫn đầu `B0 All = 109.14h`, `C2 All = 106.5993h` & **`C3 LE_168h = 20.9445h`** (`R2 = 0.2211`), rất nhanh.<br>**Nhược:** Cần cẩn trọng `float32` CUDA khi tính SHAP đuôi >1,500h. |
| **3. CatBoost** | Dạng bảng; cây đối xứng bền vững với nhiễu | - Prokhorenkova et al. (**2018**, NeurIPS)<br>- Thực tế B0: **`11.54 s`** (toàn bộ biến thể: `8.35 - 175.30 s`) | Hồi quy (`RMSE`, M6 `Expectile:alpha=tau` với `eval_metric=loss_fn`, M5 `log1p`) | Oblivious decision trees (`depth=6`, `iterations=1500`, `lr=0.05`, `early_stopping=100`). | **Ưu:** **`C2_Plus_M4_M8 All = 106.6108h`** (`R2=0.0565`, `AsymCost` thấp nhất `170,835.25`), `C3 LE_168h = 21.0378h` (`R2 = 0.2264`), SHAP sai số cộng `<3.3e-12`.<br>**Nhược:** M6 Expectile CPU mất tới `175.30 s`. |
| **4. Bi-LSTM** | Chuỗi thời gian trượt 12 bước quá khứ theo `trip_id` | - Hochreiter & Schmidhuber (**1997**); Schuster & Paliwal (**1997**)<br>- Thực tế B0: **`45.10 s`** (toàn bộ: `36.99 - 52.70 s`) | Hồi quy chuỗi đa biến (`[B, 12, D]`) trên cyclic buffer `250k`/epoch | 2 tầng `BiLSTM(hidden_dim=64)` + MLP `128->32->1`, `FP32` thuần. | **Ưu:** Khớp parity `0.000024h` trên GPU, mạnh ở `M1/M2`.<br>**Nhược:** `Train_Sec` ~`45 s` gấp gần 4x CatBoost B0. |
| **5. PatchTST** | Chuỗi thời gian đa biến nén theo patch thời gian | - Nie et al. (**2023**, ICLR)<br>- Thực tế B0: **`51.23 s`** (toàn bộ: `30.49 - 63.23 s`) | Hồi quy Transformer theo patch (`seq_len=12`, `patch=4`) | Chiếu patch qua `Linear + LayerNorm` -> Transformer Encoder -> đầu hồi quy. | **Ưu:** Nhạy chuỗi ngắn (`C3 MAE_All = 107.9403h`, `M4 LE_168h = 24.0893h`).<br>**Nhược:** `B0 Underprediction` cao (`64.94%`). |
| **6. TFT (Temporal Fusion Transformer)** | Chuỗi thời gian đa biến có chọn lọc biến động học | - Lim et al. (**2021**, IJF)<br>- Thực tế B0: **`56.92 s`** (toàn bộ: `36.96 - 66.50 s`) | Hồi quy chuỗi chú ý biến (VSN + LSTM + MultiheadAttention) | Biến thích nghi qua Variable Selection Network + Attention có cổng GRN. | **Ưu:** Mạnh ở `C3` ngắn hạn (`LE_168h = 21.5108h`) nhờ Variable Selection Network + Attention.<br>**Nhược:** Chậm nhất nhóm DL (`56.92 s`), nhạy nhiễu thời tiết khi chạy M4 đơn lẻ (`111.6732h`). |
| **7. ST-GNN (Spatio-Temporal GNN)** | Chuỗi không gian-thời gian nhân quả `[B, T, T]` | - Wu et al. (**2019**, IJCAI) / Yu et al. (**2018**)<br>- Thực tế B0: **`25.84 s`** (toàn bộ: `21.50 - 33.27 s`) | Hồi quy đồ thị nhân quả không trộn batch/tương lai | Tự xây đồ thị quy nạp `[B, 12, 12]` bên trong từng chuỗi hành trình. | **Ưu:** Nhanh nhất nhóm DL (`25.84 s`), **`M6 V3 AsymCost` thấp nhất `168,766.84`** (`-5.10%`).<br>**Nhược:** Nhạy nhiễu `EXP4_CleanTrain` ở `LE_168h`. |

---

## 2. SIÊU THAM SỐ CỐ ĐỊNH CHUẨN ENGINE V2.1 (3 SEEDS `42, 100, 999`)

- Tách dữ liệu theo `trip_id`: **80% `Fit` / 10% `Val_ES` / 10% `Val_Cal`** (Zero Leakage).
- **DL (`Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`):** `FP32` thuần (cấm FP16), `cyclic 250k buffer/epoch`, `batch_size = 512`, `AdamW (lr=1e-3)`, `ReduceLROnPlateau`, `patience = 5`.
- **Tổng quy mô kiểm chứng:** `49/49` notebook xuất model (`2,268` lượt parity audit) + `24` lượt TreeSHAP (~3.48M dòng) + `21,924` dòng Wilcoxon (`35` cặp × `7` mô hình × `9` lượt × `6` tầng).
