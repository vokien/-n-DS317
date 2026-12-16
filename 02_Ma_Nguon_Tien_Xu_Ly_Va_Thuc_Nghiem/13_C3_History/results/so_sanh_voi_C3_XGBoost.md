# Các cấu hình có MAE thấp hơn C3_Full_Log1p + XGBoost

Đối chứng là c10/mae_log. MAE Eval theo giờ, lấy trung bình đều các seed 42, 100, 999 sau khi tính trên tất cả dòng của từng khoảng trong từng seed. Cột gộp lấy trực tiếp từ MAE trên các dòng trong [0,168] giờ. In đậm các ô thấp hơn đối chứng hơn 0,0001 giờ để tránh khác biệt do làm tròn CSV. Phạm vi gồm benchmark chính thức, thực nghiệm làm giàu M8 và các CSV C3 đợt 09–13 có đủ ba seed. Tập dòng Eval có thể khác giữa các pipeline. Các hàng M7 có thể dùng chung dự báo điểm và khác ở khoảng dự báo.

## Fold_1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10/mae_log | 4.870 | 15.149 | 26.962 | 56.495 | 21.587 |
| c10/macro_hours | 5.320 | **12.260** | **22.816** | **54.538** | **20.132** |
| c10/pooled_hours | 5.172 | **12.845** | **23.596** | **54.261** | **20.247** |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/CatBoost | **4.228** | **13.280** | **26.254** | 58.590 | **21.272** |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/CatBoost | **4.228** | **13.280** | **26.254** | 58.590 | **21.272** |
| soft-gate/soft_gate | 5.686 | **14.748** | **26.275** | **56.186** | 21.676 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/LightGBM | **4.391** | **14.524** | **26.493** | 57.890 | **21.497** |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/LightGBM | **4.391** | **14.524** | **26.493** | 57.890 | **21.497** |
| history-6h/approach-xgb | 4.885 | 15.275 | **26.911** | **56.342** | **21.582** |
| off/off | 4.978 | 15.289 | **26.920** | **56.305** | 21.616 |
| full/full | 4.913 | **15.136** | 27.305 | **56.194** | **21.581** |
| Combined_Modules/C3_Full_Log1p/CatBoost | 5.038 | 15.178 | 27.019 | **56.489** | 21.672 |
| c3-cat/c3-cat | 5.038 | 15.178 | 27.019 | **56.489** | 21.672 |
| g1-g4/g1-g4 | 4.966 | 15.346 | **26.946** | 56.585 | 21.688 |
| calibration/global_0.25 | 5.803 | 15.398 | **26.779** | **55.955** | 21.889 |
| calibration/global_0.5 | 6.899 | 15.733 | **26.652** | **55.445** | 22.294 |
| calibration/global_1.0 | 9.291 | 16.654 | **26.551** | **54.510** | 23.284 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/XGBoost | **4.582** | **15.041** | 27.722 | 60.087 | 22.341 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/XGBoost | **4.582** | **15.041** | 27.722 | 60.087 | 22.341 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/ST-GNN | **4.483** | **14.003** | 27.987 | 62.314 | 22.601 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/ST-GNN | **4.483** | **14.003** | 27.987 | 62.314 | 22.601 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/Bi-LSTM | **4.321** | **14.483** | 28.185 | 62.338 | 22.679 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/Bi-LSTM | **4.321** | **14.483** | 28.185 | 62.338 | 22.679 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/TFT | **4.500** | **13.522** | 27.796 | 64.310 | 22.919 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/TFT | **4.500** | **13.522** | 27.796 | 64.310 | 22.919 |
| M5_Selection/T1_all20_log1p/TFT | 5.131 | **14.876** | 28.309 | 63.307 | 23.337 |

