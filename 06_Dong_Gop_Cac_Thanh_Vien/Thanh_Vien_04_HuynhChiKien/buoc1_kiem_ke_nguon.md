# BƯỚC 1: KIỂM KÊ NGUỒN VÀ ĐỐI CHIẾU KẾT QUẢ ENGINE V2.1 (3 SEEDS: B0, M1, M2)

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`)
- **Kho nguồn chuẩn 3 seeds (`[42, 100, 999]`):**
  - `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/00_Baseline/results/baseline_v2_master_summary_mean_std.csv`
  - `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M1_Loc_Ngoai_Lai/results/m1_v2_master_summary_mean_std.csv` & `m1_v2_common_rows_comparison_mean_std.csv`
  - `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M2_Dien_Khuyet/results/m2_v2_master_summary_mean_std.csv`
  - Kiểm toán parity `49/49` notebook xuất model: [`parity_audit_cpu_vs_gpu_3seeds.csv`](../../05_Output_Cac_Notebook/parity_audit_cpu_vs_gpu_3seeds.csv) (`2,268` lượt).

## 1. Bảng Đối chuẩn Baseline `B0` (Mean ± Std, 3 Seeds × 3 Folds)
| Mô hình | MAE `All` (h) | `LE_168h` MAE (h) | `LE_168h` $R^2$ | `GT_168h` MAE (h) | AsymCost (w=2.5) | PICP 90% | MPIW (h) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 109.1404 ± 3.1548 | 24.2287 ± 0.3602 | 0.0324 | 429.5572 | 176,706.70 | 92.46% | 1029.93h |
| CatBoost | 109.2108 ± 3.7896 | 24.4361 ± 0.2830 | 0.0576 | 428.9945 | 176,153.90 | 92.54% | 1028.83h |
| LightGBM | 109.2787 ± 3.4220 | 24.3099 ± 0.2588 | 0.0209 | 429.8895 | 177,316.08 | 92.55% | 1030.78h |
| Bi-LSTM | 110.2456 ± 3.6418 | 24.2674 ± 0.3701 | -0.0294 | 434.6191 | 179,909.69 | 92.40% | 1037.89h |
| ST-GNN | 110.3789 ± 3.0587 | 24.8272 ± 0.7269 | -0.0133 | 433.1312 | 177,957.54 | 92.25% | 1039.39h |
| PatchTST | 110.8157 ± 3.7863 | 24.5884 ± 0.5270 | -0.0506 | 436.1790 | 181,190.52 | 92.38% | 1038.39h |
| TFT | 110.8330 ± 3.7653 | 24.4106 ± 0.5648 | 0.0043 | 436.8420 | 180,762.74 | 92.41% | 1041.58h |

## 2. Trạng thái Lưu trữ Tệp Đầu ra
- **Bảng tổng hợp CSV, tham số JSON (`*_meta.json`), trọng số đại diện Fold 3 Seed 42:** Đã đồng bộ vào `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/` và `06_Results/`.
- **Dự đoán chi tiết (`detailed_predictions/*.parquet`):** Nằm ngoài GitHub theo `.gitignore` (`> 100 MB`), được giữ trên Kaggle Output (`pull_inventory_49_notebooks.md`) và Google Drive nhóm.
