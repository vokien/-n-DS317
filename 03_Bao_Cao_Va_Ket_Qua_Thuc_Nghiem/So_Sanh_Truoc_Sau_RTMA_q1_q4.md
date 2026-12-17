# Báo Cáo Đối Chiếu Kết Quả Trước Và Sau Cập Nhật Thời Tiết RTMA `q1..q4` (Đợt Ưu Tiên 1)

- **Phạm vi thực hiện:** `75` notebook Báo cáo chính & Demo (`5` Core Export M4/C2/C3 + `63` Đợt 24 Eval 7 Baseline + `3` Đợt 27 Demo CatBoost Quantile + `1` AccTEMPO/Demo3000 + `3` SHAP M4/C2/C3) chạy trên dataset `kienvo134/dataset-noaa-rtma-2025` (`weather_rtma_2025_sidecar/q1..q4.parquet`).
- **Chuẩn kiểm chứng:** `100.00%` khớp RTMA trên toàn bộ các dòng hợp lệ của `03_ban_tien_xu_ly_27_thuoc_tinh` (miễn trừ có kiểm soát nhóm `Q1` `implied_spd < 1.62` hoàn nguyên từ `01_ban_tho` trên `Fold_1 Val_Cal` và `AccTEMPO`), `eval_sha256` khớp tuyệt đối `1` mã băm duy nhất cho từng cặp `(fold, seed)` (`sha_mismatches = 0` trên `720/720` dòng metrics Đợt 24 & Đợt 27).
- **Quy ước bảng MAE theo `AGENTS.md`:** Tách riêng từng bảng cho `Fold 1`, `Fold 2`, `Fold 3`; đơn vị MAE là **giờ**; mỗi ô là trung bình đều 3 seed (`42, 100, 999`).