## Fold_2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10/mae_log | 4.065 | 13.228 | 24.822 | 57.287 | 20.380 |
| c10/macro_hours | 5.250 | **11.587** | **21.862** | **54.653** | **19.558** |
| c10/pooled_hours | 4.815 | **12.166** | **22.757** | **55.015** | **19.688** |
| soft-gate/soft_gate | 4.518 | **12.901** | **23.971** | **56.964** | **20.311** |
| g1/g1 | **4.036** | **13.139** | **24.291** | **57.220** | **20.262** |
| without-g2/without-g2 | **4.028** | **13.067** | **24.439** | **57.169** | **20.256** |
| approach-cat/approach-cat | 4.092 | **13.196** | **24.757** | **56.783** | **20.266** |
| full/full | **4.057** | **13.146** | **24.591** | **57.174** | **20.303** |
| Combined_Modules/C3_Full_Log1p/CatBoost | 4.107 | **13.179** | 24.888 | **56.970** | **20.329** |
| c3-cat/c3-cat | 4.107 | **13.179** | 24.888 | **56.970** | **20.329** |
| history-hour/approach-xgb | **4.062** | **13.130** | **24.761** | **57.216** | **20.333** |
| g1-g4/g1-g4 | **4.018** | **13.166** | **24.460** | 57.587 | **20.362** |
| approach-xgb/approach-xgb | 4.075 | **13.130** | **24.799** | **57.263** | **20.355** |
| history-3h/approach-xgb | **4.047** | **13.087** | **24.801** | 57.376 | **20.360** |
| history-6h/approach-xgb | **4.030** | **13.089** | **24.767** | 57.496 | **20.371** |
| off/off | **4.055** | **13.057** | **24.677** | 57.613 | 20.392 |
| calibration/global_0.25 | 4.883 | 13.350 | **24.592** | **56.762** | 20.613 |
| history-12h/approach-xgb | **4.001** | **13.058** | **24.817** | 58.033 | 20.472 |
| Combined_Modules/C3_Full_Log1p/LightGBM | 4.069 | **13.102** | **24.780** | 58.109 | 20.517 |
| calibration/global_0.5 | 5.869 | 13.552 | **24.412** | **56.258** | 20.947 |
| ordinal/ordinal_soft_gate | 4.729 | 13.706 | **24.348** | 57.799 | 20.816 |
| Combined_Modules/C3_Full_Log1p/TFT | **3.383** | **12.872** | 25.370 | 59.022 | 20.463 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/LightGBM | **3.793** | 13.347 | 24.829 | 59.297 | 20.715 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/LightGBM | **3.793** | 13.347 | 24.829 | 59.297 | 20.715 |
| calibration/global_1.0 | 8.030 | 14.176 | **24.185** | **55.312** | 21.777 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/CatBoost | **3.722** | **12.940** | 25.193 | 60.119 | 20.824 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/CatBoost | **3.722** | **12.940** | 25.193 | 60.119 | 20.824 |
| Combined_Modules/C3_Full_Log1p/Bi-LSTM | **3.750** | 13.287 | 26.617 | 58.988 | 20.880 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/XGBoost | **3.899** | 13.481 | 25.893 | 62.016 | 21.513 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/XGBoost | **3.899** | 13.481 | 25.893 | 62.016 | 21.513 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/ST-GNN | **3.972** | 14.516 | 27.134 | 61.202 | 21.789 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/ST-GNN | **3.972** | 14.516 | 27.134 | 61.202 | 21.789 |
| M4_RTMA/RTMA_32/TFT | 9.319 | 16.178 | 27.659 | **55.278** | 23.239 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/TFT | **3.831** | 13.634 | 27.083 | 63.929 | 22.110 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/TFT | **3.831** | 13.634 | 27.083 | 63.929 | 22.110 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/Bi-LSTM | **3.884** | 14.120 | 27.605 | 63.489 | 22.242 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/Bi-LSTM | **3.884** | 14.120 | 27.605 | 63.489 | 22.242 |

