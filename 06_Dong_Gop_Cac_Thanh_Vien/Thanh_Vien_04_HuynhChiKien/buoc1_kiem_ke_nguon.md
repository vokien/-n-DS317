# BƯỚC 1: KIỂM KÊ NGUỒN VÀ ĐỐI CHIẾU KẾT QUẢ ENGINE V2 (B0, M1, M2)

- **Thành viên thực hiện:** Huỳnh Chí Kiên - MSSV: `24520880` - Lớp/Nhóm: `DS317.R11` (Nhóm 03)
- **Thư mục lưu sản phẩm:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/`
- **Sản phẩm Bước 1:**
  1. [`buoc1_b0_m1_m2.csv`](buoc1_b0_m1_m2.csv) (`378` dòng × `14` cột)
  2. [`buoc1_kiem_ke_nguon.md`](buoc1_kiem_ke_nguon.md) (tệp này)

---

## 1. Ghi nhận trạng thái Git & nhánh làm việc

- **Trạng thái ban đầu trước khi thao tác:**
  - Nhánh hiện tại: `main` (đồng bộ với `origin/main`)
  - Trạng thái workspace: sạch (không có tệp sửa đổi hay tệp chưa theo dõi)
  - Commit `HEAD`: `8d3846fafbd2b3ba937c05cc8523d9b2db8b9fa4`
- **Thao tác nhánh:** Tạo mới và chuyển sang nhánh `feature/huynhchikien` từ commit `8d3846fafbd2b3ba937c05cc8523d9b2db8b9fa4` (`git checkout -b feature/huynhchikien`).
- **Phạm vi ghi tệp:** Chỉ tạo 2 tệp sản phẩm bên trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/`; không chỉnh sửa tệp nguồn, không chạy lại huấn luyện, không `commit` và không `push`.

---

## 2. Kiểm kê nguồn dữ liệu đầu vào cho B0, M1 và M2 (Engine v2)

### 2.1. Tài liệu và mã nguồn đã đọc đối chiếu
1. **Notebook Runner 1 (Engine v2):** `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/02_Runner_Song_Song_Chinh_Thuc_v2/DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`
   - Cell 2: Lõi Engine v2 (gồm hàm `compare_m1_common_rows`).
   - Cell 3: Chạy `00_Baseline` (`Variant = B0`, 7 mô hình × 3 Folds).
   - Cell 4: Chạy `M1_Outlier` (`m1_a` = `Module1SpeedCap`, `m1_b` = `Module1SpeedConsistency`) và gọi `compare_m1_common_rows(...)` xuất `m1_common_rows_comparison.csv`.
   - Cell 5: Chạy `M2_Impute` với 4 biến thể `V1_Solo_Goc`, `V2_Solo_NoiSuy`, `V3_Solo_HinhHoc`, `V4_Full_Combined` (`RUN_M2_V0 = False`).
2. **Báo cáo tổng hợp ablation:** `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` (Phần 0, Phần 1 - Baseline `B0`, Phần 2 - `M1` và `M2`).

### 2.2. Danh sách 7 tệp `*_folds.csv` và `m1_common_rows_comparison.csv`
Thư mục gốc: `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/`

| STT | Tên tệp CSV | `Experiment` | `Variant` trong repo | Số dòng × Số cột | Ghi chú vai trò |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | `00_baseline_b0_folds.csv` | `00_Baseline` | `B0` | `21 × 57` | Baseline chuẩn 7 mô hình × 3 Folds (`Fold_1/Q2`, `Fold_2/Q3`, `Fold_3/Q4`) |
| 2 | `m1_outlier_m1_a_folds.csv` | `M1_Outlier` | `m1_a` | `21 × 57` | Biến thể M1 (`Module1SpeedCap`) trên tập Eval |
| 3 | `m1_outlier_m1_b_folds.csv` | `M1_Outlier` | `m1_b` | `21 × 57` | Biến thể M1 (`Module1SpeedConsistency`) trên tập Eval |
| 4 | `m2_impute_v1_solo_goc_folds.csv` | `M2_Impute` | `V1_Solo_Goc` | `21 × 57` | Biến thể M2 bù trừ chéo `heading <-> cog` |
| 5 | `m2_impute_v2_solo_noisuy_folds.csv` | `M2_Impute` | `V2_Solo_NoiSuy` | `21 × 57` | Biến thể M2 nội suy tuyến tính chuỗi theo chuyến |
| 6 | `m2_impute_v3_solo_hinhhoc_folds.csv` | `M2_Impute` | `V3_Solo_HinhHoc` | `21 × 57` | Biến thể M2 ràng buộc hình học thân vỏ |
| 7 | `m2_impute_v4_full_combined_folds.csv` | `M2_Impute` | `V4_Full_Combined` | `21 × 57` | Biến thể M2 tổ hợp `V1 + V2 + V3` |
| 8 | `m1_common_rows_comparison.csv` | *(Đối chiếu riêng M1)* | `m1_a`, `m1_b` | `42 × 20` | Đối chiếu công bằng trên tập giao `row_id` (`Common_Rows`) |