## 1. Đợt 27 Demo (`CatBoost | quantile_log`) - Trước vs Sau RTMA `q1..q4`

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` (Trước RTMA) | 4.138 | 14.099 | 25.673 | 56.519 | 20.876 |
| `CatBoost\|quantile_log` (Sau RTMA q1..q4) | 4.139 | 14.093 | 25.654 | 56.506 | 20.869 |
| Chênh lệch (Sau - Trước) | +0.001 | -0.006 | -0.018 | -0.013 | -0.007 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` (Trước RTMA) | 3.379 | 12.563 | 23.735 | 56.410 | 19.600 |
| `CatBoost\|quantile_log` (Sau RTMA q1..q4) | 3.383 | 12.597 | 23.833 | 56.759 | 19.696 |
| Chênh lệch (Sau - Trước) | +0.004 | +0.034 | +0.098 | +0.348 | +0.095 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CatBoost\|quantile_log` (Trước RTMA) | 3.295 | 13.309 | 25.210 | 55.955 | 20.272 |
| `CatBoost\|quantile_log` (Sau RTMA q1..q4) | 3.295 | 13.309 | 25.210 | 55.955 | 20.272 |
| Chênh lệch (Sau - Trước) | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |

## 2. Đợt 24 (`7` Baseline trên `C3 Full Log1p`, 78 cấu hình) - Trước vs Sau RTMA `q1..q4`

Đối chiếu đầy đủ 78 cấu hình được lưu tại [tong_hop_mae_full.md](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md). Dưới đây là cấu hình đạt `pooled_mae` thấp nhất (trung bình 3 fold sau RTMA) đại diện cho từng dòng trong 7 mô hình baseline:

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| Trung bình 78 cấu hình (Trước RTMA) | 5.320 | 14.538 | 26.163 | 57.567 | 21.770 |
| Trung bình 78 cấu hình (Sau RTMA q1..q4) | 5.320 | 14.538 | 26.157 | 57.693 | 21.795 |
| `cat_tpe_disagreement_grouped_mix` (Trước) | 5.183 | 13.200 | 21.207 | 53.524 | 19.840 |
| `cat_tpe_disagreement_grouped_mix` (Sau) | 5.183 | 13.194 | 21.195 | 53.537 | 19.840 |
| `lgb_c3_disagreement_grouped_mix` (Trước) | 5.156 | 13.443 | 21.601 | 53.395 | 19.911 |
| `lgb_c3_disagreement_grouped_mix` (Sau) | 5.156 | 13.434 | 21.578 | 53.348 | 19.895 |
| `xgb_tpe_two_checkpoint` (Trước) | 5.473 | 13.515 | 21.753 | 53.483 | 20.100 |
| `xgb_tpe_two_checkpoint` (Sau) | 5.471 | 13.484 | 21.655 | 53.301 | 20.038 |
| `tft_c3_disagreement_grouped_mix` (Trước) | 5.009 | 15.366 | 27.787 | 57.334 | 21.993 |
| `tft_c3_disagreement_grouped_mix` (Sau) | 5.011 | 15.408 | 27.859 | 57.510 | 22.049 |
| `bilstm_tpe_disagreement_grouped_mix` (Trước) | 4.939 | 15.198 | 28.372 | 58.947 | 22.367 |
| `bilstm_tpe_disagreement_grouped_mix` (Sau) | 4.933 | 15.145 | 28.189 | 58.838 | 22.300 |
| `patchtst_tpe_three_checkpoint` (Trước) | 5.125 | 15.024 | 27.026 | 56.530 | 21.686 |
| `patchtst_tpe_three_checkpoint` (Sau) | 5.146 | 15.131 | 27.307 | 57.806 | 22.036 |
| `stgnn_tpe_three_checkpoint` (Trước) | 5.371 | 15.521 | 28.162 | 57.277 | 22.234 |
| `stgnn_tpe_three_checkpoint` (Sau) | 5.367 | 15.523 | 28.284 | 57.821 | 22.362 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| Trung bình 78 cấu hình (Trước RTMA) | 4.208 | 12.699 | 24.265 | 56.934 | 20.172 |
| Trung bình 78 cấu hình (Sau RTMA q1..q4) | 4.237 | 12.692 | 24.281 | 56.926 | 20.182 |
| `cat_tpe_disagreement_grouped_mix` (Trước) | 4.272 | 12.030 | 21.007 | 52.584 | 18.671 |
| `cat_tpe_disagreement_grouped_mix` (Sau) | 4.408 | 11.967 | 21.072 | 52.883 | 18.788 |
| `lgb_c3_disagreement_grouped_mix` (Trước) | 4.278 | 11.963 | 20.898 | 53.541 | 18.853 |
| `lgb_c3_disagreement_grouped_mix` (Sau) | 4.416 | 11.931 | 20.946 | 53.730 | 18.951 |
| `xgb_tpe_two_checkpoint` (Trước) | 4.241 | 12.075 | 21.648 | 53.616 | 18.975 |
| `xgb_tpe_two_checkpoint` (Sau) | 4.383 | 11.992 | 21.695 | 53.763 | 19.056 |
| `tft_c3_disagreement_grouped_mix` (Trước) | 3.420 | 12.650 | 24.993 | 58.399 | 20.253 |
| `tft_c3_disagreement_grouped_mix` (Sau) | 3.413 | 12.580 | 24.866 | 58.064 | 20.143 |
| `bilstm_tpe_disagreement_grouped_mix` (Trước) | 3.872 | 13.084 | 25.426 | 57.100 | 20.319 |
| `bilstm_tpe_disagreement_grouped_mix` (Sau) | 3.850 | 13.019 | 25.434 | 56.823 | 20.230 |
| `patchtst_tpe_three_checkpoint` (Trước) | 3.595 | 12.908 | 25.405 | 56.707 | 20.063 |
| `patchtst_tpe_three_checkpoint` (Sau) | 3.610 | 13.002 | 25.607 | 57.198 | 20.219 |
| `stgnn_tpe_three_checkpoint` (Trước) | 4.216 | 13.838 | 25.554 | 57.311 | 20.681 |
| `stgnn_tpe_three_checkpoint` (Sau) | 4.241 | 13.834 | 25.421 | 56.943 | 20.593 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| Trung bình 78 cấu hình (Trước RTMA) | 4.301 | 14.224 | 25.168 | 56.943 | 21.113 |
| Trung bình 78 cấu hình (Sau RTMA q1..q4) | 4.339 | 14.182 | 25.126 | 56.910 | 21.107 |
| `cat_tpe_disagreement_grouped_mix` (Trước) | 4.122 | 13.383 | 22.027 | 53.650 | 19.690 |
| `cat_tpe_disagreement_grouped_mix` (Sau) | 4.155 | 13.224 | 22.033 | 53.782 | 19.702 |
| `lgb_c3_disagreement_grouped_mix` (Trước) | 3.996 | 13.346 | 21.917 | 54.300 | 19.765 |
| `lgb_c3_disagreement_grouped_mix` (Sau) | 4.035 | 13.309 | 21.898 | 54.288 | 19.769 |
| `xgb_tpe_two_checkpoint` (Trước) | 3.981 | 13.353 | 22.297 | 53.584 | 19.646 |
| `xgb_tpe_two_checkpoint` (Sau) | 4.152 | 13.261 | 22.237 | 53.533 | 19.679 |
| `tft_c3_disagreement_grouped_mix` (Trước) | 3.747 | 14.400 | 25.712 | 57.941 | 21.213 |
| `tft_c3_disagreement_grouped_mix` (Sau) | 3.929 | 14.266 | 25.396 | 57.706 | 21.163 |
| `bilstm_tpe_disagreement_grouped_mix` (Trước) | 4.233 | 15.195 | 25.682 | 56.587 | 21.265 |
| `bilstm_tpe_disagreement_grouped_mix` (Sau) | 4.288 | 15.098 | 25.589 | 56.502 | 21.234 |
| `patchtst_tpe_three_checkpoint` (Trước) | 4.524 | 15.682 | 26.528 | 56.370 | 21.570 |
| `patchtst_tpe_three_checkpoint` (Sau) | 4.532 | 15.587 | 26.433 | 56.308 | 21.528 |
| `stgnn_tpe_three_checkpoint` (Trước) | 4.273 | 15.180 | 26.366 | 56.948 | 21.464 |
| `stgnn_tpe_three_checkpoint` (Sau) | 4.348 | 15.172 | 26.270 | 56.831 | 21.454 |

## 3. Lõi Engine v2.1 (`M4_RTMA`, `C2_Plus_M4_M8`, `C3_Full_Log1p`)

### 3.1. Đối chiếu MAE 3-Seed Tổng Hợp (`All` và `<= 168h`) - Trước vs Sau RTMA `q1..q4`

| Thực nghiệm | Mô hình | All MAE Trước (h) | All MAE Sau (h) | Delta All (h) | <=168h MAE Trước (h) | <=168h MAE Sau (h) | Delta <=168h (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `M4_RTMA (RTMA_32)` | XGBoost | 109.250 | 109.496 | +0.246 | 24.093 | 24.117 | +0.024 |
| `M4_RTMA (RTMA_32)` | CatBoost | 109.220 | 109.375 | +0.154 | 24.207 | 24.243 | +0.036 |
| `M4_RTMA (RTMA_32)` | LightGBM | 108.886 | 109.434 | +0.548 | 23.954 | 24.159 | +0.205 |
| `M4_RTMA (RTMA_32)` | Bi-LSTM | 111.033 | 110.837 | -0.196 | 24.424 | 24.304 | -0.120 |
| `M4_RTMA (RTMA_32)` | TFT | 107.660 | 111.673 | +4.013 | 25.062 | 25.269 | +0.207 |
| `M4_RTMA (RTMA_32)` | PatchTST | 111.199 | 111.504 | +0.306 | 24.179 | 24.089 | -0.089 |
| `M4_RTMA (RTMA_32)` | ST-GNN | 109.580 | 111.507 | +1.928 | 24.762 | 25.304 | +0.542 |
| `C2_Plus_M4_M8` | XGBoost | 106.450 | 106.599 | +0.150 | 22.922 | 23.030 | +0.108 |
| `C2_Plus_M4_M8` | CatBoost | 106.123 | 106.611 | +0.488 | 23.211 | 23.397 | +0.186 |
| `C2_Plus_M4_M8` | LightGBM | 106.454 | 106.784 | +0.331 | 23.195 | 23.270 | +0.075 |
| `C2_Plus_M4_M8` | Bi-LSTM | 107.581 | 108.491 | +0.911 | 23.465 | 23.572 | +0.107 |
| `C2_Plus_M4_M8` | TFT | 109.145 | 110.388 | +1.243 | 24.582 | 24.458 | -0.124 |
| `C2_Plus_M4_M8` | PatchTST | 108.689 | 109.906 | +1.217 | 23.460 | 23.637 | +0.177 |
| `C2_Plus_M4_M8` | ST-GNN | 106.697 | 108.727 | +2.030 | 23.922 | 24.369 | +0.448 |
| `C3_Full_Log1p` | XGBoost | 106.856 | 107.167 | +0.311 | 20.889 | 20.945 | +0.055 |
| `C3_Full_Log1p` | CatBoost | 106.502 | 107.005 | +0.504 | 20.949 | 21.038 | +0.088 |
| `C3_Full_Log1p` | LightGBM | 106.782 | 107.076 | +0.294 | 21.061 | 21.113 | +0.052 |
| `C3_Full_Log1p` | Bi-LSTM | 107.269 | 108.145 | +0.877 | 22.042 | 21.852 | -0.189 |
| `C3_Full_Log1p` | TFT | 107.724 | 108.963 | +1.239 | 21.519 | 21.511 | -0.008 |
| `C3_Full_Log1p` | PatchTST | 106.574 | 107.940 | +1.366 | 22.197 | 22.231 | +0.034 |
| `C3_Full_Log1p` | ST-GNN | 106.620 | 107.799 | +1.179 | 22.090 | 22.100 | +0.010 |

### 3.2. Chi tiết 4 khoảng rời sau RTMA `q1..q4` (Engine v2.1, trung bình 3 seed `42, 100, 999`)

> Ghi chú minh bạch: Bản lưu kết quả `Before` của `M4_RTMA` và `Ket_Hop_Module_3Seeds` trước khi cập nhật chỉ tổng hợp 3 phân tầng `All`, `LE_168h`, `GT_168h` (không lưu chi tiết 4 khoảng rời `H1..H4` cho cả 3 fold × 3 seed). Dưới đây là bảng 4 khoảng rời đầy đủ sau RTMA `q1..q4` tính trực tiếp trên `detailed_predictions/` 9 runs.

#### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `M4_RTMA - XGBoost` | 7.892 | 18.533 | 30.925 | 60.240 | 24.976 |
| `M4_RTMA - CatBoost` | 7.936 | 18.019 | 30.945 | 61.773 | 25.224 |
| `M4_RTMA - LightGBM` | 7.928 | 18.490 | 30.958 | 61.854 | 25.347 |
| `M4_RTMA - Bi-LSTM` | 7.645 | 18.198 | 32.325 | 63.208 | 25.647 |
| `M4_RTMA - TFT` | 11.601 | 19.365 | 32.074 | 63.746 | 27.646 |
| `M4_RTMA - PatchTST` | 6.708 | 17.678 | 31.048 | 63.141 | 24.948 |
| `M4_RTMA - ST-GNN` | 9.805 | 20.570 | 33.147 | 63.260 | 27.218 |
| `C2_Plus_M4_M8 - XGBoost` | 7.011 | 18.239 | 29.939 | 58.380 | 23.993 |
| `C2_Plus_M4_M8 - CatBoost` | 7.112 | 18.409 | 30.764 | 59.252 | 24.386 |
| `C2_Plus_M4_M8 - LightGBM` | 6.954 | 17.995 | 29.754 | 59.307 | 24.097 |
| `C2_Plus_M4_M8 - Bi-LSTM` | 7.028 | 19.043 | 31.304 | 60.762 | 24.903 |
| `C2_Plus_M4_M8 - TFT` | 8.470 | 22.474 | 35.833 | 63.120 | 27.410 |
| `C2_Plus_M4_M8 - PatchTST` | 6.871 | 18.397 | 31.098 | 61.159 | 24.734 |
| `C2_Plus_M4_M8 - ST-GNN` | 8.275 | 19.367 | 30.762 | 61.122 | 25.490 |
| `C3_Full_Log1p - XGBoost` | 4.869 | 15.134 | 26.928 | 56.473 | 21.573 |
| `C3_Full_Log1p - CatBoost` | 5.040 | 15.184 | 27.039 | 56.595 | 21.700 |
| `C3_Full_Log1p - LightGBM` | 5.037 | 15.411 | 27.253 | 56.806 | 21.825 |
| `C3_Full_Log1p - Bi-LSTM` | 5.525 | 16.071 | 29.182 | 60.001 | 23.143 |
| `C3_Full_Log1p - TFT` | 5.052 | 16.126 | 29.068 | 59.510 | 22.845 |
| `C3_Full_Log1p - PatchTST` | 5.303 | 15.364 | 28.606 | 60.048 | 22.824 |
| `C3_Full_Log1p - ST-GNN` | 5.212 | 16.213 | 29.540 | 59.686 | 23.026 |

#### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `M4_RTMA - XGBoost` | 6.469 | 16.279 | 28.427 | 63.188 | 23.845 |
| `M4_RTMA - CatBoost` | 6.720 | 16.393 | 28.585 | 62.310 | 23.805 |
| `M4_RTMA - LightGBM` | 6.656 | 16.280 | 28.453 | 62.485 | 23.778 |
| `M4_RTMA - Bi-LSTM` | 5.615 | 15.351 | 29.143 | 64.885 | 23.734 |
| `M4_RTMA - TFT` | 7.549 | 15.406 | 28.845 | 61.457 | 23.794 |
| `M4_RTMA - PatchTST` | 5.185 | 15.374 | 29.012 | 63.075 | 23.119 |
| `M4_RTMA - ST-GNN` | 7.117 | 16.432 | 28.849 | 62.413 | 24.030 |
| `C2_Plus_M4_M8 - XGBoost` | 5.924 | 15.539 | 27.165 | 60.046 | 22.604 |
| `C2_Plus_M4_M8 - CatBoost` | 6.147 | 16.118 | 28.652 | 60.321 | 23.079 |
| `C2_Plus_M4_M8 - LightGBM` | 6.100 | 15.810 | 27.355 | 61.145 | 22.988 |
| `C2_Plus_M4_M8 - Bi-LSTM` | 5.356 | 15.420 | 27.808 | 61.075 | 22.612 |
| `C2_Plus_M4_M8 - TFT` | 5.078 | 14.545 | 27.638 | 61.917 | 22.463 |
| `C2_Plus_M4_M8 - PatchTST` | 4.834 | 14.191 | 27.166 | 61.519 | 22.144 |
| `C2_Plus_M4_M8 - ST-GNN` | 6.281 | 16.737 | 28.481 | 60.658 | 23.319 |
| `C3_Full_Log1p - XGBoost` | 4.069 | 13.266 | 24.934 | 57.571 | 20.465 |
| `C3_Full_Log1p - CatBoost` | 4.111 | 13.217 | 24.993 | 57.260 | 20.416 |
| `C3_Full_Log1p - LightGBM` | 4.073 | 13.134 | 24.871 | 58.366 | 20.593 |
| `C3_Full_Log1p - Bi-LSTM` | 3.729 | 13.107 | 26.240 | 57.989 | 20.555 |
| `C3_Full_Log1p - TFT` | 3.381 | 12.831 | 25.283 | 58.688 | 20.366 |
| `C3_Full_Log1p - PatchTST` | 4.108 | 13.833 | 26.790 | 59.808 | 21.334 |
| `C3_Full_Log1p - ST-GNN` | 4.058 | 14.395 | 27.157 | 59.348 | 21.391 |

#### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
| --- | ---: | ---: | ---: | ---: | ---: |
| `M4_RTMA - XGBoost` | 5.976 | 16.654 | 29.434 | 59.616 | 23.529 |
| `M4_RTMA - CatBoost` | 6.477 | 16.633 | 29.836 | 59.204 | 23.700 |
| `M4_RTMA - LightGBM` | 6.180 | 16.438 | 28.935 | 58.950 | 23.354 |
| `M4_RTMA - Bi-LSTM` | 5.961 | 15.870 | 28.651 | 60.866 | 23.530 |
| `M4_RTMA - TFT` | 6.416 | 16.649 | 30.533 | 61.811 | 24.367 |
| `M4_RTMA - PatchTST` | 5.581 | 17.551 | 30.558 | 61.827 | 24.201 |
| `M4_RTMA - ST-GNN` | 6.714 | 17.843 | 31.046 | 61.137 | 24.666 |
| `C2_Plus_M4_M8 - XGBoost` | 5.805 | 16.036 | 27.716 | 56.992 | 22.494 |
| `C2_Plus_M4_M8 - CatBoost` | 6.092 | 16.381 | 28.407 | 56.732 | 22.727 |
| `C2_Plus_M4_M8 - LightGBM` | 5.731 | 16.351 | 28.290 | 57.533 | 22.726 |
| `C2_Plus_M4_M8 - Bi-LSTM` | 5.366 | 17.344 | 29.881 | 58.538 | 23.202 |
| `C2_Plus_M4_M8 - TFT` | 5.625 | 17.070 | 29.110 | 60.075 | 23.502 |
| `C2_Plus_M4_M8 - PatchTST` | 5.258 | 17.261 | 30.696 | 61.952 | 24.033 |
| `C2_Plus_M4_M8 - ST-GNN` | 6.518 | 18.064 | 30.089 | 60.318 | 24.300 |
| `C3_Full_Log1p - XGBoost` | 3.946 | 14.266 | 25.823 | 55.779 | 20.796 |
| `C3_Full_Log1p - CatBoost` | 4.023 | 14.396 | 26.411 | 56.064 | 20.998 |
| `C3_Full_Log1p - LightGBM` | 3.989 | 14.298 | 26.009 | 56.110 | 20.921 |
| `C3_Full_Log1p - Bi-LSTM` | 3.920 | 15.241 | 27.615 | 58.537 | 21.858 |
| `C3_Full_Log1p - TFT` | 3.748 | 14.335 | 26.215 | 58.178 | 21.321 |
| `C3_Full_Log1p - PatchTST` | 4.325 | 16.388 | 28.459 | 59.242 | 22.534 |
| `C3_Full_Log1p - ST-GNN` | 4.233 | 15.204 | 27.433 | 58.177 | 21.885 |

## 4. Kiểm Chứng Phụ Trợ (`AccTEMPO`, `Drift PSI/JSD`, `SHAP`, `demo_app`)

### 4.1. `AccTEMPO` (`acctempo_m1_summary.csv`)

| Phiên bản | M1 Trước | M1 Sau | S_perf Trước -> Sau | S_san Trước -> Sau |
| --- | ---: | ---: | --- | --- |
| `V0_Raw18` | 0.7948 +/- 0.0030 | 0.7948 +/- 0.0030 | 0.9304 -> 0.9304 | 0.6459 -> 0.6459 |
| `V1_Prep27_Clean` | 0.8144 +/- 0.0022 | 0.8144 +/- 0.0022 | 0.8490 -> 0.8490 | 0.7702 -> 0.7702 |
| `V2_Enriched_M3_M4` | 0.7694 +/- 0.0101 | 0.8188 +/- 0.0011 | 0.8238 -> 0.8612 | 0.7074 -> 0.7659 |
| `V3_Leak_Control` | 0.6320 +/- 0.0014 | 0.6320 +/- 0.0014 | 0.9891 -> 0.9891 | 0.3923 -> 0.3923 |

- **Nhận xét khách quan:** Sau khi vá khớp `100.00%` RTMA `q1..q4`, nhánh `V2_Enriched_M3_M4` tăng `M1_mean` từ `0.7694` lên `0.8188` (`+0.0494`, giảm 9 lần độ lệch chuẩn `0.0101 -> 0.0011`) và vượt `V1_Prep27_Clean` (`0.8144`).

### 4.2. SHAP Feature Importance (`M4_RTMA_32`, `C2`, `C3`)

- Tổng số dòng bảng xếp hạng `shap_feature_ranking_all12_2models.csv`: Trước `786` -> Sau `786` (`max |delta mean_abs_shap| = 2.63e-11` trên `Fold_3 Seed_42`, thứ hạng đặc trưng giữ nguyên do tập `Eval Q4` không đổi và trọng số Fold 3 `XGBoost`/`CatBoost` chỉ dịch chuyển không đáng kể).
- `M4_RTMA_32_xgboost` Top-3: Trước [Dist_To_Berth_NM (54.3418), sog (5.2713), draft (4.7744)] | Sau [Dist_To_Berth_NM (54.3418), sog (5.2713), draft (4.7744)]
- `M4_RTMA_32_catboost` Top-3: Trước [Dist_To_Berth_NM (54.4530), draft (6.4195), berth_lon (6.1288)] | Sau [Dist_To_Berth_NM (54.4530), draft (6.4195), berth_lon (6.1288)]
- `C2_xgboost` Top-3: Trước [Dist_To_Berth_NM (23.6344), log_dist_to_berth (16.6616), eta_kinematic_prior (6.9297)] | Sau [Dist_To_Berth_NM (23.6344), log_dist_to_berth (16.6616), eta_kinematic_prior (6.9297)]
- `C2_catboost` Top-3: Trước [Dist_To_Berth_NM (22.0163), log_dist_to_berth (14.2471), eta_kinematic_prior (8.3958)] | Sau [Dist_To_Berth_NM (22.0163), log_dist_to_berth (14.2471), eta_kinematic_prior (8.3958)]
- `C3_xgboost` Top-3: Trước [Dist_To_Berth_NM (0.3860), eta_kinematic_prior (0.2853), log_dist_to_berth (0.2798)] | Sau [Dist_To_Berth_NM (0.3860), eta_kinematic_prior (0.2853), log_dist_to_berth (0.2798)]
- `C3_catboost` Top-3: Trước [log_dist_to_berth (0.3548), Dist_To_Berth_NM (0.2924), eta_kinematic_prior (0.2051)] | Sau [log_dist_to_berth (0.3548), Dist_To_Berth_NM (0.2924), eta_kinematic_prior (0.2051)]

### 4.3. Kiểm chứng `Drift PSI/JSD` và `demo_app` E2E (`3,000` dòng)

- `drift_monitoring_psi_jsd_3seeds.csv`: Không thay đổi trước và sau cập nhật (`sog` `PSI=0.0113`, `Dist_To_Berth_NM` `PSI=0.0075`, `Target_Hours Q1 vs Q2` `PSI=0.1496`).
- Suy luận trực tiếp trên [demo_sample_3000.parquet](../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.parquet) đạt `real_weights`, `0` NaN, `100.00%` điểm dự báo nằm trong biên Conformal; riêng `c3_full_catboost_quantile` đạt `H1 <= 24h MAE = 0.26h`, `<= 168h MAE = 22.27h`, với `M7+ E4_Asym_Norm` phủ `99.33%` (`MPIW = 330.63h`).
