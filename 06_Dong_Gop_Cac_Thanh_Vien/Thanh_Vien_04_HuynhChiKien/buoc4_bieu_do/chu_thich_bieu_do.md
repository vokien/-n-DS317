# CHÚ THÍCH BIỂU ĐỒ ENGINE V2 (BƯỚC 4) VÀ KIỂM KÊ `detailed_predictions/*.parquet`

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Thư mục sản phẩm:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/`
- **Script tái lập toàn bộ biểu đồ:**
  - `generate_buoc4_charts.py`: tạo Hình 1-4 (từ CSV tổng hợp Engine v2.1 (3 seeds).1 3-Seed (`09_` & `10_`), PNG `300 DPI` + PDF).
  - `generate_buoc4_fig5_fig6.py`: tạo Hình 5-6 (từ `b0_catboost_3folds_preds.parquet`, PNG `300 DPI` + PDF).

---

## 1. Danh mục 6 biểu đồ đã xuất và kiểm tra trực quan (`PNG 300 DPI` + `PDF`)

| STT | Tệp hình ảnh | Nội dung chính | Nguồn dữ liệu / thiết kế tương đối | Trạng thái kiểm tra hình |
| :-: | :--- | :--- | :--- | :---: |
| 1 | `fig1_engine_v2_architecture.png` / `.pdf` | Sơ đồ kiến trúc Engine v2.1 (3 seeds) (2-Pass Rolling Stream, Expanding Window 3 Folds + Dual InnerVal, chuỗi M1-M7, 7 mô hình, quy đổi ETA và điểm kết nối dự kiến BI Dashboard). | `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`, `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/02_Runner_Song_Song_Chinh_Thuc_v2/DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`, `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, `buoc2_chuong4.md`. | Đã mở kiểm tra PNG (300 DPI), rõ chữ, rõ đường nét đứt kết nối dự kiến BI Dashboard. |
| 2 | `fig2_b0_7models_stratified.png` / `.pdf` | So sánh MAE (giờ) của 7 mô hình ở cấu hình Baseline `B0` trên 3 ô `All`, `LE_168h`, `GT_168h`, giữ cố định cùng thứ tự 7 mô hình. | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/results/00_baseline_b0_summary.csv`. | Đã mở kiểm tra PNG (300 DPI), khớp 100% CSV nguồn, ghi rõ thang trục từng ô và cách tổng hợp 3 fold. |
| 3 | `fig3_delta_ablation_m1_m7.png` / `.pdf` | Biểu đồ $\Delta\text{MAE} = \text{MAE}_{\text{Biến thể}} - \text{MAE}_{\text{B0}}$ (giờ) của biến thể - mô hình đại diện tốt nhất từng module `M1-M7` trên 2 tầng `All` và `LE_168h`, tách riêng `M1 (Eval)` và `M1 (Common Rows)`. | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/results/runner1_master_summary.csv`, `m1_common_rows_comparison.csv`, `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/results/runner2_master_summary.csv`. | Đã mở kiểm tra PNG (300 DPI), tách biệt thanh sọc chéo `M1 (Common Rows)`, khớp 100% CSV nguồn. |
| 4 | `fig4_m6_m7_specialized_metrics.png` / `.pdf` | Biểu đồ chỉ số chuyên biệt cho M6 (`AsymCost_w2_5` và `Underprediction_pct` theo sweep $\alpha \in [0.0, 2.5]$) và M7 (`MPIW_hours` và `PICP_90_pct` theo 3 tầng so với `B0`). | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/results/runner1_master_summary.csv`, `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/results/runner2_master_summary.csv`. | Đã mở kiểm tra PNG (300 DPI), thể hiện rõ nhánh `CatBoost (Expectile)` ngược chiều ở M6 và mức thu hẹp `MPIW` kèm tăng `GT_168h PICP` ở M7. |
| 5 | `fig5_residual_dist_3groups_b0_catboost.png` / `.pdf` | Phân bố residual (`y_pred - y_true`, giờ) của cấu hình **`B0 + CatBoost`** theo 3 nhóm chân trời đề xuất trong `LE_168h` (gộp mẫu 3 fold, cùng thang trục `[-150, +150]` giờ, có vạch `0`, `n`, `MAE` toàn bộ mẫu và `%` ngoài khung). | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/detailed_predictions/b0_catboost_3folds_preds.parquet` (đối chiếu khớp 100% `00_baseline_b0_folds.csv`). | Đã mở kiểm tra PNG (300 DPI), rõ trục, rõ nhãn, không đè chữ. |
| 6 | `fig6_mae_3groups_b0_catboost.png` / `.pdf` | So sánh `MAE` gộp 3 fold (giờ) và số mẫu `n` của **`B0 + CatBoost`** theo 3 nhóm chân trời đề xuất trong `LE_168h` (tổng `n = 8,375,980`). | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/detailed_predictions/b0_catboost_3folds_preds.parquet`. | Đã mở kiểm tra PNG (300 DPI), rõ giá trị MAE và `n` từng nhóm, không đè đường tham chiếu. |

---

## 2. Chú thích chi tiết và đối chiếu số liệu từng hình

### Hình 1 (`fig1_engine_v2_architecture`): Sơ đồ kiến trúc Hệ thống Engine v2.1 (3 seeds) (2-Pass Rolling Stream)
- **Mô tả:** Minh họa 3 giai đoạn từ dữ liệu thô NOAA AIS 2025 (365 tệp `.csv.zst`, `320.78M` dòng pre-split) -> **Pass 1** quét buộc bến (`status == 5.0`, `sog < 0.5` kn, làm mịn 30 phút) xuất `ata_catalog.parquet` -> **Pass 2** ghép nhãn xuôi `merge_asof(direction="forward")` tính `Target_Hours`, Pre-Split 4 quý thuần túy loại Crossing Trips, fit điền khuyết tĩnh chỉ trên `Q1_PURE` -> Lõi **Engine v2.1 (3 seeds)** (`Expanding Window 3 Folds`, `Dual InnerVal`, chuỗi Ablation `M1-M6`, 7 mô hình, `M7 Conformal`, đánh giá 3 tầng `All`/`LE_168h`/`GT_168h`) -> quy đổi $\widehat{\text{ETA}} = t_{\text{obs}} + \hat{y}$.
- **Điểm kết nối BI Dashboard:** Được vẽ bằng khung và mũi tên nét đứt ghi rõ **KẾT NỐI DỰ KIẾN (chưa xác minh tích hợp)** vì trong workspace cục bộ chưa có tệp `app.py` trong `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/` hay `07_Demo/` và chưa có gói trọng số `runner*_saved_models.zip`.

### Hình 2 (`fig2_b0_7models_stratified`): So sánh 7 mô hình ở cấu hình Baseline B0 theo 3 tầng
- **Cách tổng hợp:** Trung bình số học không trọng số trên 3 fold (`Fold_1/Q2`, `Fold_2/Q3`, `Fold_3/Q4`) đọc trực tiếp từ `00_baseline_b0_summary.csv`.
- **Thứ tự 7 mô hình đồng nhất trên cả 3 ô:** `Bi-LSTM`, `XGBoost`, `ST-GNN`, `CatBoost`, `LightGBM`, `TFT`, `PatchTST`.
- **Thang trục từng ô (ghi rõ không bắt đầu từ 0):** `All` (`112.0 - 115.6` giờ), `LE_168h` (`23.0 - 25.5` giờ), `GT_168h` (`435.0 - 452.5` giờ).
- **Đối chiếu giá trị tốt nhất (`*`) trên từng ô:**
  - `All`: `Bi-LSTM` thấp nhất (`113.12h`, chính xác `113.1153h`).
  - `LE_168h`: `PatchTST` thấp nhất (`23.78h`, chính xác `23.7802h`).
  - `GT_168h`: `ST-GNN` thấp nhất (`438.64h`, chính xác `438.6427h`).

### Hình 3 (`fig3_delta_ablation_m1_m7`): Delta Ablation M1-M7 so với Baseline B0
- **Tiêu chí chọn biến thể đại diện cho mỗi module:** Tại mỗi tầng (`All` và `LE_168h`), chọn cặp `(Biến thể, Mô hình)` có $\Delta\text{MAE} = \text{MAE}_{\text{Biến thể}} - \text{MAE}_{\text{B0}}$ âm nhất (giảm MAE mạnh nhất so với `B0` trên **cùng mô hình**, trung bình không trọng số 3 fold).
- **Lưu ý về mô hình khác nhau giữa các thanh và làm tròn `0.0001h`:** Mỗi thanh đại diện cho một cặp `(Biến thể, Mô hình)` khác nhau (`ST-GNN`, `CatBoost`, `TFT`, `PatchTST`) và chỉ được so với đường cơ sở `B0` của **chính mô hình đó** (không so trực tiếp MAE tuyệt đối giữa các thanh khác mô hình). Số liệu trên Hình 3 lấy từ phép trừ 2 cột đã làm tròn 4 chữ số trong `runner1_master_summary.csv` và `runner2_master_summary.csv` nên có thể chênh `0.0001h` so với trung bình trực tiếp từ `*_folds.csv` (ví dụ `m1_b ST-GNN All`: `-1.0824h` vs `-1.0823h`; `V3_Solo_HinhHoc TFT LE_168h`: `-0.7517h` vs `-0.7516h`).
- **Tách riêng M1 Eval và M1 Common Rows:**
  - Trên `All`: `M1 (Eval)` chọn `m1_b (ST-GNN)` = `-1.0824h` (`113.5725 -> 112.4901h`); `M1 (Common Rows)` (thanh sọc chéo) chọn `m1_b (ST-GNN)` = `-1.0776h` (tính từ `m1_common_rows_comparison.csv`).
  - Trên `LE_168h`: `M1 (Eval)` chọn `m1_a (CatBoost)` = `-0.3862h` (`24.8934 -> 24.5072h`); `M1 (Common Rows)` (thanh sọc chéo) chọn `m1_a (PatchTST)` = `-0.3953h`.
- **Lưu ý riêng cho M6 và M7 trên Hình 3:**
  - Với **M6**, khi xếp thuần theo $\Delta\text{MAE}$ so với `B0`, đại diện được chọn là `V0c (TFT)` (`-0.5979h`, mốc đối chứng đối xứng $\alpha = 0.0$ của nhánh custom objective) trên `All` và `V0c (CatBoost)` (`24.8934 -> 24.4894h`, `-0.4040h`) trên `LE_168h`; do đó đánh giá đúng mục tiêu bất đối xứng của M6 cần xem **Hình 4 (Panel A & B)**.
  - Với **M7 (`M7_Adaptive`)**, $\Delta\text{MAE} = 0.0000\text{h}$ trên cả 7 mô hình vì M7 giữ nguyên dự báo điểm của `B0` và chỉ hiệu chuẩn khoảng tin cậy Conformal 90% (xem **Hình 4, Panel C & D**).
- **Đối chiếu các module còn lại trên Hình 3:**
  - `All`: `M2` `V2_Solo_NoiSuy (ST-GNN)` = `-0.4607h`; `M3` `EXP6_ALL (CatBoost)` = `-3.5916h`; `M4` `RTMA_32 (TFT)` = `-3.6271h`; `M5` `ST2_mi12_log1p (PatchTST)` = `-2.0705h`.
  - `LE_168h`: `M2` `V3_Solo_HinhHoc (TFT)` = `-0.7517h`; `M3` `EXP1_G1 (ST-GNN)` = `-1.5977h`; `M4` `RTMA_32 (CatBoost)` = `-0.2525h` (`24.8934 -> 24.6409h`); `M5` `T1_all20_log1p (CatBoost)` = `-3.1893h` (`24.8934 -> 21.7041h`).

### Hình 4 (`fig4_m6_m7_specialized_metrics`): Chỉ số chuyên biệt cho M6 và M7
- **Panel A & B (Module M6 - `AsymCost_w2_5` theo nghìn đơn vị và `Underprediction_pct` theo %, tầng `All`, mốc đối chứng `V0c` $\alpha = 0.0$):** Khi tăng $\alpha$ từ `0.0` (`V0c`) lên `2.5` (`V3`), cả `6` mô hình vẽ trên hình (`ST-GNN`, `TFT`, `LightGBM`, `XGBoost`, `Bi-LSTM`, `CatBoost Expectile` sau khi vá `eval_metric = loss_fn`) đều giảm đồng thuận cả `AsymCost_w2_5` lẫn `Underprediction_pct` (tiêu biểu `ST-GNN`: `184,049.1 -> 173,274.5` và `49.36% -> 39.55%`; `TFT`: `182,932.5 -> 173,123.4` và `56.56% -> 44.52%`; `CatBoost Expectile`: `185,560.7 -> 177,685.0` và `50.60% -> 40.78%`). *(Ghi chú: `PatchTST` không vẽ trên Panel A & B để tránh rối 7 đường; số liệu đầy đủ của cả 7 mô hình có trong `runner2_master_summary.csv` và Bảng 2.6.)*
- **Panel C & D (Module M7 vs B0 - `MPIW_hours` và `PICP_90_pct`):** `M7_Adaptive` thu hẹp độ rộng khoảng dự báo `MPIW` toàn cục từ `-38.5h` (`TFT`) đến `-49.4h` (`Bi-LSTM`) trên cả 7 mô hình, giữ `LE_168h PICP_90` quanh `88.6% - 89.2%` đồng thời tăng mạnh độ phủ ở tầng đuôi dài `GT_168h` thêm `+5.0` đến `+7.2` điểm phần trăm (`59.73% - 61.45%` lên `65.43% - 67.34%`).

---

## 3. Hình 5 và Hình 6: Phân bố Residual và MAE theo 3 nhóm chân trời (`B0 + CatBoost`)

- **Tệp nguồn thực tế đã sử dụng:** `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/detailed_predictions/b0_catboost_3folds_preds.parquet` (`266,537,564` bytes, `10,658,687` dòng, chứa đủ 3 fold `Fold_1/Q2`, `Fold_2/Q3`, `Fold_3/Q4` của cấu hình **`B0 + CatBoost`**).
- **Đối chiếu từng fold với `00_baseline_b0_folds.csv` (`Model == CatBoost`) và giải thích chênh lệch độ chính xác (`5.44e-7h` vs `5.68e-14h`):**
  - Tệp `b0_catboost_repro_check.csv` từ Kaggle hiện **không có trên máy cục bộ** (chờ xác minh trực tiếp nếu cần đối chiếu tệp Kaggle). Khi đối chiếu trực tiếp `b0_catboost_3folds_preds.parquet` (cột `y_true`, `y_pred` lưu `float32`, ép lên `float64` rồi tính `mean(|y_pred - y_true|)` đúng như `evaluate_horizon_stratified` trong Engine v2.1 (3 seeds).1) với `00_baseline_b0_folds.csv`: **số mẫu khớp, MAE khớp trong dung sai** (`diff N = 0`, `|diff MAE| <= 5.68e-14` giờ trên cả 3 fold × 3 tầng).
  - *Nguyên nhân chênh `~5.44e-7` giờ trên `b0_catboost_repro_check.csv` của Kaggle:* Hằng số `REF_B0_CATBOOST` bản đầu trong `kaggle_infer_b0_catboost_3folds.ipynb` (Cell 1) có sai khác chữ số thập phân thứ 7 ở `Fold_2` và `Fold_3` so với chuỗi đầy đủ trong `00_baseline_b0_folds.csv` (ví dụ `Fold_3 All`: `109.2108 (TB 3-seed; Fold 3 Seed 42: 103.6695)2819488112` vs `109.2108 (TB 3-seed; Fold 3 Seed 42: 103.6695)2765115370`, chênh đúng `5.44e-7` giờ; đã cập nhật lại hằng số chính xác). Nếu tính từ cột `residual` (`float32`), sai lệch do `float32` nằm trong `4.74e-10 - 6.60e-8` giờ (khi cộng dồn `float64`) hoặc `9.60e-8 - 2.40e-5` giờ (khi cộng dồn `float32`).
  - Bảng đối chiếu trực tiếp (`float64(y_pred) - float64(y_true)` so với `00_baseline_b0_folds.csv`):
    - `Fold_1 (Q2)`: `N = 3,543,951` (lệch `0`), `All MAE = 112.92418155793244h` (lệch `+1.42e-14`), `LE_168h`: `n = 2,799,536`, `MAE = 26.24699465697357h` (lệch `0.0`), `GT_168h`: `n = 744,415`, `MAE = 438.89276777390455h` (lệch `0.0`).
    - `Fold_2 (Q3)`: `N = 3,632,498` (lệch `0`), `All MAE = 123.59352642714589h` (lệch `+4.26e-14`), `LE_168h`: `n = 2,781,585`, `MAE = 24.845432185465327h` (lệch `-7.11e-15`), `GT_168h`: `n = 850,913`, `MAE = 446.3952907922984h` (lệch `0.0`).
    - `Fold_3 (Q4)`: `N = 3,482,238` (lệch `0`), `All MAE = 109.2108 ± 3.7896h (TB 9 lượt B0 CatBoost; Fold 3 Seed 42: 103.6695h)` (lệch `-1.42e-14`), `LE_168h`: `n = 2,794,859`, `MAE = 24.4361 ± 0.2830h (TB 3-seed; Fold 3 Seed 42: 22.8856h)` (lệch `+1.07e-14`), `GT_168h`: `n = 687,379`, `MAE = 434.68561818794183h` (lệch `+5.68e-14`).
- **Ranh giới nhóm và cách gộp 3 fold:**
  - Tính `residual = y_pred - y_true` (đơn vị: giờ) trên toàn bộ mẫu hợp lệ (`0` mẫu `NaN`/vô cực).
  - Gộp trực tiếp toàn bộ mẫu của cả 3 fold (`Q2`, `Q3`, `Q4`) rồi chia theo 3 ranh giới quy ước đề xuất trong tầng `LE_168h` (`0 < y_true < 24`, `24 <= y_true < 72`, `72 <= y_true <= 168`). Tổng số mẫu gộp `n = 8,375,980`, khớp chính xác tổng `LE168_N` của 3 fold (`2,799,536 + 2,781,585 + 2,794,859`).
  - `MAE` từng nhóm được tính trực tiếp bằng trung bình `|residual|` trên toàn bộ mẫu hợp lệ của nhóm đó (không cắt đuôi khi tính `MAE`). Riêng **Hình 5** giới hạn khung hiển thị chung ở `[-150, +150]` giờ (độ rộng bin `3` giờ) để dễ quan sát và ghi rõ tỷ lệ `%` mẫu ngoài khung trên từng ô.

| Nhóm chân trời (`y_true`, giờ) | Nhóm nghiệp vụ | Số mẫu `n` (gộp 3 fold) | Tỷ trọng trong `LE_168h` (%) | `MAE` gộp (giờ) | `MBE` (giờ) | Trung vị residual (giờ) | Ngoài khung `[-150, +150]`h (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `0 < y_true < 24` | Siêu ngắn hạn / Cận cảng | `3,520,797` | `42.03%` | `8.1800` | `+6.5014` | `+6.2645` | `0.02%` |
| `24 <= y_true < 72` | Ngắn hạn / Duyên hải | `2,988,232` | `35.68%` | `21.5981` | `+3.4280` | `+4.6345` | `0.08%` |
| `72 <= y_true <= 168` | Trung hạn / Ngoài khơi | `1,866,951` | `22.29%` | `61.6906` | `-23.0929` | `-30.1766` | `2.52%` |
| **Tổng gộp (`LE_168h`)** | **Cốt lõi `<= 168h`** | **`8,375,980`** | **`100.00%`** | **`24.8942`** | `-1.1869` | - | - |

*(Ghi chú: Tệp `b0_catboost_3folds_preds.parquet` thuộc phạm vi bị `.gitignore` chặn nên không commit lên GitHub; các mô hình/biến thể khác ngoài `B0 + CatBoost` hiện chưa có tệp `detailed_predictions/*.parquet` trong workspace cục bộ.)*