- **7 mô hình trong mọi tệp:** `LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`.
- **3 cặp `(Fold, Eval_Q)`:** `(Fold_1, Q2)`, `(Fold_2, Q3)`, `(Fold_3, Q4)`.

---

## 3. Cách tạo bảng `buoc1_b0_m1_m2.csv` và kiểm tra toàn vẹn ghép khóa

### 3.1. Quy tắc ghép và ánh xạ cột từ 7 tệp `*_folds.csv`
1. Đọc tệp chuẩn `00_baseline_b0_folds.csv` làm bảng `B0`.
2. Lần lượt đọc 6 tệp biến thể (`m1_a`, `m1_b`, `V1_Solo_Goc`, `V2_Solo_NoiSuy`, `V3_Solo_HinhHoc`, `V4_Full_Combined`) và ghép outer-join với `B0` theo khóa 3 cột `(Model, Fold, Eval_Q)`.
3. Với mỗi cặp `(Variant, Model, Fold, Eval_Q)` ghép thành công, tách thành **3 dòng** tương ứng 3 tầng đánh giá (`Stratum`):
   - `All`: lấy MAE từ cột `MAE_hours`, số mẫu từ cột `N`.
   - `LE_168h`: lấy MAE từ cột `LE168_MAE_hours`, số mẫu từ cột `LE168_N`.
   - `GT_168h`: lấy MAE từ cột `GT168_MAE_hours`, số mẫu từ cột `GT168_N`.
4. Tính chênh lệch theo quy ước Engine v2:
   - `Delta_MAE_hours = Variant_MAE_hours - B0_MAE_hours` (số âm: biến thể giảm MAE so với `B0`; số dương: biến thể tăng MAE).
   - `Delta_N = Variant_N - B0_N`.
5. Ghi nhận đầy đủ tên hai tệp CSV nguồn trong hai cột `B0_Source_CSV` và `Variant_Source_CSV`.

### 3.2. Cấu trúc cột của `buoc1_b0_m1_m2.csv`
Bảng gồm **378 dòng** (`6` biến thể × `7` mô hình × `3` folds × `3` tầng), **14 cột**, **0 giá trị khuyết (`NaN`)**:
`Experiment`, `Variant`, `Model`, `Fold`, `Eval_Q`, `Stratum`, `B0_MAE_hours`, `Variant_MAE_hours`, `Delta_MAE_hours`, `B0_N`, `Variant_N`, `Delta_N`, `B0_Source_CSV`, `Variant_Source_CSV`.

### 3.3. Kết quả kiểm tra khóa trùng và dòng không ghép được
Kiểm tra trực tiếp trên khóa `(Model, Fold, Eval_Q)`:

| Tệp CSV | Số dòng | Số khóa trùng | Số dòng không ghép được với `B0` |
| :--- | :---: | :---: | :---: |
| `00_baseline_b0_folds.csv` | 21 | 0 | - (bảng chuẩn) |
| `m1_outlier_m1_a_folds.csv` | 21 | 0 | 0 |
| `m1_outlier_m1_b_folds.csv` | 21 | 0 | 0 |
| `m2_impute_v1_solo_goc_folds.csv` | 21 | 0 | 0 |
| `m2_impute_v2_solo_noisuy_folds.csv` | 21 | 0 | 0 |
| `m2_impute_v3_solo_hinhhoc_folds.csv` | 21 | 0 | 0 |
| `m2_impute_v4_full_combined_folds.csv` | 21 | 0 | 0 |