## Fold_3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10/mae_log | 3.946 | 14.266 | 25.823 | 55.779 | 20.796 |
| c10/macro_hours | 4.905 | **12.344** | **23.476** | **55.751** | **20.477** |
| c10/pooled_hours | 4.738 | **12.694** | **23.999** | **55.505** | **20.494** |
| soft-gate/soft_gate | 4.384 | **13.907** | **25.075** | **55.337** | **20.706** |
| g1/g1 | **3.918** | **14.180** | **25.799** | **55.732** | **20.752** |
| history-6h/approach-xgb | **3.931** | **14.196** | 25.857 | **55.688** | **20.758** |
| full/full | 3.955 | 14.312 | **25.762** | **55.658** | **20.775** |
| history-hour/approach-xgb | **3.926** | **14.154** | 25.875 | **55.750** | **20.764** |
| g1-g4/g1-g4 | **3.926** | **14.191** | **25.798** | 55.798 | **20.770** |
| calibration/global_0.25 | 4.637 | 14.293 | **25.577** | **55.268** | 20.949 |
| without-g2/without-g2 | **3.929** | **14.231** | 25.884 | **55.774** | **20.786** |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/LightGBM | **3.350** | **13.664** | **25.543** | 57.270 | **20.721** |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/LightGBM | **3.350** | **13.664** | **25.543** | 57.270 | **20.721** |
| history-3h/approach-xgb | 3.950 | **14.227** | 25.972 | 55.792 | 20.810 |
| calibration/global_0.5 | 5.474 | 14.380 | **25.366** | **54.774** | 21.186 |
| history-12h/approach-xgb | 3.949 | **14.232** | 25.926 | 56.049 | 20.863 |
| off/off | 3.972 | **14.255** | 25.968 | 55.963 | 20.863 |
| ordinal/ordinal_soft_gate | 4.578 | 15.050 | **25.780** | **55.495** | 21.163 |
| calibration/global_1.0 | 7.326 | 14.715 | **25.044** | **53.838** | 21.796 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/XGBoost | **3.369** | **13.671** | 25.834 | 58.415 | 21.028 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/XGBoost | **3.369** | **13.671** | 25.834 | 58.415 | 21.028 |
| M5_Selection/T1_all20_log1p/LightGBM | **3.945** | 14.488 | 26.301 | 56.720 | 21.125 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/CatBoost | **3.349** | **13.508** | 26.203 | 58.539 | 21.067 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/CatBoost | **3.349** | **13.508** | 26.203 | 58.539 | 21.067 |
| M5_Selection/ST1_mi16_log1p/XGBoost | **3.936** | 14.456 | 26.278 | 57.166 | 21.211 |
| M5_Selection/T1_all20_log1p/XGBoost | **3.922** | 14.448 | 26.519 | 57.357 | 21.280 |
| Combined_Modules/C3_Full_Log1p/TFT | **3.748** | 14.335 | 26.215 | 58.178 | 21.321 |
| M5_Selection/ST1_mi16_log1p/Bi-LSTM | **3.922** | **14.078** | 26.391 | 58.276 | 21.404 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/ST-GNN | **3.433** | **13.991** | 26.706 | 59.113 | 21.393 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/ST-GNN | **3.433** | **13.991** | 26.706 | 59.113 | 21.393 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/PatchTST | **3.619** | 14.396 | 26.518 | 58.751 | 21.465 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/PatchTST | **3.619** | 14.396 | 26.518 | 58.751 | 21.465 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/Bi-LSTM | **3.425** | **14.223** | 26.955 | 59.952 | 21.678 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/Bi-LSTM | **3.425** | **14.223** | 26.955 | 59.952 | 21.678 |
| Combined_Modules/C3_Full_Log1p/Bi-LSTM | **3.920** | 15.241 | 27.615 | 58.537 | 21.858 |
| M7_Plus_Conformal/E3_CQR_Mondrian_TripWt/TFT | **3.477** | 14.426 | 28.363 | 61.424 | 22.264 |
| M7_Plus_Conformal/E4_Asym_CQR_0.030_0.070/TFT | **3.477** | 14.426 | 28.363 | 61.424 | 22.264 |