- **Kết luận ghép khóa:** Không có khóa trùng (`0`) và không có dòng không ghép được (`0` unmatched rows). Toàn bộ `6 × 21 = 126` cặp `(Variant, Model, Fold, Eval_Q)` khớp 1-1 và tạo ra đúng `126 × 3 = 378` dòng trong `buoc1_b0_m1_m2.csv`.
- **Ghi nhận về số mẫu (`Delta_N`):**
  - Toàn bộ 4 biến thể `M2_Impute` có `Delta_N = 0` trên cả 3 tầng (`All`, `LE_168h`, `GT_168h`) vì không loại bản tin nào trên tập Eval.
  - Hai biến thể `M1_Outlier` (`m1_a`, `m1_b`) có `Delta_N < 0` trên tập Eval do lọc các điểm nhảy tốc độ AIS (giữ `100%` số chuyến, độ phủ dòng ~`99.36% - 99.78%` tùy quý).

---

## 4. Phân biệt hai phép đối chiếu riêng của M1: `Eval` vs `Common Rows`

Cần tách bạch rõ **hai phép đối chiếu độc lập** đối với Module `M1` và **không trộn lẫn** số liệu giữa hai bảng:

1. **Phép đối chiếu trên tập `Eval` (`*_folds.csv` → bảng `buoc1_b0_m1_m2.csv`):**
   - So sánh trực tiếp chỉ số MAE tổng hợp theo từng fold giữa `m1_outlier_m1_a_folds.csv` / `m1_outlier_m1_b_folds.csv` với `00_baseline_b0_folds.csv`.
   - Tập mẫu đánh giá của `B0` (độ phủ `100%`) và của `m1_a`/`m1_b` (độ phủ trung bình ~`99.58%` / `99.57%`) **không hoàn toàn trùng nhau về số dòng** (`B0_N > Variant_N`).
2. **Phép đối chiếu trên tập giao dòng chung `Common Rows` (`m1_common_rows_comparison.csv`):**
   - Được hàm `compare_m1_common_rows` trong Runner 1 tính trực tiếp từ `detailed_predictions/*.parquet` kết hợp `eval_meta_fold*.parquet` bằng phép giao 1-1 theo `row_id` giữa dự báo của `B0` và dự báo của `m1_a`/`m1_b`.
   - Đánh giá công bằng cả `B0` lẫn biến thể `M1` trên **cùng một tập dòng giao nhau** (`Common_Rows`), loại bỏ hoàn toàn sai lệch do khác mẫu. Các cột `Baseline_MAE_Common_hours`, `Variant_MAE_Common_hours`, `Delta_MAE_Common_hours`, `LE168_Delta_MAE_Common_hours`, `GT168_Delta_MAE_Common_hours` thuộc phép đối chiếu riêng này.
   - **Phạm vi cột `Common_Rows`:** Xác minh trực tiếp từ `compare_m1_common_rows` (`Runner 1`, Cell 2) cho thấy `Common_Rows` (và `Fewer_Predicted_Rows`) là **số dòng toàn tập giao (`All`)**, không tách cột đếm riêng cho `LE_168h` hay `GT_168h`.

---

## 5. Kiểm tra trực tiếp dòng mẫu: `CatBoost - m1_a - Q2 - LE_168h`

### 5.1. Giá trị đọc trực tiếp từ hai CSV gốc (`Fold_1`, `Eval_Q = Q2`, `Model = CatBoost`)
- Từ `00_baseline_b0_folds.csv`:
  - `LE168_MAE_hours` = `26.24699465697357` (giờ)
  - `LE168_N` = `2,799,536` (dòng)
  - *(Tham chiếu tầng `All`: `MAE_hours = 112.92418155793243`, `N = 3,543,951`, `Eval_Row_Coverage_pct = 100.0`)*
- Từ `m1_outlier_m1_a_folds.csv`:
  - `LE168_MAE_hours` = `25.603931540065254` (giờ)
  - `LE168_N` = `2,781,687` (dòng)
  - *(Tham chiếu tầng `All`: `MAE_hours = 111.62905469711522`, `N = 3,521,204`, `Eval_Row_Coverage_pct = 99.3581`)*

### 5.2. Phép tính đối soát trên `buoc1_b0_m1_m2.csv`
$$\Delta\text{MAE}_{\text{LE\_168h}} = 25.603931540065254 - 26.24699465697357 = -0.643063116908316 \approx -0.643063\text{ (giờ)}$$

$$\Delta N_{\text{LE\_168h}} = 2{,}781{,}687 - 2{,}799{,}536 = -17{,}849\text{ (dòng)}$$

- **Kết quả đối soát:** Dòng `M1_Outlier, m1_a, CatBoost, Fold_1, Q2, LE_168h` trong `buoc1_b0_m1_m2.csv` khớp chính xác 100% với hai tệp CSV gốc (`B0_MAE_hours = 26.24699465697357`, `Variant_MAE_hours = 25.603931540065254`, `Delta_MAE_hours = -0.643063116908316`, `B0_N = 2799536`, `Variant_N = 2781687`, `Delta_N = -17849`).
- **Đối chiếu minh họa sự khác biệt với `m1_common_rows_comparison.csv`:** Ở cùng cặp `CatBoost - m1_a - Fold_1 - Q2`, tệp `m1_common_rows_comparison.csv` ghi nhận `Common_Rows = 3,521,204` (`Fewer_Predicted_Rows = 22,747`) và `LE168_Delta_MAE_Common_hours = -0.6334` giờ (khác với `-0.643063` giờ của phép đối chiếu Eval vì B0 cũng được tính lại trên đúng tập dòng giao sau lọc).

---

## 6. Kiểm kê tệp hiện có cho các bước sau (Biểu đồ Engine v2, Residual & SHAP)

| Hạng mục kiểm kê | Trạng thái trong workspace cục bộ | Đường dẫn / Chi tiết thực tế xác minh | Ghi chú & Hành động cho bước sau |
| :--- | :---: | :--- | :--- |
| **`runner2_master_summary.csv`** (và `runner*_master_horizons.csv`) | **ĐÃ CÓ** | `05_Output_Cac_Notebook/08_Runner_Song_Song_2_M4_M5_M6_M7/results/runner2_master_summary.csv` (`43,339` bytes, `91 × 54`, đủ 4 module `M4_RTMA`, `M5_Selection`, `M6_AsymLoss`, `M7_Intervals`). Ngoài ra đã có `runner1_master_horizons.csv` (`283,946` bytes) và `runner2_master_horizons.csv` (`283,996` bytes). | Đủ điều kiện vẽ ngay các biểu đồ tổng hợp Engine v2 (`All`/`LE_168h`/`GT_168h` và Delta Ablation M1-M7) trên máy cục bộ. |
| **`detailed_predictions/*.parquet`** | **THIẾU** | Cả `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/detailed_predictions/` và `08_Runner_Song_Song_2_M4_M5_M6_M7/detailed_predictions/` chỉ có `.gitkeep` (0 tệp `.parquet`). Bị chặn bởi `.gitignore` dòng 40 (`05_Output_Cac_Notebook/**/detailed_predictions/*.parquet`). | Chưa thể vẽ biểu đồ residual cấp dòng cục bộ; cần chạy hoặc trích xuất từ output Kaggle / Google Drive nhóm. |
| **Trọng số mô hình đã lưu (Engine v2)** | **THIẾU (chưa có trong workspace cục bộ)** | Dù `README.md` có nhắc `runner1_saved_models.zip` (`72.98 MB`) và `runner2_saved_models.zip` (`74.40 MB`), nhưng `.gitignore` dòng 45 chặn `runner*_saved_models.zip` và kiểm tra đĩa xác nhận **không có** hai gói `.zip` này trong repo; cả hai thư mục `saved_models/` của Runner 1 & Runner 2 chỉ có `.gitkeep`. Hiện trong workspace chỉ có `274` tệp metadata/tham số mỗi runner (`parameters/*_meta.json` + `parameters_summary.csv`) và trọng số Ridge cũ của BTVN (`ridge_raw_cc_model.joblib`, `scaler_raw_cc.joblib` - **không phải** trọng số Engine v2). | Cần tải `runner1_saved_models.zip` / `runner2_saved_models.zip` từ Google Drive nhóm hoặc mount trực tiếp trên Kaggle trước khi chạy SHAP. |
| **Dữ liệu test cho SHAP (`q4.parquet` / `test.parquet`)** | **THIẾU (tập đầy đủ bị `.gitignore`)** | Không có `q1.parquet..q4.parquet`, `train.parquet`, `test.parquet` hay `weather_rtma_2025_sidecar/` trong workspace (`.gitignore` dòng 12, 18-29). Workspace chỉ có mẫu demo `DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.csv` & `.parquet` (`3,000 × 39`, trích từ mẫu BT5 với `berth_lon`, `berth_lat` và 10 cột `rtma_*` đang là `NaN` placeholder) và `ais_sample_clustering_outlier.parquet` (mẫu BT5). | Không dùng mẫu BT5/placeholder để tính SHAP chính thức; cần chạy script SHAP trên Kaggle (mount `noaa-ais-2025-full-year-tin-x-l-nn-tng` + `dataset-noaa-rtma-2025`) với trọng số Engine v2 đã tải/mount. |
