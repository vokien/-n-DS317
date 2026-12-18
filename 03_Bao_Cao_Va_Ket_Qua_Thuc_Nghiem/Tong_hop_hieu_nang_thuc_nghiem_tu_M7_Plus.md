# Hiệu năng thực nghiệm DS317 từ M7+

Cập nhật ngày 15/12/2026. [Nhật ký toàn bộ thực nghiệm](Nh%E1%BA%ADt%20k%C3%BD%20to%C3%A0n%20b%E1%BB%99%20th%E1%BB%B1c%20nghi%E1%BB%87m%20d%E1%BB%B1%20b%C3%A1o%20ETA.md)

MAE theo giờ. Với mỗi fold và seed, tính trung bình sai số tuyệt đối trên mọi dòng Eval thuộc khoảng ETA thực tế [0,24], (24,48], (48,72] hoặc (72,168]. Gộp ≤168h tính trực tiếp trên mọi dòng thuộc [0,168]. Mỗi ô lấy trung bình đều qua seed 42, 100, 999. Các đợt có thể dùng tập dòng Eval khác nhau. Cần đối chiếu giao thức và mã băm Eval trước khi xếp hạng xuyên đợt.

## M7+ · Hiệu chuẩn khoảng dự báo

Các biến thể có thể dùng chung dự báo điểm. PICP, MPIW và Winkler được lưu trong CSV nguồn. [Dữ liệu gốc](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_all_runs.csv)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Bi-LSTM · E0_M7_Adaptive | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| Bi-LSTM · E0_M7_Global | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| Bi-LSTM · E1_Norm_Mondrian | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| Bi-LSTM · E3_CQR_Mondrian_TripWt | 4,321 | 14,483 | 28,185 | 62,338 | 22,679 |
| Bi-LSTM · E4_Asym_CQR_0.030_0.070 | 4,321 | 14,483 | 28,185 | 62,338 | 22,679 |
| Bi-LSTM · E4_Asym_Norm_0.030_0.070 | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| Bi-LSTM · E5_Delayed_ACI_g0.005 | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| CatBoost · E0_M7_Adaptive | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| CatBoost · E0_M7_Global | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| CatBoost · E1_Norm_Mondrian | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| CatBoost · E3_CQR_Mondrian_TripWt | 4,228 | 13,280 | 26,254 | 58,590 | 21,272 |
| CatBoost · E4_Asym_CQR_0.030_0.070 | 4,228 | 13,280 | 26,254 | 58,590 | 21,272 |
| CatBoost · E4_Asym_Norm_0.030_0.070 | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| CatBoost · E5_Delayed_ACI_g0.005 | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| LightGBM · E0_M7_Adaptive | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| LightGBM · E0_M7_Global | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| LightGBM · E1_Norm_Mondrian | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| LightGBM · E3_CQR_Mondrian_TripWt | 4,391 | 14,524 | 26,493 | 57,890 | 21,497 |
| LightGBM · E4_Asym_CQR_0.030_0.070 | 4,391 | 14,524 | 26,493 | 57,890 | 21,497 |
| LightGBM · E4_Asym_Norm_0.030_0.070 | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| LightGBM · E5_Delayed_ACI_g0.005 | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| PatchTST · E0_M7_Adaptive | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| PatchTST · E0_M7_Global | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| PatchTST · E1_Norm_Mondrian | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| PatchTST · E3_CQR_Mondrian_TripWt | 5,161 | 16,067 | 28,528 | 61,443 | 23,235 |
| PatchTST · E4_Asym_CQR_0.030_0.070 | 5,161 | 16,067 | 28,528 | 61,443 | 23,235 |
| PatchTST · E4_Asym_Norm_0.030_0.070 | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| PatchTST · E5_Delayed_ACI_g0.005 | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| ST-GNN · E0_M7_Adaptive | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| ST-GNN · E0_M7_Global | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| ST-GNN · E1_Norm_Mondrian | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| ST-GNN · E3_CQR_Mondrian_TripWt | 4,483 | 14,003 | 27,987 | 62,314 | 22,601 |
| ST-GNN · E4_Asym_CQR_0.030_0.070 | 4,483 | 14,003 | 27,987 | 62,314 | 22,601 |
| ST-GNN · E4_Asym_Norm_0.030_0.070 | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| ST-GNN · E5_Delayed_ACI_g0.005 | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| TFT · E0_M7_Adaptive | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| TFT · E0_M7_Global | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| TFT · E1_Norm_Mondrian | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| TFT · E3_CQR_Mondrian_TripWt | 4,500 | 13,522 | 27,796 | 64,310 | 22,919 |
| TFT · E4_Asym_CQR_0.030_0.070 | 4,500 | 13,522 | 27,796 | 64,310 | 22,919 |
| TFT · E4_Asym_Norm_0.030_0.070 | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| TFT · E5_Delayed_ACI_g0.005 | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| XGBoost · E0_M7_Adaptive | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| XGBoost · E0_M7_Global | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| XGBoost · E1_Norm_Mondrian | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| XGBoost · E3_CQR_Mondrian_TripWt | 4,582 | 15,041 | 27,722 | 60,087 | 22,341 |
| XGBoost · E4_Asym_CQR_0.030_0.070 | 4,582 | 15,041 | 27,722 | 60,087 | 22,341 |
| XGBoost · E4_Asym_Norm_0.030_0.070 | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| XGBoost · E5_Delayed_ACI_g0.005 | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Bi-LSTM · E0_M7_Adaptive | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| Bi-LSTM · E0_M7_Global | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| Bi-LSTM · E1_Norm_Mondrian | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| Bi-LSTM · E3_CQR_Mondrian_TripWt | 3,884 | 14,120 | 27,605 | 63,489 | 22,242 |
| Bi-LSTM · E4_Asym_CQR_0.030_0.070 | 3,884 | 14,120 | 27,605 | 63,489 | 22,242 |
| Bi-LSTM · E4_Asym_Norm_0.030_0.070 | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| Bi-LSTM · E5_Delayed_ACI_g0.005 | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| CatBoost · E0_M7_Adaptive | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| CatBoost · E0_M7_Global | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| CatBoost · E1_Norm_Mondrian | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| CatBoost · E3_CQR_Mondrian_TripWt | 3,722 | 12,940 | 25,193 | 60,119 | 20,824 |
| CatBoost · E4_Asym_CQR_0.030_0.070 | 3,722 | 12,940 | 25,193 | 60,119 | 20,824 |
| CatBoost · E4_Asym_Norm_0.030_0.070 | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| CatBoost · E5_Delayed_ACI_g0.005 | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| LightGBM · E0_M7_Adaptive | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| LightGBM · E0_M7_Global | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| LightGBM · E1_Norm_Mondrian | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| LightGBM · E3_CQR_Mondrian_TripWt | 3,793 | 13,347 | 24,829 | 59,297 | 20,715 |
| LightGBM · E4_Asym_CQR_0.030_0.070 | 3,793 | 13,347 | 24,829 | 59,297 | 20,715 |
| LightGBM · E4_Asym_Norm_0.030_0.070 | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| LightGBM · E5_Delayed_ACI_g0.005 | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| PatchTST · E0_M7_Adaptive | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| PatchTST · E0_M7_Global | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| PatchTST · E1_Norm_Mondrian | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| PatchTST · E3_CQR_Mondrian_TripWt | 4,263 | 15,340 | 28,195 | 62,955 | 22,594 |
| PatchTST · E4_Asym_CQR_0.030_0.070 | 4,263 | 15,340 | 28,195 | 62,955 | 22,594 |
| PatchTST · E4_Asym_Norm_0.030_0.070 | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| PatchTST · E5_Delayed_ACI_g0.005 | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| ST-GNN · E0_M7_Adaptive | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| ST-GNN · E0_M7_Global | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| ST-GNN · E1_Norm_Mondrian | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| ST-GNN · E3_CQR_Mondrian_TripWt | 3,972 | 14,516 | 27,134 | 61,202 | 21,789 |
| ST-GNN · E4_Asym_CQR_0.030_0.070 | 3,972 | 14,516 | 27,134 | 61,202 | 21,789 |
| ST-GNN · E4_Asym_Norm_0.030_0.070 | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| ST-GNN · E5_Delayed_ACI_g0.005 | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| TFT · E0_M7_Adaptive | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| TFT · E0_M7_Global | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| TFT · E1_Norm_Mondrian | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| TFT · E3_CQR_Mondrian_TripWt | 3,831 | 13,633 | 27,083 | 63,928 | 22,110 |
| TFT · E4_Asym_CQR_0.030_0.070 | 3,831 | 13,633 | 27,083 | 63,928 | 22,110 |
| TFT · E4_Asym_Norm_0.030_0.070 | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| TFT · E5_Delayed_ACI_g0.005 | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| XGBoost · E0_M7_Adaptive | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| XGBoost · E0_M7_Global | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| XGBoost · E1_Norm_Mondrian | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| XGBoost · E3_CQR_Mondrian_TripWt | 3,899 | 13,481 | 25,893 | 62,016 | 21,513 |
| XGBoost · E4_Asym_CQR_0.030_0.070 | 3,899 | 13,481 | 25,893 | 62,016 | 21,513 |
| XGBoost · E4_Asym_Norm_0.030_0.070 | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| XGBoost · E5_Delayed_ACI_g0.005 | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Bi-LSTM · E0_M7_Adaptive | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| Bi-LSTM · E0_M7_Global | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| Bi-LSTM · E1_Norm_Mondrian | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| Bi-LSTM · E3_CQR_Mondrian_TripWt | 3,425 | 14,223 | 26,955 | 59,952 | 21,678 |
| Bi-LSTM · E4_Asym_CQR_0.030_0.070 | 3,425 | 14,223 | 26,955 | 59,952 | 21,678 |
| Bi-LSTM · E4_Asym_Norm_0.030_0.070 | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| Bi-LSTM · E5_Delayed_ACI_g0.005 | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| CatBoost · E0_M7_Adaptive | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| CatBoost · E0_M7_Global | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| CatBoost · E1_Norm_Mondrian | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| CatBoost · E3_CQR_Mondrian_TripWt | 3,349 | 13,508 | 26,203 | 58,539 | 21,067 |
| CatBoost · E4_Asym_CQR_0.030_0.070 | 3,349 | 13,508 | 26,203 | 58,539 | 21,067 |
| CatBoost · E4_Asym_Norm_0.030_0.070 | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| CatBoost · E5_Delayed_ACI_g0.005 | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| LightGBM · E0_M7_Adaptive | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| LightGBM · E0_M7_Global | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| LightGBM · E1_Norm_Mondrian | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| LightGBM · E3_CQR_Mondrian_TripWt | 3,350 | 13,664 | 25,543 | 57,270 | 20,721 |
| LightGBM · E4_Asym_CQR_0.030_0.070 | 3,350 | 13,664 | 25,543 | 57,270 | 20,721 |
| LightGBM · E4_Asym_Norm_0.030_0.070 | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| LightGBM · E5_Delayed_ACI_g0.005 | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| PatchTST · E0_M7_Adaptive | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| PatchTST · E0_M7_Global | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| PatchTST · E1_Norm_Mondrian | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| PatchTST · E3_CQR_Mondrian_TripWt | 3,619 | 14,396 | 26,518 | 58,751 | 21,465 |
| PatchTST · E4_Asym_CQR_0.030_0.070 | 3,619 | 14,396 | 26,518 | 58,751 | 21,465 |
| PatchTST · E4_Asym_Norm_0.030_0.070 | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| PatchTST · E5_Delayed_ACI_g0.005 | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| ST-GNN · E0_M7_Adaptive | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| ST-GNN · E0_M7_Global | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| ST-GNN · E1_Norm_Mondrian | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| ST-GNN · E3_CQR_Mondrian_TripWt | 3,433 | 13,991 | 26,706 | 59,113 | 21,393 |
| ST-GNN · E4_Asym_CQR_0.030_0.070 | 3,433 | 13,991 | 26,706 | 59,113 | 21,393 |
| ST-GNN · E4_Asym_Norm_0.030_0.070 | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| ST-GNN · E5_Delayed_ACI_g0.005 | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| TFT · E0_M7_Adaptive | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| TFT · E0_M7_Global | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| TFT · E1_Norm_Mondrian | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| TFT · E3_CQR_Mondrian_TripWt | 3,477 | 14,426 | 28,363 | 61,424 | 22,264 |
| TFT · E4_Asym_CQR_0.030_0.070 | 3,477 | 14,426 | 28,363 | 61,424 | 22,264 |
| TFT · E4_Asym_Norm_0.030_0.070 | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| TFT · E5_Delayed_ACI_g0.005 | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| XGBoost · E0_M7_Adaptive | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| XGBoost · E0_M7_Global | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| XGBoost · E1_Norm_Mondrian | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| XGBoost · E3_CQR_Mondrian_TripWt | 3,369 | 13,671 | 25,834 | 58,415 | 21,028 |
| XGBoost · E4_Asym_CQR_0.030_0.070 | 3,369 | 13,671 | 25,834 | 58,415 | 21,028 |
| XGBoost · E4_Asym_Norm_0.030_0.070 | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| XGBoost · E5_Delayed_ACI_g0.005 | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |

## Benchmark đối chứng · Baseline, module và pipeline kết hợp

Bổ sung các đối chứng có trong bảng benchmark trên bốn khoảng (các dòng `M4_RTMA`, `C2_Plus_M4_M8`, `C3_Full_Log1p` đã đồng bộ từ `detailed_predictions/` sau RTMA `q1..q4`; các mô hình đơn lẻ không dùng RTMA giữ nguyên từ `benchmark_5horizons`). [Dữ liệu gốc](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_all_runs.csv)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| 00_Baseline · B0 · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| 00_Baseline · B0 · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| 00_Baseline · B0 · LightGBM | 7,530 | 18,177 | 30,703 | 62,159 | 25,142 |
| 00_Baseline · B0 · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| 00_Baseline · B0 · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| 00_Baseline · B0 · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| 00_Baseline · B0 · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| Combined_Modules · C1_M1_M2_M3_M7 · Bi-LSTM | 6,562 | 19,304 | 33,084 | 62,182 | 25,322 |
| Combined_Modules · C1_M1_M2_M3_M7 · CatBoost | 7,148 | 18,419 | 30,937 | 59,532 | 24,488 |
| Combined_Modules · C1_M1_M2_M3_M7 · LightGBM | 6,999 | 17,989 | 30,023 | 59,790 | 24,259 |
| Combined_Modules · C1_M1_M2_M3_M7 · PatchTST | 6,073 | 18,009 | 32,449 | 64,075 | 25,151 |
| Combined_Modules · C1_M1_M2_M3_M7 · ST-GNN | 7,859 | 20,346 | 32,523 | 60,469 | 25,650 |
| Combined_Modules · C1_M1_M2_M3_M7 · TFT | 7,000 | 18,422 | 31,332 | 61,944 | 25,017 |
| Combined_Modules · C1_M1_M2_M3_M7 · XGBoost | 6,696 | 18,217 | 30,058 | 59,167 | 24,048 |
| Combined_Modules · C2_Plus_M4_M8 · Bi-LSTM | 7,028 | 19,043 | 31,304 | 60,762 | 24,903 |
| Combined_Modules · C2_Plus_M4_M8 · CatBoost | 7,112 | 18,409 | 30,764 | 59,252 | 24,386 |
| Combined_Modules · C2_Plus_M4_M8 · LightGBM | 6,954 | 17,995 | 29,754 | 59,307 | 24,097 |
| Combined_Modules · C2_Plus_M4_M8 · PatchTST | 6,871 | 18,397 | 31,098 | 61,159 | 24,734 |
| Combined_Modules · C2_Plus_M4_M8 · ST-GNN | 8,275 | 19,367 | 30,762 | 61,122 | 25,490 |
| Combined_Modules · C2_Plus_M4_M8 · TFT | 8,470 | 22,474 | 35,833 | 63,120 | 27,410 |
| Combined_Modules · C2_Plus_M4_M8 · XGBoost | 7,011 | 18,239 | 29,939 | 58,380 | 23,993 |
| Combined_Modules · C3_Full_Log1p · Bi-LSTM | 5,525 | 16,071 | 29,182 | 60,001 | 23,143 |
| Combined_Modules · C3_Full_Log1p · CatBoost | 5,040 | 15,184 | 27,039 | 56,595 | 21,700 |
| Combined_Modules · C3_Full_Log1p · LightGBM | 5,037 | 15,411 | 27,253 | 56,806 | 21,825 |
| Combined_Modules · C3_Full_Log1p · PatchTST | 5,303 | 15,364 | 28,606 | 60,048 | 22,824 |
| Combined_Modules · C3_Full_Log1p · ST-GNN | 5,212 | 16,213 | 29,540 | 59,686 | 23,026 |
| Combined_Modules · C3_Full_Log1p · TFT | 5,052 | 16,126 | 29,068 | 59,510 | 22,845 |
| Combined_Modules · C3_Full_Log1p · XGBoost | 4,869 | 15,134 | 26,928 | 56,473 | 21,573 |
| M1_Outlier · m1_a · Bi-LSTM | 6,893 | 19,393 | 32,327 | 63,130 | 25,585 |
| M1_Outlier · m1_a · CatBoost | 7,582 | 18,500 | 31,901 | 62,467 | 25,463 |
| M1_Outlier · m1_a · LightGBM | 7,464 | 18,229 | 30,939 | 62,309 | 25,185 |
| M1_Outlier · m1_a · PatchTST | 6,490 | 19,663 | 32,571 | 62,581 | 25,384 |
| M1_Outlier · m1_a · ST-GNN | 7,847 | 19,778 | 32,967 | 62,007 | 25,912 |
| M1_Outlier · m1_a · TFT | 7,592 | 19,009 | 32,328 | 63,832 | 25,939 |
| M1_Outlier · m1_a · XGBoost | 7,168 | 18,350 | 31,433 | 61,171 | 24,901 |
| M1_Outlier · m1_b · Bi-LSTM | 7,176 | 19,007 | 30,990 | 62,481 | 25,289 |
| M1_Outlier · m1_b · CatBoost | 7,628 | 18,390 | 31,338 | 62,056 | 25,288 |
| M1_Outlier · m1_b · LightGBM | 7,535 | 18,494 | 30,925 | 62,462 | 25,303 |
| M1_Outlier · m1_b · PatchTST | 6,389 | 18,788 | 32,147 | 64,439 | 25,497 |
| M1_Outlier · m1_b · ST-GNN | 7,431 | 18,966 | 31,929 | 63,862 | 25,816 |
| M1_Outlier · m1_b · TFT | 7,072 | 18,946 | 34,073 | 64,846 | 26,177 |
| M1_Outlier · m1_b · XGBoost | 7,354 | 18,458 | 30,949 | 61,038 | 24,902 |
| M2_Impute · V0_Baseline · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M2_Impute · V0_Baseline · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| M2_Impute · V0_Baseline · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M2_Impute · V0_Baseline · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M2_Impute · V0_Baseline · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M2_Impute · V0_Baseline · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M2_Impute · V0_Baseline · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| M2_Impute · V1_Solo_Goc · Bi-LSTM | 6,835 | 18,678 | 29,474 | 62,054 | 24,780 |
| M2_Impute · V1_Solo_Goc · CatBoost | 7,534 | 18,406 | 31,792 | 62,533 | 25,430 |
| M2_Impute · V1_Solo_Goc · LightGBM | 7,581 | 18,306 | 30,658 | 61,917 | 25,133 |
| M2_Impute · V1_Solo_Goc · PatchTST | 6,656 | 19,016 | 32,790 | 64,326 | 25,726 |
| M2_Impute · V1_Solo_Goc · ST-GNN | 8,418 | 17,965 | 29,503 | 61,386 | 25,137 |
| M2_Impute · V1_Solo_Goc · TFT | 8,070 | 18,856 | 32,245 | 63,289 | 25,984 |
| M2_Impute · V1_Solo_Goc · XGBoost | 7,217 | 18,422 | 31,252 | 60,994 | 24,882 |
| M2_Impute · V2_Solo_NoiSuy · Bi-LSTM | 6,986 | 18,580 | 30,461 | 62,759 | 25,113 |
| M2_Impute · V2_Solo_NoiSuy · CatBoost | 7,568 | 18,382 | 31,400 | 62,155 | 25,299 |
| M2_Impute · V2_Solo_NoiSuy · LightGBM | 7,594 | 18,176 | 30,628 | 62,039 | 25,132 |
| M2_Impute · V2_Solo_NoiSuy · PatchTST | 6,251 | 18,039 | 31,330 | 63,010 | 24,849 |
| M2_Impute · V2_Solo_NoiSuy · ST-GNN | 8,754 | 18,124 | 29,466 | 60,863 | 25,194 |
| M2_Impute · V2_Solo_NoiSuy · TFT | 7,078 | 17,956 | 32,240 | 64,725 | 25,675 |
| M2_Impute · V2_Solo_NoiSuy · XGBoost | 7,308 | 18,523 | 31,055 | 61,272 | 24,975 |
| M2_Impute · V3_Solo_HinhHoc · Bi-LSTM | 6,697 | 19,320 | 31,890 | 62,609 | 25,319 |
| M2_Impute · V3_Solo_HinhHoc · CatBoost | 7,554 | 18,428 | 31,763 | 62,391 | 25,406 |
| M2_Impute · V3_Solo_HinhHoc · LightGBM | 7,686 | 18,334 | 30,686 | 62,009 | 25,209 |
| M2_Impute · V3_Solo_HinhHoc · PatchTST | 6,972 | 19,749 | 34,717 | 67,460 | 26,987 |
| M2_Impute · V3_Solo_HinhHoc · ST-GNN | 7,682 | 18,499 | 30,794 | 61,681 | 25,199 |
| M2_Impute · V3_Solo_HinhHoc · TFT | 6,867 | 19,163 | 33,121 | 63,858 | 25,791 |
| M2_Impute · V3_Solo_HinhHoc · XGBoost | 7,339 | 18,494 | 31,129 | 61,127 | 24,959 |
| M2_Impute · V4_Full_Combined · Bi-LSTM | 7,564 | 20,580 | 32,742 | 63,516 | 26,288 |
| M2_Impute · V4_Full_Combined · CatBoost | 7,717 | 18,715 | 31,287 | 61,962 | 25,379 |
| M2_Impute · V4_Full_Combined · LightGBM | 7,521 | 18,409 | 30,704 | 61,914 | 25,138 |
| M2_Impute · V4_Full_Combined · PatchTST | 6,236 | 18,872 | 32,480 | 63,561 | 25,308 |
| M2_Impute · V4_Full_Combined · ST-GNN | 8,671 | 18,243 | 29,932 | 60,895 | 25,255 |
| M2_Impute · V4_Full_Combined · TFT | 6,706 | 18,045 | 33,461 | 65,727 | 25,936 |
| M2_Impute · V4_Full_Combined · XGBoost | 7,406 | 18,609 | 31,030 | 60,970 | 24,967 |
| M3_Features · EXP1_G1_Berth · Bi-LSTM | 6,780 | 17,764 | 29,770 | 60,612 | 24,264 |
| M3_Features · EXP1_G1_Berth · CatBoost | 7,079 | 17,872 | 30,277 | 59,567 | 24,258 |
| M3_Features · EXP1_G1_Berth · LightGBM | 7,158 | 18,068 | 29,942 | 59,722 | 24,323 |
| M3_Features · EXP1_G1_Berth · PatchTST | 6,378 | 18,946 | 32,488 | 61,950 | 25,031 |
| M3_Features · EXP1_G1_Berth · ST-GNN | 7,816 | 19,273 | 30,617 | 60,794 | 25,213 |
| M3_Features · EXP1_G1_Berth · TFT | 6,407 | 17,113 | 29,821 | 60,318 | 23,917 |
| M3_Features · EXP1_G1_Berth · XGBoost | 6,861 | 18,475 | 30,395 | 59,168 | 24,229 |
| M3_Features · EXP2_G2_Hydrodynamics · Bi-LSTM | 7,027 | 18,760 | 31,826 | 64,509 | 25,739 |
| M3_Features · EXP2_G2_Hydrodynamics · CatBoost | 7,664 | 18,391 | 31,589 | 62,096 | 25,351 |
| M3_Features · EXP2_G2_Hydrodynamics · LightGBM | 7,591 | 18,428 | 31,059 | 62,192 | 25,281 |
| M3_Features · EXP2_G2_Hydrodynamics · PatchTST | 6,006 | 18,917 | 32,649 | 65,466 | 25,666 |
| M3_Features · EXP2_G2_Hydrodynamics · ST-GNN | 8,421 | 19,127 | 32,885 | 64,148 | 26,473 |
| M3_Features · EXP2_G2_Hydrodynamics · TFT | 6,588 | 17,852 | 31,628 | 62,702 | 24,926 |
| M3_Features · EXP2_G2_Hydrodynamics · XGBoost | 7,450 | 18,487 | 31,476 | 61,288 | 25,089 |
| M3_Features · EXP3_G3_NonlinearETA · Bi-LSTM | 6,467 | 17,825 | 30,379 | 60,776 | 24,280 |
| M3_Features · EXP3_G3_NonlinearETA · CatBoost | 7,164 | 18,211 | 30,901 | 60,574 | 24,677 |
| M3_Features · EXP3_G3_NonlinearETA · LightGBM | 7,003 | 18,161 | 29,325 | 60,294 | 24,323 |
| M3_Features · EXP3_G3_NonlinearETA · PatchTST | 6,558 | 19,043 | 33,349 | 63,861 | 25,666 |
| M3_Features · EXP3_G3_NonlinearETA · ST-GNN | 8,051 | 20,604 | 32,400 | 61,625 | 26,034 |
| M3_Features · EXP3_G3_NonlinearETA · TFT | 6,468 | 18,844 | 33,593 | 63,876 | 25,615 |
| M3_Features · EXP3_G3_NonlinearETA · XGBoost | 6,858 | 17,958 | 30,258 | 60,418 | 24,369 |
| M3_Features · EXP4_G4_Differentials · Bi-LSTM | 6,340 | 17,876 | 30,528 | 60,897 | 24,283 |
| M3_Features · EXP4_G4_Differentials · CatBoost | 7,369 | 17,855 | 30,378 | 60,311 | 24,557 |
| M3_Features · EXP4_G4_Differentials · LightGBM | 7,286 | 17,990 | 29,915 | 59,822 | 24,374 |
| M3_Features · EXP4_G4_Differentials · PatchTST | 7,042 | 18,778 | 33,435 | 65,841 | 26,270 |
| M3_Features · EXP4_G4_Differentials · ST-GNN | 8,668 | 19,031 | 31,671 | 60,404 | 25,562 |
| M3_Features · EXP4_G4_Differentials · TFT | 6,858 | 16,963 | 31,309 | 63,427 | 24,951 |
| M3_Features · EXP4_G4_Differentials · XGBoost | 7,062 | 17,917 | 29,799 | 58,958 | 24,058 |
| M3_Features · EXP5_G5_RollingStats · Bi-LSTM | 7,201 | 17,953 | 29,821 | 61,368 | 24,673 |
| M3_Features · EXP5_G5_RollingStats · CatBoost | 7,587 | 18,446 | 31,368 | 61,804 | 25,240 |
| M3_Features · EXP5_G5_RollingStats · LightGBM | 7,532 | 18,292 | 30,796 | 61,957 | 25,139 |
| M3_Features · EXP5_G5_RollingStats · PatchTST | 6,577 | 18,872 | 32,982 | 63,916 | 25,596 |
| M3_Features · EXP5_G5_RollingStats · ST-GNN | 6,934 | 18,720 | 32,762 | 63,236 | 25,549 |
| M3_Features · EXP5_G5_RollingStats · TFT | 7,923 | 18,820 | 32,445 | 63,544 | 26,001 |
| M3_Features · EXP5_G5_RollingStats · XGBoost | 7,326 | 18,388 | 31,034 | 61,120 | 24,918 |
| M3_Features · EXP6_ALL_Combined · Bi-LSTM | 6,294 | 17,906 | 31,642 | 60,828 | 24,402 |
| M3_Features · EXP6_ALL_Combined · CatBoost | 7,119 | 18,299 | 30,658 | 59,742 | 24,465 |
| M3_Features · EXP6_ALL_Combined · LightGBM | 7,071 | 18,141 | 29,900 | 59,593 | 24,272 |
| M3_Features · EXP6_ALL_Combined · PatchTST | 6,899 | 18,968 | 32,653 | 63,557 | 25,639 |
| M3_Features · EXP6_ALL_Combined · ST-GNN | 7,795 | 18,775 | 30,221 | 60,645 | 24,996 |
| M3_Features · EXP6_ALL_Combined · TFT | 7,004 | 19,542 | 33,307 | 62,428 | 25,657 |
| M3_Features · EXP6_ALL_Combined · XGBoost | 6,810 | 18,287 | 30,033 | 58,777 | 24,028 |
| M4_RTMA · RTMA_32 · Bi-LSTM | 7,645 | 18,198 | 32,325 | 63,208 | 25,647 |
| M4_RTMA · RTMA_32 · CatBoost | 7,936 | 18,019 | 30,945 | 61,773 | 25,224 |
| M4_RTMA · RTMA_32 · LightGBM | 7,928 | 18,490 | 30,958 | 61,854 | 25,347 |
| M4_RTMA · RTMA_32 · PatchTST | 6,708 | 17,678 | 31,048 | 63,141 | 24,948 |
| M4_RTMA · RTMA_32 · ST-GNN | 9,805 | 20,570 | 33,147 | 63,260 | 27,218 |
| M4_RTMA · RTMA_32 · TFT | 11,601 | 19,365 | 32,074 | 63,746 | 27,646 |
| M4_RTMA · RTMA_32 · XGBoost | 7,892 | 18,533 | 30,925 | 60,240 | 24,976 |
| M5_Selection · S1_mi16_raw · Bi-LSTM | 6,237 | 18,725 | 31,693 | 62,426 | 24,928 |
| M5_Selection · S1_mi16_raw · CatBoost | 7,602 | 18,615 | 31,426 | 61,941 | 25,324 |
| M5_Selection · S1_mi16_raw · LightGBM | 7,577 | 18,389 | 30,683 | 62,284 | 25,236 |
| M5_Selection · S1_mi16_raw · PatchTST | 5,854 | 17,994 | 32,748 | 64,231 | 25,149 |
| M5_Selection · S1_mi16_raw · ST-GNN | 7,589 | 18,801 | 32,045 | 61,657 | 25,383 |
| M5_Selection · S1_mi16_raw · TFT | 6,630 | 18,069 | 31,330 | 63,028 | 25,017 |
| M5_Selection · S1_mi16_raw · XGBoost | 7,328 | 18,617 | 31,211 | 61,151 | 25,002 |
| M5_Selection · S2_mi12_raw · Bi-LSTM | 7,807 | 18,720 | 30,542 | 60,218 | 24,931 |
| M5_Selection · S2_mi12_raw · CatBoost | 7,630 | 18,704 | 31,499 | 62,111 | 25,403 |
| M5_Selection · S2_mi12_raw · LightGBM | 7,595 | 18,531 | 31,175 | 61,885 | 25,253 |
| M5_Selection · S2_mi12_raw · PatchTST | 6,713 | 18,129 | 31,811 | 61,283 | 24,738 |
| M5_Selection · S2_mi12_raw · ST-GNN | 6,960 | 19,208 | 32,578 | 61,697 | 25,300 |
| M5_Selection · S2_mi12_raw · TFT | 6,599 | 17,443 | 31,221 | 61,153 | 24,441 |
| M5_Selection · S2_mi12_raw · XGBoost | 7,486 | 18,478 | 31,507 | 61,205 | 25,086 |
| M5_Selection · ST1_mi16_log1p · Bi-LSTM | 5,576 | 17,781 | 31,761 | 62,722 | 24,516 |
| M5_Selection · ST1_mi16_log1p · CatBoost | 5,156 | 15,364 | 27,700 | 58,786 | 22,367 |
| M5_Selection · ST1_mi16_log1p · LightGBM | 5,095 | 15,534 | 27,938 | 58,718 | 22,393 |
| M5_Selection · ST1_mi16_log1p · PatchTST | 5,237 | 15,893 | 29,164 | 61,356 | 23,303 |
| M5_Selection · ST1_mi16_log1p · ST-GNN | 5,618 | 17,166 | 30,320 | 60,928 | 23,793 |
| M5_Selection · ST1_mi16_log1p · TFT | 5,471 | 15,873 | 28,351 | 60,847 | 23,145 |
| M5_Selection · ST1_mi16_log1p · XGBoost | 5,119 | 15,596 | 27,947 | 58,855 | 22,449 |
| M5_Selection · ST2_mi12_log1p · Bi-LSTM | 5,145 | 17,252 | 30,549 | 60,110 | 23,468 |
| M5_Selection · ST2_mi12_log1p · CatBoost | 5,274 | 15,632 | 27,879 | 58,431 | 22,423 |
| M5_Selection · ST2_mi12_log1p · LightGBM | 5,286 | 15,989 | 28,128 | 58,718 | 22,604 |
| M5_Selection · ST2_mi12_log1p · PatchTST | 5,202 | 16,156 | 29,568 | 62,812 | 23,720 |
| M5_Selection · ST2_mi12_log1p · ST-GNN | 5,312 | 15,515 | 28,231 | 58,481 | 22,473 |
| M5_Selection · ST2_mi12_log1p · TFT | 4,999 | 15,219 | 28,250 | 61,926 | 23,043 |
| M5_Selection · ST2_mi12_log1p · XGBoost | 5,128 | 15,650 | 28,398 | 59,018 | 22,560 |
| M5_Selection · T1_all20_log1p · Bi-LSTM | 5,693 | 16,712 | 29,950 | 62,729 | 24,087 |
| M5_Selection · T1_all20_log1p · CatBoost | 5,188 | 15,506 | 27,610 | 58,506 | 22,337 |
| M5_Selection · T1_all20_log1p · LightGBM | 5,244 | 15,843 | 27,760 | 58,599 | 22,476 |
| M5_Selection · T1_all20_log1p · PatchTST | 5,402 | 17,350 | 30,077 | 61,389 | 23,823 |
| M5_Selection · T1_all20_log1p · ST-GNN | 5,649 | 17,401 | 30,878 | 61,652 | 24,101 |
| M5_Selection · T1_all20_log1p · TFT | 5,131 | 14,876 | 28,309 | 63,307 | 23,337 |
| M5_Selection · T1_all20_log1p · XGBoost | 5,163 | 15,681 | 27,916 | 58,941 | 22,500 |
| M5_Selection · T1_all20_log1p_smear · Bi-LSTM | 18,587 | 48,202 | 69,201 | 108,142 | 51,934 |
| M5_Selection · T1_all20_log1p_smear · CatBoost | 17,892 | 46,057 | 65,135 | 101,680 | 49,142 |
| M5_Selection · T1_all20_log1p_smear · LightGBM | 17,974 | 46,838 | 65,819 | 102,067 | 49,530 |
| M5_Selection · T1_all20_log1p_smear · PatchTST | 17,385 | 48,033 | 69,552 | 103,264 | 50,363 |
| M5_Selection · T1_all20_log1p_smear · ST-GNN | 18,511 | 49,648 | 72,466 | 107,423 | 52,468 |
| M5_Selection · T1_all20_log1p_smear · TFT | 17,125 | 43,366 | 63,786 | 106,303 | 49,075 |
| M5_Selection · T1_all20_log1p_smear · XGBoost | 17,823 | 46,343 | 65,369 | 102,475 | 49,383 |
| M6_AsymLoss · A0.5_a0.5 · Bi-LSTM | 8,033 | 20,285 | 32,824 | 62,783 | 26,255 |
| M6_AsymLoss · A0.5_a0.5 · CatBoost | 8,907 | 20,623 | 34,178 | 64,228 | 27,200 |
| M6_AsymLoss · A0.5_a0.5 · LightGBM | 9,585 | 20,214 | 31,783 | 62,099 | 26,600 |
| M6_AsymLoss · A0.5_a0.5 · PatchTST | 7,839 | 21,564 | 34,802 | 66,389 | 27,527 |
| M6_AsymLoss · A0.5_a0.5 · ST-GNN | 9,236 | 21,583 | 33,236 | 62,600 | 27,078 |
| M6_AsymLoss · A0.5_a0.5 · TFT | 10,914 | 21,005 | 33,948 | 64,509 | 28,139 |
| M6_AsymLoss · A0.5_a0.5 · XGBoost | 8,943 | 20,335 | 32,698 | 61,188 | 26,279 |
| M6_AsymLoss · A2.0_a2.0 · Bi-LSTM | 9,713 | 24,899 | 36,195 | 62,243 | 28,341 |
| M6_AsymLoss · A2.0_a2.0 · CatBoost | 12,007 | 26,502 | 40,930 | 69,008 | 31,793 |
| M6_AsymLoss · A2.0_a2.0 · LightGBM | 11,551 | 24,960 | 35,900 | 64,663 | 29,612 |
| M6_AsymLoss · A2.0_a2.0 · PatchTST | 9,008 | 22,632 | 36,864 | 68,479 | 29,014 |
| M6_AsymLoss · A2.0_a2.0 · ST-GNN | 11,870 | 27,583 | 40,213 | 67,920 | 31,637 |
| M6_AsymLoss · A2.0_a2.0 · TFT | 12,749 | 25,122 | 38,970 | 68,726 | 31,452 |
| M6_AsymLoss · A2.0_a2.0 · XGBoost | 10,698 | 24,586 | 36,779 | 63,676 | 29,070 |
| M6_AsymLoss · V0c_a0.0 · Bi-LSTM | 6,411 | 18,671 | 31,181 | 63,048 | 25,054 |
| M6_AsymLoss · V0c_a0.0 · CatBoost | 7,599 | 18,588 | 31,859 | 61,938 | 25,375 |
| M6_AsymLoss · V0c_a0.0 · LightGBM | 8,237 | 18,198 | 30,600 | 61,743 | 25,341 |
| M6_AsymLoss · V0c_a0.0 · PatchTST | 7,171 | 19,987 | 33,769 | 66,172 | 26,704 |
| M6_AsymLoss · V0c_a0.0 · ST-GNN | 8,712 | 20,424 | 30,829 | 60,468 | 25,799 |
| M6_AsymLoss · V0c_a0.0 · TFT | 8,478 | 18,810 | 32,915 | 64,773 | 26,574 |
| M6_AsymLoss · V0c_a0.0 · XGBoost | 8,126 | 18,338 | 30,668 | 60,410 | 25,039 |
| M6_AsymLoss · V1_a1.0 · Bi-LSTM | 8,907 | 20,804 | 32,354 | 62,157 | 26,538 |
| M6_AsymLoss · V1_a1.0 · CatBoost | 10,309 | 22,854 | 36,822 | 65,831 | 29,002 |
| M6_AsymLoss · V1_a1.0 · LightGBM | 10,745 | 22,262 | 33,886 | 63,152 | 28,064 |
| M6_AsymLoss · V1_a1.0 · PatchTST | 7,139 | 20,255 | 34,947 | 66,562 | 26,994 |
| M6_AsymLoss · V1_a1.0 · ST-GNN | 9,856 | 23,647 | 36,911 | 66,564 | 29,170 |
| M6_AsymLoss · V1_a1.0 · TFT | 11,723 | 22,556 | 34,885 | 64,765 | 29,032 |
| M6_AsymLoss · V1_a1.0 · XGBoost | 9,312 | 21,770 | 33,863 | 62,438 | 27,188 |
| M6_AsymLoss · V2_a1.5 · Bi-LSTM | 9,755 | 23,167 | 35,924 | 63,473 | 28,210 |
| M6_AsymLoss · V2_a1.5 · CatBoost | 11,406 | 24,967 | 38,790 | 67,273 | 30,520 |
| M6_AsymLoss · V2_a1.5 · LightGBM | 10,795 | 23,667 | 34,988 | 64,043 | 28,746 |
| M6_AsymLoss · V2_a1.5 · PatchTST | 8,633 | 22,746 | 36,671 | 67,918 | 28,733 |
| M6_AsymLoss · V2_a1.5 · ST-GNN | 10,335 | 26,109 | 39,094 | 67,994 | 30,534 |
| M6_AsymLoss · V2_a1.5 · TFT | 11,919 | 25,142 | 39,726 | 68,657 | 31,216 |
| M6_AsymLoss · V2_a1.5 · XGBoost | 10,031 | 23,299 | 35,492 | 63,245 | 28,231 |
| M6_AsymLoss · V3_a2.5 · Bi-LSTM | 10,798 | 23,936 | 35,450 | 62,423 | 28,516 |
| M6_AsymLoss · V3_a2.5 · CatBoost | 12,560 | 27,561 | 42,438 | 70,191 | 32,727 |
| M6_AsymLoss · V3_a2.5 · LightGBM | 12,217 | 25,722 | 36,616 | 65,285 | 30,298 |
| M6_AsymLoss · V3_a2.5 · PatchTST | 8,638 | 23,964 | 37,475 | 68,082 | 29,141 |
| M6_AsymLoss · V3_a2.5 · ST-GNN | 12,442 | 28,431 | 41,050 | 67,616 | 32,104 |
| M6_AsymLoss · V3_a2.5 · TFT | 12,009 | 25,979 | 40,730 | 70,144 | 31,908 |
| M6_AsymLoss · V3_a2.5 · XGBoost | 11,268 | 25,585 | 37,568 | 64,464 | 29,814 |
| M7_Intervals · M7_Adaptive · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Intervals · M7_Adaptive · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| M7_Intervals · M7_Adaptive · LightGBM | 7,532 | 18,181 | 30,703 | 62,159 | 25,144 |
| M7_Intervals · M7_Adaptive · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Intervals · M7_Adaptive · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Intervals · M7_Adaptive · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Intervals · M7_Adaptive · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| M7_Intervals · M7_Global · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Intervals · M7_Global · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| M7_Intervals · M7_Global · LightGBM | 7,532 | 18,181 | 30,703 | 62,159 | 25,144 |
| M7_Intervals · M7_Global · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Intervals · M7_Global · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Intervals · M7_Global · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Intervals · M7_Global · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| M7_Plus_Conformal · E0_M7_Adaptive · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Plus_Conformal · E0_M7_Adaptive · CatBoost | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| M7_Plus_Conformal · E0_M7_Adaptive · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M7_Plus_Conformal · E0_M7_Adaptive · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Plus_Conformal · E0_M7_Adaptive · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Plus_Conformal · E0_M7_Adaptive · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Plus_Conformal · E0_M7_Adaptive · XGBoost | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| M7_Plus_Conformal · E0_M7_Global · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Plus_Conformal · E0_M7_Global · CatBoost | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| M7_Plus_Conformal · E0_M7_Global · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M7_Plus_Conformal · E0_M7_Global · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Plus_Conformal · E0_M7_Global · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Plus_Conformal · E0_M7_Global · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Plus_Conformal · E0_M7_Global · XGBoost | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| M7_Plus_Conformal · E1_Norm_Mondrian · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Plus_Conformal · E1_Norm_Mondrian · CatBoost | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| M7_Plus_Conformal · E1_Norm_Mondrian · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M7_Plus_Conformal · E1_Norm_Mondrian · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Plus_Conformal · E1_Norm_Mondrian · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Plus_Conformal · E1_Norm_Mondrian · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Plus_Conformal · E1_Norm_Mondrian · XGBoost | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · Bi-LSTM | 4,321 | 14,483 | 28,185 | 62,338 | 22,679 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · CatBoost | 4,228 | 13,280 | 26,254 | 58,590 | 21,272 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · LightGBM | 4,391 | 14,524 | 26,493 | 57,890 | 21,497 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · PatchTST | 5,161 | 16,067 | 28,528 | 61,443 | 23,235 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · ST-GNN | 4,483 | 14,003 | 27,987 | 62,314 | 22,601 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · TFT | 4,500 | 13,522 | 27,796 | 64,310 | 22,919 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · XGBoost | 4,582 | 15,041 | 27,722 | 60,087 | 22,341 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · Bi-LSTM | 4,321 | 14,483 | 28,185 | 62,338 | 22,679 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · CatBoost | 4,228 | 13,280 | 26,254 | 58,590 | 21,272 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · LightGBM | 4,391 | 14,524 | 26,493 | 57,890 | 21,497 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · PatchTST | 5,161 | 16,067 | 28,528 | 61,443 | 23,235 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · ST-GNN | 4,483 | 14,003 | 27,987 | 62,314 | 22,601 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · TFT | 4,500 | 13,522 | 27,796 | 64,310 | 22,919 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · XGBoost | 4,582 | 15,041 | 27,722 | 60,087 | 22,341 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · CatBoost | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · XGBoost | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · CatBoost | 7,487 | 18,529 | 31,716 | 61,950 | 25,297 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · LightGBM | 7,531 | 18,180 | 30,705 | 62,159 | 25,143 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · XGBoost | 7,415 | 18,384 | 31,105 | 61,063 | 24,950 |
| M8_Enrichment · EXP1_TH2a_C8 · Bi-LSTM | 7,085 | 17,989 | 30,173 | 60,776 | 24,545 |
| M8_Enrichment · EXP1_TH2a_C8 · CatBoost | 7,609 | 17,876 | 31,485 | 62,230 | 25,232 |
| M8_Enrichment · EXP1_TH2a_C8 · LightGBM | 7,367 | 18,043 | 30,638 | 62,215 | 25,048 |
| M8_Enrichment · EXP1_TH2a_C8 · PatchTST | 5,590 | 17,336 | 31,790 | 63,883 | 24,676 |
| M8_Enrichment · EXP1_TH2a_C8 · ST-GNN | 7,852 | 19,698 | 32,291 | 63,011 | 26,035 |
| M8_Enrichment · EXP1_TH2a_C8 · TFT | 6,658 | 18,639 | 32,235 | 61,040 | 24,858 |
| M8_Enrichment · EXP1_TH2a_C8 · XGBoost | 7,357 | 18,602 | 31,011 | 61,735 | 25,113 |
| M8_Enrichment · EXP2_TH2b_C10 · Bi-LSTM | 6,654 | 18,596 | 31,458 | 61,933 | 24,929 |
| M8_Enrichment · EXP2_TH2b_C10 · CatBoost | 7,421 | 18,357 | 30,106 | 59,790 | 24,538 |
| M8_Enrichment · EXP2_TH2b_C10 · LightGBM | 7,143 | 18,182 | 29,598 | 60,276 | 24,419 |
| M8_Enrichment · EXP2_TH2b_C10 · PatchTST | 5,995 | 18,485 | 31,048 | 60,749 | 24,310 |
| M8_Enrichment · EXP2_TH2b_C10 · ST-GNN | 7,455 | 19,271 | 32,352 | 62,761 | 25,726 |
| M8_Enrichment · EXP2_TH2b_C10 · TFT | 7,028 | 18,511 | 32,331 | 61,624 | 25,120 |
| M8_Enrichment · EXP2_TH2b_C10 · XGBoost | 6,862 | 18,116 | 30,105 | 59,477 | 24,175 |
| M8_Enrichment · EXP3_TH2_Full · Bi-LSTM | 7,284 | 18,167 | 29,604 | 59,684 | 24,352 |
| M8_Enrichment · EXP3_TH2_Full · CatBoost | 7,221 | 17,639 | 30,332 | 60,535 | 24,486 |
| M8_Enrichment · EXP3_TH2_Full · LightGBM | 6,937 | 17,506 | 29,688 | 60,678 | 24,281 |
| M8_Enrichment · EXP3_TH2_Full · PatchTST | 6,014 | 18,205 | 31,550 | 63,138 | 24,850 |
| M8_Enrichment · EXP3_TH2_Full · ST-GNN | 8,577 | 18,774 | 30,327 | 60,688 | 25,339 |
| M8_Enrichment · EXP3_TH2_Full · TFT | 6,737 | 19,556 | 32,318 | 62,223 | 25,370 |
| M8_Enrichment · EXP3_TH2_Full · XGBoost | 6,762 | 17,692 | 30,130 | 60,331 | 24,231 |
| M8_Enrichment · EXP4_CleanTrain · Bi-LSTM | 6,560 | 18,389 | 32,676 | 61,855 | 24,981 |
| M8_Enrichment · EXP4_CleanTrain · CatBoost | 7,136 | 17,320 | 30,103 | 60,140 | 24,262 |
| M8_Enrichment · EXP4_CleanTrain · LightGBM | 6,899 | 17,935 | 29,673 | 60,500 | 24,320 |
| M8_Enrichment · EXP4_CleanTrain · PatchTST | 6,036 | 17,852 | 32,757 | 64,130 | 25,165 |
| M8_Enrichment · EXP4_CleanTrain · ST-GNN | 7,497 | 19,767 | 32,031 | 62,894 | 25,836 |
| M8_Enrichment · EXP4_CleanTrain · TFT | 6,614 | 18,465 | 31,386 | 61,794 | 24,853 |
| M8_Enrichment · EXP4_CleanTrain · XGBoost | 6,801 | 17,574 | 29,820 | 59,307 | 23,951 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| 00_Baseline · B0 · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| 00_Baseline · B0 · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| 00_Baseline · B0 · LightGBM | 6,904 | 16,903 | 29,729 | 64,400 | 24,594 |
| 00_Baseline · B0 · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| 00_Baseline · B0 · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| 00_Baseline · B0 · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| 00_Baseline · B0 · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| Combined_Modules · C1_M1_M2_M3_M7 · Bi-LSTM | 5,007 | 15,447 | 28,875 | 63,425 | 23,130 |
| Combined_Modules · C1_M1_M2_M3_M7 · CatBoost | 6,422 | 16,626 | 29,474 | 61,200 | 23,611 |
| Combined_Modules · C1_M1_M2_M3_M7 · LightGBM | 6,423 | 16,583 | 28,148 | 61,977 | 23,580 |
| Combined_Modules · C1_M1_M2_M3_M7 · PatchTST | 6,122 | 16,758 | 30,503 | 63,317 | 24,102 |
| Combined_Modules · C1_M1_M2_M3_M7 · ST-GNN | 6,547 | 17,419 | 29,481 | 62,650 | 24,135 |
| Combined_Modules · C1_M1_M2_M3_M7 · TFT | 6,585 | 16,888 | 28,269 | 61,100 | 23,556 |
| Combined_Modules · C1_M1_M2_M3_M7 · XGBoost | 6,164 | 16,188 | 27,919 | 61,276 | 23,209 |
| Combined_Modules · C2_Plus_M4_M8 · Bi-LSTM | 5,356 | 15,420 | 27,808 | 61,075 | 22,612 |
| Combined_Modules · C2_Plus_M4_M8 · CatBoost | 6,147 | 16,118 | 28,652 | 60,321 | 23,079 |
| Combined_Modules · C2_Plus_M4_M8 · LightGBM | 6,100 | 15,810 | 27,355 | 61,145 | 22,988 |
| Combined_Modules · C2_Plus_M4_M8 · PatchTST | 4,834 | 14,191 | 27,166 | 61,519 | 22,144 |
| Combined_Modules · C2_Plus_M4_M8 · ST-GNN | 6,281 | 16,737 | 28,481 | 60,658 | 23,319 |
| Combined_Modules · C2_Plus_M4_M8 · TFT | 5,078 | 14,545 | 27,638 | 61,917 | 22,463 |
| Combined_Modules · C2_Plus_M4_M8 · XGBoost | 5,924 | 15,539 | 27,165 | 60,046 | 22,604 |
| Combined_Modules · C3_Full_Log1p · Bi-LSTM | 3,729 | 13,107 | 26,240 | 57,989 | 20,555 |
| Combined_Modules · C3_Full_Log1p · CatBoost | 4,111 | 13,217 | 24,993 | 57,260 | 20,416 |
| Combined_Modules · C3_Full_Log1p · LightGBM | 4,073 | 13,134 | 24,871 | 58,366 | 20,593 |
| Combined_Modules · C3_Full_Log1p · PatchTST | 4,108 | 13,833 | 26,790 | 59,808 | 21,334 |
| Combined_Modules · C3_Full_Log1p · ST-GNN | 4,058 | 14,395 | 27,157 | 59,348 | 21,391 |
| Combined_Modules · C3_Full_Log1p · TFT | 3,381 | 12,831 | 25,283 | 58,688 | 20,366 |
| Combined_Modules · C3_Full_Log1p · XGBoost | 4,069 | 13,266 | 24,934 | 57,571 | 20,465 |
| M1_Outlier · m1_a · Bi-LSTM | 6,047 | 17,334 | 30,518 | 65,689 | 24,692 |
| M1_Outlier · m1_a · CatBoost | 7,024 | 17,141 | 30,258 | 64,059 | 24,700 |
| M1_Outlier · m1_a · LightGBM | 6,807 | 16,930 | 29,610 | 64,243 | 24,510 |
| M1_Outlier · m1_a · PatchTST | 5,606 | 17,084 | 31,674 | 68,206 | 25,170 |
| M1_Outlier · m1_a · ST-GNN | 6,201 | 17,231 | 31,599 | 65,575 | 24,914 |
| M1_Outlier · m1_a · TFT | 6,013 | 16,849 | 30,643 | 64,553 | 24,384 |
| M1_Outlier · m1_a · XGBoost | 6,835 | 16,936 | 29,433 | 64,827 | 24,631 |
| M1_Outlier · m1_b · Bi-LSTM | 5,479 | 17,138 | 31,121 | 64,683 | 24,320 |
| M1_Outlier · m1_b · CatBoost | 7,118 | 17,252 | 30,109 | 64,691 | 24,882 |
| M1_Outlier · m1_b · LightGBM | 6,904 | 17,037 | 30,016 | 64,634 | 24,717 |
| M1_Outlier · m1_b · PatchTST | 5,693 | 16,187 | 29,709 | 64,317 | 23,894 |
| M1_Outlier · m1_b · ST-GNN | 7,612 | 17,648 | 30,648 | 63,946 | 25,085 |
| M1_Outlier · m1_b · TFT | 6,204 | 16,251 | 29,984 | 65,581 | 24,422 |
| M1_Outlier · m1_b · XGBoost | 6,815 | 16,997 | 29,204 | 64,553 | 24,551 |
| M2_Impute · V0_Baseline · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M2_Impute · V0_Baseline · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| M2_Impute · V0_Baseline · LightGBM | 6,905 | 16,903 | 29,729 | 64,400 | 24,594 |
| M2_Impute · V0_Baseline · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M2_Impute · V0_Baseline · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M2_Impute · V0_Baseline · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M2_Impute · V0_Baseline · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| M2_Impute · V1_Solo_Goc · Bi-LSTM | 6,558 | 17,323 | 29,689 | 64,980 | 24,664 |
| M2_Impute · V1_Solo_Goc · CatBoost | 7,178 | 17,143 | 30,246 | 64,605 | 24,887 |
| M2_Impute · V1_Solo_Goc · LightGBM | 6,889 | 17,021 | 29,831 | 64,628 | 24,679 |
| M2_Impute · V1_Solo_Goc · PatchTST | 5,903 | 16,746 | 29,737 | 64,318 | 24,122 |
| M2_Impute · V1_Solo_Goc · ST-GNN | 6,964 | 18,658 | 32,822 | 65,534 | 25,664 |
| M2_Impute · V1_Solo_Goc · TFT | 6,282 | 15,810 | 28,503 | 62,805 | 23,566 |
| M2_Impute · V1_Solo_Goc · XGBoost | 6,617 | 16,899 | 29,687 | 64,671 | 24,536 |
| M2_Impute · V2_Solo_NoiSuy · Bi-LSTM | 6,566 | 16,805 | 28,993 | 64,159 | 24,269 |
| M2_Impute · V2_Solo_NoiSuy · CatBoost | 7,106 | 17,181 | 30,038 | 64,099 | 24,732 |
| M2_Impute · V2_Solo_NoiSuy · LightGBM | 6,944 | 17,105 | 29,686 | 64,459 | 24,666 |
| M2_Impute · V2_Solo_NoiSuy · PatchTST | 5,915 | 16,646 | 30,448 | 65,531 | 24,439 |
| M2_Impute · V2_Solo_NoiSuy · ST-GNN | 6,217 | 17,913 | 32,104 | 65,110 | 24,986 |
| M2_Impute · V2_Solo_NoiSuy · TFT | 6,293 | 16,644 | 29,884 | 62,768 | 23,957 |
| M2_Impute · V2_Solo_NoiSuy · XGBoost | 6,793 | 16,949 | 29,513 | 65,033 | 24,675 |
| M2_Impute · V3_Solo_HinhHoc · Bi-LSTM | 7,091 | 16,627 | 29,165 | 64,706 | 24,592 |
| M2_Impute · V3_Solo_HinhHoc · CatBoost | 7,023 | 17,085 | 29,932 | 64,198 | 24,675 |
| M2_Impute · V3_Solo_HinhHoc · LightGBM | 6,851 | 17,054 | 29,829 | 64,438 | 24,628 |
| M2_Impute · V3_Solo_HinhHoc · PatchTST | 5,825 | 16,989 | 30,915 | 65,931 | 24,623 |
| M2_Impute · V3_Solo_HinhHoc · ST-GNN | 7,064 | 17,986 | 30,854 | 64,041 | 24,986 |
| M2_Impute · V3_Solo_HinhHoc · TFT | 6,416 | 16,222 | 28,764 | 61,237 | 23,437 |
| M2_Impute · V3_Solo_HinhHoc · XGBoost | 8,273 | 17,056 | 28,742 | 63,728 | 24,919 |
| M2_Impute · V4_Full_Combined · Bi-LSTM | 6,497 | 16,631 | 28,675 | 64,472 | 24,224 |
| M2_Impute · V4_Full_Combined · CatBoost | 7,101 | 17,187 | 30,293 | 64,283 | 24,801 |
| M2_Impute · V4_Full_Combined · LightGBM | 6,837 | 16,983 | 30,067 | 64,687 | 24,694 |
| M2_Impute · V4_Full_Combined · PatchTST | 5,952 | 17,317 | 31,175 | 63,953 | 24,399 |
| M2_Impute · V4_Full_Combined · ST-GNN | 6,855 | 18,464 | 32,453 | 66,895 | 25,815 |
| M2_Impute · V4_Full_Combined · TFT | 6,199 | 16,655 | 30,331 | 64,456 | 24,359 |
| M2_Impute · V4_Full_Combined · XGBoost | 6,630 | 16,780 | 29,240 | 64,731 | 24,470 |
| M3_Features · EXP1_G1_Berth · Bi-LSTM | 6,085 | 16,724 | 28,601 | 61,637 | 23,436 |
| M3_Features · EXP1_G1_Berth · CatBoost | 6,618 | 16,464 | 28,768 | 61,526 | 23,633 |
| M3_Features · EXP1_G1_Berth · LightGBM | 6,638 | 16,229 | 28,398 | 62,202 | 23,670 |
| M3_Features · EXP1_G1_Berth · PatchTST | 5,812 | 16,471 | 28,949 | 60,670 | 23,113 |
| M3_Features · EXP1_G1_Berth · ST-GNN | 7,163 | 17,131 | 29,283 | 61,219 | 24,004 |
| M3_Features · EXP1_G1_Berth · TFT | 6,200 | 16,642 | 28,140 | 59,328 | 22,942 |
| M3_Features · EXP1_G1_Berth · XGBoost | 6,265 | 16,268 | 28,349 | 62,197 | 23,520 |
| M3_Features · EXP2_G2_Hydrodynamics · Bi-LSTM | 5,754 | 16,354 | 30,201 | 64,552 | 24,071 |
| M3_Features · EXP2_G2_Hydrodynamics · CatBoost | 7,329 | 17,115 | 30,197 | 63,766 | 24,755 |
| M3_Features · EXP2_G2_Hydrodynamics · LightGBM | 6,953 | 16,966 | 29,699 | 64,907 | 24,739 |
| M3_Features · EXP2_G2_Hydrodynamics · PatchTST | 6,162 | 16,195 | 29,603 | 63,891 | 24,000 |
| M3_Features · EXP2_G2_Hydrodynamics · ST-GNN | 6,470 | 17,755 | 30,866 | 64,848 | 24,824 |
| M3_Features · EXP2_G2_Hydrodynamics · TFT | 6,409 | 16,538 | 30,431 | 63,656 | 24,255 |
| M3_Features · EXP2_G2_Hydrodynamics · XGBoost | 6,769 | 16,812 | 29,308 | 63,757 | 24,328 |
| M3_Features · EXP3_G3_NonlinearETA · Bi-LSTM | 5,309 | 16,463 | 29,782 | 63,746 | 23,683 |
| M3_Features · EXP3_G3_NonlinearETA · CatBoost | 6,754 | 16,802 | 29,566 | 62,977 | 24,186 |
| M3_Features · EXP3_G3_NonlinearETA · LightGBM | 6,514 | 16,787 | 28,721 | 63,017 | 23,965 |
| M3_Features · EXP3_G3_NonlinearETA · PatchTST | 5,437 | 16,863 | 31,303 | 65,628 | 24,441 |
| M3_Features · EXP3_G3_NonlinearETA · ST-GNN | 6,115 | 18,054 | 32,330 | 65,286 | 25,040 |
| M3_Features · EXP3_G3_NonlinearETA · TFT | 5,352 | 16,145 | 29,281 | 64,898 | 23,815 |
| M3_Features · EXP3_G3_NonlinearETA · XGBoost | 6,496 | 16,529 | 28,022 | 62,505 | 23,707 |
| M3_Features · EXP4_G4_Differentials · Bi-LSTM | 6,261 | 16,806 | 28,617 | 62,199 | 23,654 |
| M3_Features · EXP4_G4_Differentials · CatBoost | 6,804 | 16,537 | 28,936 | 62,140 | 23,880 |
| M3_Features · EXP4_G4_Differentials · LightGBM | 6,679 | 16,485 | 28,568 | 61,991 | 23,730 |
| M3_Features · EXP4_G4_Differentials · PatchTST | 5,637 | 16,424 | 28,827 | 62,721 | 23,459 |
| M3_Features · EXP4_G4_Differentials · ST-GNN | 7,135 | 17,193 | 30,192 | 61,484 | 24,171 |
| M3_Features · EXP4_G4_Differentials · TFT | 6,267 | 16,274 | 30,238 | 63,605 | 24,119 |
| M3_Features · EXP4_G4_Differentials · XGBoost | 6,352 | 16,252 | 28,522 | 62,096 | 23,565 |
| M3_Features · EXP5_G5_RollingStats · Bi-LSTM | 6,650 | 17,600 | 30,376 | 64,569 | 24,748 |
| M3_Features · EXP5_G5_RollingStats · CatBoost | 7,243 | 17,237 | 30,547 | 64,745 | 25,007 |
| M3_Features · EXP5_G5_RollingStats · LightGBM | 6,843 | 16,977 | 29,970 | 64,569 | 24,659 |
| M3_Features · EXP5_G5_RollingStats · PatchTST | 5,521 | 16,921 | 30,355 | 64,256 | 24,070 |
| M3_Features · EXP5_G5_RollingStats · ST-GNN | 6,579 | 17,406 | 31,756 | 65,409 | 25,066 |
| M3_Features · EXP5_G5_RollingStats · TFT | 6,139 | 16,633 | 31,601 | 64,438 | 24,481 |
| M3_Features · EXP5_G5_RollingStats · XGBoost | 6,784 | 16,960 | 29,335 | 65,115 | 24,666 |
| M3_Features · EXP6_ALL_Combined · Bi-LSTM | 5,991 | 16,422 | 28,493 | 61,707 | 23,335 |
| M3_Features · EXP6_ALL_Combined · CatBoost | 7,182 | 16,347 | 28,871 | 60,573 | 23,652 |
| M3_Features · EXP6_ALL_Combined · LightGBM | 6,280 | 16,457 | 28,258 | 61,702 | 23,446 |
| M3_Features · EXP6_ALL_Combined · PatchTST | 5,905 | 16,420 | 29,710 | 64,382 | 24,039 |
| M3_Features · EXP6_ALL_Combined · ST-GNN | 6,219 | 17,574 | 30,050 | 62,879 | 24,140 |
| M3_Features · EXP6_ALL_Combined · TFT | 5,559 | 17,046 | 30,204 | 63,272 | 23,882 |
| M3_Features · EXP6_ALL_Combined · XGBoost | 6,181 | 16,257 | 28,432 | 61,675 | 23,386 |
| M4_RTMA · RTMA_32 · Bi-LSTM | 5,615 | 15,351 | 29,143 | 64,885 | 23,734 |
| M4_RTMA · RTMA_32 · CatBoost | 6,720 | 16,393 | 28,585 | 62,310 | 23,805 |
| M4_RTMA · RTMA_32 · LightGBM | 6,656 | 16,280 | 28,453 | 62,485 | 23,778 |
| M4_RTMA · RTMA_32 · PatchTST | 5,185 | 15,374 | 29,012 | 63,075 | 23,119 |
| M4_RTMA · RTMA_32 · ST-GNN | 7,117 | 16,432 | 28,849 | 62,413 | 24,030 |
| M4_RTMA · RTMA_32 · TFT | 7,549 | 15,406 | 28,845 | 61,457 | 23,794 |
| M4_RTMA · RTMA_32 · XGBoost | 6,469 | 16,279 | 28,427 | 63,188 | 23,845 |
| M5_Selection · S1_mi16_raw · Bi-LSTM | 6,389 | 16,258 | 28,623 | 63,335 | 23,848 |
| M5_Selection · S1_mi16_raw · CatBoost | 7,159 | 17,113 | 29,828 | 64,218 | 24,726 |
| M5_Selection · S1_mi16_raw · LightGBM | 6,822 | 16,963 | 29,764 | 64,613 | 24,624 |
| M5_Selection · S1_mi16_raw · PatchTST | 5,675 | 17,004 | 30,864 | 66,125 | 24,610 |
| M5_Selection · S1_mi16_raw · ST-GNN | 6,006 | 17,854 | 32,416 | 65,091 | 24,955 |
| M5_Selection · S1_mi16_raw · TFT | 6,125 | 17,169 | 29,966 | 63,828 | 24,258 |
| M5_Selection · S1_mi16_raw · XGBoost | 6,701 | 16,800 | 29,479 | 65,184 | 24,630 |
| M5_Selection · S2_mi12_raw · Bi-LSTM | 6,340 | 16,837 | 28,900 | 60,628 | 23,420 |
| M5_Selection · S2_mi12_raw · CatBoost | 7,168 | 17,268 | 30,319 | 64,378 | 24,877 |
| M5_Selection · S2_mi12_raw · LightGBM | 6,866 | 16,950 | 29,650 | 64,506 | 24,600 |
| M5_Selection · S2_mi12_raw · PatchTST | 5,891 | 16,209 | 29,049 | 63,894 | 23,798 |
| M5_Selection · S2_mi12_raw · ST-GNN | 5,632 | 17,528 | 31,980 | 64,535 | 24,532 |
| M5_Selection · S2_mi12_raw · TFT | 6,568 | 15,887 | 29,382 | 62,844 | 23,868 |
| M5_Selection · S2_mi12_raw · XGBoost | 6,849 | 17,050 | 29,175 | 64,721 | 24,613 |
| M5_Selection · ST1_mi16_log1p · Bi-LSTM | 4,492 | 14,954 | 27,548 | 60,820 | 22,079 |
| M5_Selection · ST1_mi16_log1p · CatBoost | 4,518 | 14,303 | 26,127 | 59,974 | 21,564 |
| M5_Selection · ST1_mi16_log1p · LightGBM | 4,518 | 14,418 | 26,649 | 60,603 | 21,791 |
| M5_Selection · ST1_mi16_log1p · PatchTST | 4,770 | 15,343 | 27,328 | 58,431 | 21,751 |
| M5_Selection · ST1_mi16_log1p · ST-GNN | 4,213 | 14,414 | 26,952 | 59,804 | 21,543 |
| M5_Selection · ST1_mi16_log1p · TFT | 4,561 | 14,392 | 26,893 | 61,159 | 21,960 |
| M5_Selection · ST1_mi16_log1p · XGBoost | 4,512 | 14,345 | 26,157 | 60,266 | 21,633 |
| M5_Selection · ST2_mi12_log1p · Bi-LSTM | 4,154 | 14,401 | 27,599 | 60,034 | 21,656 |
| M5_Selection · ST2_mi12_log1p · CatBoost | 4,547 | 14,388 | 26,149 | 59,978 | 21,597 |
| M5_Selection · ST2_mi12_log1p · LightGBM | 4,501 | 14,450 | 26,491 | 60,499 | 21,748 |
| M5_Selection · ST2_mi12_log1p · PatchTST | 4,636 | 15,678 | 28,204 | 61,683 | 22,581 |
| M5_Selection · ST2_mi12_log1p · ST-GNN | 4,587 | 14,996 | 28,098 | 60,371 | 22,106 |
| M5_Selection · ST2_mi12_log1p · TFT | 4,459 | 14,183 | 27,392 | 61,368 | 21,967 |
| M5_Selection · ST2_mi12_log1p · XGBoost | 4,533 | 14,494 | 26,345 | 60,368 | 21,721 |
| M5_Selection · T1_all20_log1p · Bi-LSTM | 4,377 | 14,907 | 27,380 | 60,948 | 22,018 |
| M5_Selection · T1_all20_log1p · CatBoost | 4,514 | 14,249 | 26,099 | 60,033 | 21,559 |
| M5_Selection · T1_all20_log1p · LightGBM | 4,493 | 14,373 | 26,556 | 60,303 | 21,697 |
| M5_Selection · T1_all20_log1p · PatchTST | 4,755 | 15,543 | 28,678 | 62,207 | 22,783 |
| M5_Selection · T1_all20_log1p · ST-GNN | 4,511 | 14,917 | 27,525 | 61,680 | 22,245 |
| M5_Selection · T1_all20_log1p · TFT | 4,272 | 14,390 | 27,234 | 62,576 | 22,208 |
| M5_Selection · T1_all20_log1p · XGBoost | 4,546 | 14,453 | 26,359 | 60,419 | 21,737 |
| M5_Selection · T1_all20_log1p_smear · Bi-LSTM | 15,414 | 41,269 | 61,718 | 102,594 | 46,220 |
| M5_Selection · T1_all20_log1p_smear · CatBoost | 16,559 | 42,695 | 62,820 | 105,300 | 47,767 |
| M5_Selection · T1_all20_log1p_smear · LightGBM | 16,482 | 42,884 | 63,783 | 105,885 | 48,030 |
| M5_Selection · T1_all20_log1p_smear · PatchTST | 16,494 | 44,245 | 66,579 | 110,581 | 49,805 |
| M5_Selection · T1_all20_log1p_smear · ST-GNN | 15,936 | 43,020 | 64,031 | 105,273 | 47,700 |
| M5_Selection · T1_all20_log1p_smear · TFT | 14,918 | 40,808 | 61,624 | 105,795 | 46,627 |
| M5_Selection · T1_all20_log1p_smear · XGBoost | 16,644 | 43,055 | 63,633 | 106,082 | 48,163 |
| M6_AsymLoss · A0.5_a0.5 · Bi-LSTM | 8,580 | 19,951 | 32,138 | 64,909 | 26,381 |
| M6_AsymLoss · A0.5_a0.5 · CatBoost | 8,465 | 19,663 | 33,301 | 66,790 | 26,887 |
| M6_AsymLoss · A0.5_a0.5 · LightGBM | 8,048 | 18,933 | 31,629 | 65,351 | 25,996 |
| M6_AsymLoss · A0.5_a0.5 · PatchTST | 6,481 | 18,833 | 34,265 | 69,651 | 26,613 |
| M6_AsymLoss · A0.5_a0.5 · ST-GNN | 8,277 | 20,533 | 34,752 | 68,237 | 27,486 |
| M6_AsymLoss · A0.5_a0.5 · TFT | 8,982 | 18,501 | 32,677 | 65,813 | 26,541 |
| M6_AsymLoss · A0.5_a0.5 · XGBoost | 8,391 | 19,130 | 31,223 | 65,688 | 26,207 |
| M6_AsymLoss · A2.0_a2.0 · Bi-LSTM | 11,274 | 25,136 | 38,460 | 69,971 | 30,670 |
| M6_AsymLoss · A2.0_a2.0 · CatBoost | 11,590 | 25,522 | 40,707 | 73,505 | 31,978 |
| M6_AsymLoss · A2.0_a2.0 · LightGBM | 11,544 | 24,279 | 36,375 | 68,695 | 30,042 |
| M6_AsymLoss · A2.0_a2.0 · PatchTST | 7,491 | 21,891 | 37,379 | 70,007 | 28,235 |
| M6_AsymLoss · A2.0_a2.0 · ST-GNN | 12,566 | 26,231 | 39,581 | 70,970 | 31,844 |
| M6_AsymLoss · A2.0_a2.0 · TFT | 10,200 | 23,867 | 39,470 | 72,852 | 30,711 |
| M6_AsymLoss · A2.0_a2.0 · XGBoost | 10,308 | 23,650 | 36,149 | 69,874 | 29,617 |
| M6_AsymLoss · V0c_a0.0 · Bi-LSTM | 7,466 | 17,196 | 29,879 | 65,771 | 25,213 |
| M6_AsymLoss · V0c_a0.0 · CatBoost | 7,467 | 17,327 | 30,286 | 64,852 | 25,110 |
| M6_AsymLoss · V0c_a0.0 · LightGBM | 6,856 | 17,009 | 30,076 | 64,585 | 24,685 |
| M6_AsymLoss · V0c_a0.0 · PatchTST | 6,898 | 17,884 | 32,161 | 68,203 | 25,954 |
| M6_AsymLoss · V0c_a0.0 · ST-GNN | 7,138 | 18,345 | 32,401 | 65,453 | 25,591 |
| M6_AsymLoss · V0c_a0.0 · TFT | 7,337 | 17,997 | 31,974 | 67,337 | 26,022 |
| M6_AsymLoss · V0c_a0.0 · XGBoost | 6,963 | 16,974 | 29,535 | 64,776 | 24,700 |
| M6_AsymLoss · V1_a1.0 · Bi-LSTM | 9,724 | 19,578 | 32,497 | 66,934 | 27,281 |
| M6_AsymLoss · V1_a1.0 · CatBoost | 9,714 | 21,866 | 35,507 | 68,941 | 28,680 |
| M6_AsymLoss · V1_a1.0 · LightGBM | 8,940 | 20,720 | 33,337 | 66,011 | 27,149 |
| M6_AsymLoss · V1_a1.0 · PatchTST | 7,125 | 20,055 | 34,071 | 68,337 | 26,831 |
| M6_AsymLoss · V1_a1.0 · ST-GNN | 10,700 | 23,340 | 35,812 | 67,472 | 29,150 |
| M6_AsymLoss · V1_a1.0 · TFT | 9,402 | 20,482 | 34,689 | 69,477 | 28,246 |
| M6_AsymLoss · V1_a1.0 · XGBoost | 9,463 | 20,952 | 33,119 | 67,144 | 27,647 |
| M6_AsymLoss · V2_a1.5 · Bi-LSTM | 10,352 | 22,274 | 35,503 | 67,433 | 28,655 |
| M6_AsymLoss · V2_a1.5 · CatBoost | 10,428 | 23,749 | 38,337 | 71,263 | 30,280 |
| M6_AsymLoss · V2_a1.5 · LightGBM | 10,912 | 23,033 | 35,568 | 67,844 | 29,199 |
| M6_AsymLoss · V2_a1.5 · PatchTST | 8,313 | 20,904 | 36,585 | 71,899 | 28,642 |
| M6_AsymLoss · V2_a1.5 · ST-GNN | 11,706 | 25,478 | 38,258 | 68,846 | 30,663 |
| M6_AsymLoss · V2_a1.5 · TFT | 9,028 | 22,137 | 37,404 | 69,479 | 28,846 |
| M6_AsymLoss · V2_a1.5 · XGBoost | 9,842 | 22,604 | 35,404 | 68,765 | 28,838 |
| M6_AsymLoss · V3_a2.5 · Bi-LSTM | 12,608 | 26,303 | 38,032 | 70,588 | 31,570 |
| M6_AsymLoss · V3_a2.5 · CatBoost | 12,348 | 27,064 | 42,664 | 75,903 | 33,424 |
| M6_AsymLoss · V3_a2.5 · LightGBM | 12,051 | 25,566 | 37,618 | 69,559 | 30,906 |
| M6_AsymLoss · V3_a2.5 · PatchTST | 7,789 | 21,397 | 36,459 | 71,125 | 28,323 |
| M6_AsymLoss · V3_a2.5 · ST-GNN | 12,981 | 26,407 | 39,818 | 71,286 | 32,142 |
| M6_AsymLoss · V3_a2.5 · TFT | 14,449 | 27,759 | 40,905 | 68,392 | 32,677 |
| M6_AsymLoss · V3_a2.5 · XGBoost | 11,195 | 25,111 | 37,951 | 70,751 | 30,751 |
| M7_Intervals · M7_Adaptive · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Intervals · M7_Adaptive · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| M7_Intervals · M7_Adaptive · LightGBM | 6,905 | 16,903 | 29,729 | 64,400 | 24,594 |
| M7_Intervals · M7_Adaptive · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Intervals · M7_Adaptive · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Intervals · M7_Adaptive · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Intervals · M7_Adaptive · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| M7_Intervals · M7_Global · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Intervals · M7_Global · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| M7_Intervals · M7_Global · LightGBM | 6,905 | 16,903 | 29,729 | 64,400 | 24,594 |
| M7_Intervals · M7_Global · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Intervals · M7_Global · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Intervals · M7_Global · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Intervals · M7_Global · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| M7_Plus_Conformal · E0_M7_Adaptive · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Plus_Conformal · E0_M7_Adaptive · CatBoost | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| M7_Plus_Conformal · E0_M7_Adaptive · LightGBM | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| M7_Plus_Conformal · E0_M7_Adaptive · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Plus_Conformal · E0_M7_Adaptive · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Plus_Conformal · E0_M7_Adaptive · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Plus_Conformal · E0_M7_Adaptive · XGBoost | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| M7_Plus_Conformal · E0_M7_Global · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Plus_Conformal · E0_M7_Global · CatBoost | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| M7_Plus_Conformal · E0_M7_Global · LightGBM | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| M7_Plus_Conformal · E0_M7_Global · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Plus_Conformal · E0_M7_Global · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Plus_Conformal · E0_M7_Global · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Plus_Conformal · E0_M7_Global · XGBoost | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| M7_Plus_Conformal · E1_Norm_Mondrian · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Plus_Conformal · E1_Norm_Mondrian · CatBoost | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| M7_Plus_Conformal · E1_Norm_Mondrian · LightGBM | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| M7_Plus_Conformal · E1_Norm_Mondrian · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Plus_Conformal · E1_Norm_Mondrian · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Plus_Conformal · E1_Norm_Mondrian · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Plus_Conformal · E1_Norm_Mondrian · XGBoost | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · Bi-LSTM | 3,884 | 14,120 | 27,605 | 63,489 | 22,242 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · CatBoost | 3,722 | 12,940 | 25,193 | 60,119 | 20,824 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · LightGBM | 3,793 | 13,347 | 24,829 | 59,297 | 20,715 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · PatchTST | 4,263 | 15,340 | 28,195 | 62,955 | 22,594 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · ST-GNN | 3,972 | 14,516 | 27,134 | 61,202 | 21,789 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · TFT | 3,831 | 13,633 | 27,083 | 63,928 | 22,110 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · XGBoost | 3,899 | 13,481 | 25,893 | 62,016 | 21,513 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · Bi-LSTM | 3,884 | 14,120 | 27,605 | 63,489 | 22,242 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · CatBoost | 3,722 | 12,940 | 25,193 | 60,119 | 20,824 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · LightGBM | 3,793 | 13,347 | 24,829 | 59,297 | 20,715 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · PatchTST | 4,263 | 15,340 | 28,195 | 62,955 | 22,594 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · ST-GNN | 3,972 | 14,516 | 27,134 | 61,202 | 21,789 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · TFT | 3,831 | 13,633 | 27,083 | 63,928 | 22,110 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · XGBoost | 3,899 | 13,481 | 25,893 | 62,016 | 21,513 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · CatBoost | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · LightGBM | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · XGBoost | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · CatBoost | 7,029 | 17,049 | 30,130 | 64,204 | 24,698 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · LightGBM | 6,860 | 17,017 | 30,064 | 64,575 | 24,684 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · XGBoost | 6,713 | 16,887 | 29,320 | 64,743 | 24,538 |
| M8_Enrichment · EXP1_TH2a_C8 · Bi-LSTM | 6,081 | 16,713 | 28,838 | 63,359 | 23,849 |
| M8_Enrichment · EXP1_TH2a_C8 · CatBoost | 7,098 | 16,956 | 29,350 | 63,998 | 24,552 |
| M8_Enrichment · EXP1_TH2a_C8 · LightGBM | 6,711 | 16,784 | 29,785 | 64,399 | 24,489 |
| M8_Enrichment · EXP1_TH2a_C8 · PatchTST | 5,638 | 17,205 | 30,287 | 64,472 | 24,214 |
| M8_Enrichment · EXP1_TH2a_C8 · ST-GNN | 7,046 | 17,280 | 30,342 | 65,806 | 25,098 |
| M8_Enrichment · EXP1_TH2a_C8 · TFT | 6,088 | 16,568 | 28,572 | 63,773 | 23,889 |
| M8_Enrichment · EXP1_TH2a_C8 · XGBoost | 6,744 | 16,870 | 29,252 | 64,701 | 24,522 |
| M8_Enrichment · EXP2_TH2b_C10 · Bi-LSTM | 5,920 | 16,608 | 28,735 | 63,701 | 23,829 |
| M8_Enrichment · EXP2_TH2b_C10 · CatBoost | 6,750 | 16,508 | 28,547 | 61,424 | 23,642 |
| M8_Enrichment · EXP2_TH2b_C10 · LightGBM | 6,406 | 16,238 | 28,305 | 62,321 | 23,596 |
| M8_Enrichment · EXP2_TH2b_C10 · PatchTST | 5,024 | 16,381 | 31,105 | 63,240 | 23,614 |
| M8_Enrichment · EXP2_TH2b_C10 · ST-GNN | 7,066 | 17,506 | 30,292 | 61,975 | 24,332 |
| M8_Enrichment · EXP2_TH2b_C10 · TFT | 6,884 | 15,577 | 27,439 | 60,386 | 23,158 |
| M8_Enrichment · EXP2_TH2b_C10 · XGBoost | 6,516 | 16,283 | 28,112 | 62,767 | 23,723 |
| M8_Enrichment · EXP3_TH2_Full · Bi-LSTM | 6,281 | 16,916 | 29,008 | 61,649 | 23,643 |
| M8_Enrichment · EXP3_TH2_Full · CatBoost | 6,618 | 16,397 | 29,522 | 62,374 | 23,906 |
| M8_Enrichment · EXP3_TH2_Full · LightGBM | 6,320 | 16,547 | 28,807 | 61,773 | 23,581 |
| M8_Enrichment · EXP3_TH2_Full · PatchTST | 5,013 | 15,033 | 28,217 | 62,632 | 22,786 |
| M8_Enrichment · EXP3_TH2_Full · ST-GNN | 6,248 | 17,323 | 29,497 | 62,310 | 23,932 |
| M8_Enrichment · EXP3_TH2_Full · TFT | 5,790 | 16,479 | 28,417 | 60,875 | 23,104 |
| M8_Enrichment · EXP3_TH2_Full · XGBoost | 6,263 | 16,380 | 28,398 | 62,305 | 23,588 |
| M8_Enrichment · EXP4_CleanTrain · Bi-LSTM | 5,735 | 15,938 | 29,607 | 63,261 | 23,617 |
| M8_Enrichment · EXP4_CleanTrain · CatBoost | 6,726 | 16,166 | 28,838 | 62,234 | 23,766 |
| M8_Enrichment · EXP4_CleanTrain · LightGBM | 6,471 | 16,231 | 28,216 | 62,335 | 23,606 |
| M8_Enrichment · EXP4_CleanTrain · PatchTST | 5,771 | 16,613 | 30,460 | 63,512 | 23,948 |
| M8_Enrichment · EXP4_CleanTrain · ST-GNN | 6,766 | 19,397 | 32,569 | 64,345 | 25,496 |
| M8_Enrichment · EXP4_CleanTrain · TFT | 6,336 | 16,265 | 28,385 | 62,326 | 23,566 |
| M8_Enrichment · EXP4_CleanTrain · XGBoost | 6,412 | 16,218 | 27,809 | 62,332 | 23,531 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| 00_Baseline · B0 · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| 00_Baseline · B0 · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| 00_Baseline · B0 · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| 00_Baseline · B0 · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| 00_Baseline · B0 · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| 00_Baseline · B0 · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| 00_Baseline · B0 · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| Combined_Modules · C1_M1_M2_M3_M7 · Bi-LSTM | 5,212 | 15,867 | 27,728 | 58,548 | 22,544 |
| Combined_Modules · C1_M1_M2_M3_M7 · CatBoost | 5,956 | 16,338 | 28,146 | 56,585 | 22,590 |
| Combined_Modules · C1_M1_M2_M3_M7 · LightGBM | 5,703 | 16,064 | 28,014 | 57,552 | 22,625 |
| Combined_Modules · C1_M1_M2_M3_M7 · PatchTST | 5,878 | 17,271 | 28,948 | 59,322 | 23,475 |
| Combined_Modules · C1_M1_M2_M3_M7 · ST-GNN | 6,190 | 17,198 | 28,594 | 58,119 | 23,275 |
| Combined_Modules · C1_M1_M2_M3_M7 · TFT | 5,226 | 16,031 | 27,834 | 58,744 | 22,650 |
| Combined_Modules · C1_M1_M2_M3_M7 · XGBoost | 5,695 | 15,866 | 27,512 | 56,881 | 22,362 |
| Combined_Modules · C2_Plus_M4_M8 · Bi-LSTM | 5,366 | 17,344 | 29,881 | 58,538 | 23,202 |
| Combined_Modules · C2_Plus_M4_M8 · CatBoost | 6,092 | 16,381 | 28,407 | 56,732 | 22,727 |
| Combined_Modules · C2_Plus_M4_M8 · LightGBM | 5,731 | 16,351 | 28,290 | 57,533 | 22,726 |
| Combined_Modules · C2_Plus_M4_M8 · PatchTST | 5,258 | 17,261 | 30,696 | 61,952 | 24,033 |
| Combined_Modules · C2_Plus_M4_M8 · ST-GNN | 6,518 | 18,064 | 30,089 | 60,318 | 24,300 |
| Combined_Modules · C2_Plus_M4_M8 · TFT | 5,625 | 17,070 | 29,110 | 60,075 | 23,502 |
| Combined_Modules · C2_Plus_M4_M8 · XGBoost | 5,805 | 16,036 | 27,716 | 56,992 | 22,494 |
| Combined_Modules · C3_Full_Log1p · Bi-LSTM | 3,920 | 15,241 | 27,615 | 58,537 | 21,858 |
| Combined_Modules · C3_Full_Log1p · CatBoost | 4,023 | 14,396 | 26,411 | 56,064 | 20,998 |
| Combined_Modules · C3_Full_Log1p · LightGBM | 3,989 | 14,298 | 26,009 | 56,110 | 20,921 |
| Combined_Modules · C3_Full_Log1p · PatchTST | 4,325 | 16,388 | 28,459 | 59,242 | 22,534 |
| Combined_Modules · C3_Full_Log1p · ST-GNN | 4,233 | 15,204 | 27,433 | 58,177 | 21,885 |
| Combined_Modules · C3_Full_Log1p · TFT | 3,748 | 14,335 | 26,215 | 58,178 | 21,321 |
| Combined_Modules · C3_Full_Log1p · XGBoost | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| M1_Outlier · m1_a · Bi-LSTM | 5,493 | 16,687 | 28,531 | 59,739 | 23,237 |
| M1_Outlier · m1_a · CatBoost | 6,305 | 16,556 | 28,857 | 58,509 | 23,311 |
| M1_Outlier · m1_a · LightGBM | 6,086 | 16,362 | 28,631 | 59,060 | 23,274 |
| M1_Outlier · m1_a · PatchTST | 5,451 | 17,442 | 29,539 | 60,902 | 23,763 |
| M1_Outlier · m1_a · ST-GNN | 5,928 | 17,020 | 30,458 | 61,146 | 24,068 |
| M1_Outlier · m1_a · TFT | 6,129 | 16,836 | 31,476 | 62,403 | 24,530 |
| M1_Outlier · m1_a · XGBoost | 6,046 | 16,369 | 28,290 | 58,685 | 23,127 |
| M1_Outlier · m1_b · Bi-LSTM | 5,015 | 16,409 | 28,894 | 60,409 | 23,163 |
| M1_Outlier · m1_b · CatBoost | 6,319 | 16,548 | 29,572 | 59,340 | 23,593 |
| M1_Outlier · m1_b · LightGBM | 6,106 | 16,403 | 28,418 | 58,923 | 23,232 |
| M1_Outlier · m1_b · PatchTST | 4,894 | 17,308 | 30,068 | 61,725 | 23,755 |
| M1_Outlier · m1_b · ST-GNN | 6,507 | 16,874 | 29,879 | 60,218 | 23,984 |
| M1_Outlier · m1_b · TFT | 5,694 | 16,680 | 31,115 | 61,538 | 24,065 |
| M1_Outlier · m1_b · XGBoost | 5,862 | 16,385 | 28,523 | 59,072 | 23,168 |
| M2_Impute · V0_Baseline · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M2_Impute · V0_Baseline · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| M2_Impute · V0_Baseline · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| M2_Impute · V0_Baseline · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M2_Impute · V0_Baseline · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M2_Impute · V0_Baseline · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M2_Impute · V0_Baseline · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| M2_Impute · V1_Solo_Goc · Bi-LSTM | 5,946 | 17,039 | 28,049 | 59,056 | 23,303 |
| M2_Impute · V1_Solo_Goc · CatBoost | 6,272 | 16,402 | 29,001 | 58,835 | 23,360 |
| M2_Impute · V1_Solo_Goc · LightGBM | 6,105 | 16,329 | 28,267 | 58,550 | 23,118 |
| M2_Impute · V1_Solo_Goc · PatchTST | 5,732 | 16,676 | 28,573 | 61,401 | 23,704 |
| M2_Impute · V1_Solo_Goc · ST-GNN | 6,083 | 17,216 | 31,414 | 62,465 | 24,607 |
| M2_Impute · V1_Solo_Goc · TFT | 5,842 | 16,299 | 30,576 | 60,586 | 23,752 |
| M2_Impute · V1_Solo_Goc · XGBoost | 5,883 | 16,389 | 28,911 | 59,106 | 23,243 |
| M2_Impute · V2_Solo_NoiSuy · Bi-LSTM | 5,805 | 16,727 | 28,573 | 59,392 | 23,309 |
| M2_Impute · V2_Solo_NoiSuy · CatBoost | 6,267 | 16,605 | 29,676 | 59,442 | 23,635 |
| M2_Impute · V2_Solo_NoiSuy · LightGBM | 6,130 | 16,489 | 28,453 | 58,598 | 23,198 |
| M2_Impute · V2_Solo_NoiSuy · PatchTST | 5,561 | 16,770 | 29,023 | 62,136 | 23,881 |
| M2_Impute · V2_Solo_NoiSuy · ST-GNN | 6,114 | 17,119 | 31,085 | 62,278 | 24,515 |
| M2_Impute · V2_Solo_NoiSuy · TFT | 5,792 | 15,695 | 29,914 | 61,205 | 23,686 |
| M2_Impute · V2_Solo_NoiSuy · XGBoost | 5,839 | 16,490 | 28,940 | 59,122 | 23,251 |
| M2_Impute · V3_Solo_HinhHoc · Bi-LSTM | 5,349 | 16,712 | 29,510 | 61,155 | 23,632 |
| M2_Impute · V3_Solo_HinhHoc · CatBoost | 6,255 | 16,568 | 29,739 | 59,554 | 23,651 |
| M2_Impute · V3_Solo_HinhHoc · LightGBM | 6,076 | 16,469 | 29,043 | 59,163 | 23,373 |
| M2_Impute · V3_Solo_HinhHoc · PatchTST | 5,703 | 16,761 | 29,220 | 61,474 | 23,852 |
| M2_Impute · V3_Solo_HinhHoc · ST-GNN | 6,167 | 17,070 | 31,233 | 62,278 | 24,544 |
| M2_Impute · V3_Solo_HinhHoc · TFT | 6,152 | 17,141 | 31,018 | 60,915 | 24,214 |
| M2_Impute · V3_Solo_HinhHoc · XGBoost | 5,974 | 16,419 | 28,755 | 59,210 | 23,288 |
| M2_Impute · V4_Full_Combined · Bi-LSTM | 6,018 | 16,353 | 27,177 | 58,453 | 22,916 |
| M2_Impute · V4_Full_Combined · CatBoost | 6,380 | 16,545 | 29,069 | 58,554 | 23,394 |
| M2_Impute · V4_Full_Combined · LightGBM | 6,006 | 16,335 | 28,949 | 59,127 | 23,298 |
| M2_Impute · V4_Full_Combined · PatchTST | 5,291 | 16,791 | 29,704 | 62,182 | 23,874 |
| M2_Impute · V4_Full_Combined · ST-GNN | 6,099 | 17,152 | 31,779 | 62,828 | 24,716 |
| M2_Impute · V4_Full_Combined · TFT | 6,467 | 16,891 | 31,053 | 60,973 | 24,315 |
| M2_Impute · V4_Full_Combined · XGBoost | 5,969 | 16,458 | 28,766 | 59,158 | 23,288 |
| M3_Features · EXP1_G1_Berth · Bi-LSTM | 5,943 | 16,154 | 27,434 | 56,552 | 22,461 |
| M3_Features · EXP1_G1_Berth · CatBoost | 6,340 | 16,162 | 28,527 | 56,732 | 22,809 |
| M3_Features · EXP1_G1_Berth · LightGBM | 5,780 | 15,945 | 28,222 | 57,469 | 22,643 |
| M3_Features · EXP1_G1_Berth · PatchTST | 5,235 | 15,999 | 27,870 | 59,191 | 22,763 |
| M3_Features · EXP1_G1_Berth · ST-GNN | 5,264 | 16,513 | 29,821 | 59,542 | 23,236 |
| M3_Features · EXP1_G1_Berth · TFT | 6,096 | 16,110 | 28,965 | 59,493 | 23,368 |
| M3_Features · EXP1_G1_Berth · XGBoost | 5,658 | 15,938 | 27,681 | 57,112 | 22,443 |
| M3_Features · EXP2_G2_Hydrodynamics · Bi-LSTM | 5,221 | 16,583 | 29,316 | 60,284 | 23,321 |
| M3_Features · EXP2_G2_Hydrodynamics · CatBoost | 6,316 | 16,444 | 28,790 | 58,911 | 23,394 |
| M3_Features · EXP2_G2_Hydrodynamics · LightGBM | 6,105 | 16,375 | 28,530 | 59,080 | 23,285 |
| M3_Features · EXP2_G2_Hydrodynamics · PatchTST | 5,742 | 17,155 | 29,110 | 61,677 | 23,964 |
| M3_Features · EXP2_G2_Hydrodynamics · ST-GNN | 6,325 | 17,532 | 30,855 | 61,991 | 24,607 |
| M3_Features · EXP2_G2_Hydrodynamics · TFT | 5,664 | 16,424 | 30,762 | 61,804 | 24,037 |
| M3_Features · EXP2_G2_Hydrodynamics · XGBoost | 5,845 | 16,224 | 28,661 | 59,611 | 23,282 |
| M3_Features · EXP3_G3_NonlinearETA · Bi-LSTM | 4,531 | 16,299 | 29,148 | 60,096 | 22,906 |
| M3_Features · EXP3_G3_NonlinearETA · CatBoost | 6,179 | 16,659 | 28,951 | 57,940 | 23,175 |
| M3_Features · EXP3_G3_NonlinearETA · LightGBM | 5,773 | 16,607 | 28,115 | 57,950 | 22,878 |
| M3_Features · EXP3_G3_NonlinearETA · PatchTST | 6,529 | 17,321 | 30,202 | 62,358 | 24,635 |
| M3_Features · EXP3_G3_NonlinearETA · ST-GNN | 5,588 | 17,129 | 28,773 | 59,021 | 23,239 |
| M3_Features · EXP3_G3_NonlinearETA · TFT | 5,507 | 16,045 | 28,711 | 60,579 | 23,314 |
| M3_Features · EXP3_G3_NonlinearETA · XGBoost | 5,656 | 16,234 | 27,908 | 58,118 | 22,765 |
| M3_Features · EXP4_G4_Differentials · Bi-LSTM | 5,349 | 15,909 | 27,981 | 58,662 | 22,674 |
| M3_Features · EXP4_G4_Differentials · CatBoost | 6,011 | 16,064 | 28,801 | 57,567 | 22,869 |
| M3_Features · EXP4_G4_Differentials · LightGBM | 5,870 | 16,104 | 28,475 | 58,026 | 22,874 |
| M3_Features · EXP4_G4_Differentials · PatchTST | 5,889 | 17,214 | 28,780 | 59,952 | 23,595 |
| M3_Features · EXP4_G4_Differentials · ST-GNN | 5,729 | 16,117 | 29,559 | 60,720 | 23,604 |
| M3_Features · EXP4_G4_Differentials · TFT | 5,766 | 16,619 | 30,596 | 60,608 | 23,801 |
| M3_Features · EXP4_G4_Differentials · XGBoost | 5,724 | 16,173 | 28,137 | 57,735 | 22,714 |
| M3_Features · EXP5_G5_RollingStats · Bi-LSTM | 5,872 | 16,559 | 28,008 | 59,607 | 23,288 |
| M3_Features · EXP5_G5_RollingStats · CatBoost | 6,296 | 16,415 | 28,753 | 58,283 | 23,220 |
| M3_Features · EXP5_G5_RollingStats · LightGBM | 6,058 | 16,422 | 28,519 | 58,693 | 23,177 |
| M3_Features · EXP5_G5_RollingStats · PatchTST | 5,452 | 17,676 | 29,707 | 62,057 | 24,107 |
| M3_Features · EXP5_G5_RollingStats · ST-GNN | 6,083 | 16,985 | 30,523 | 62,309 | 24,407 |
| M3_Features · EXP5_G5_RollingStats · TFT | 5,953 | 17,216 | 30,853 | 61,711 | 24,300 |
| M3_Features · EXP5_G5_RollingStats · XGBoost | 5,957 | 16,428 | 28,734 | 58,830 | 23,203 |
| M3_Features · EXP6_ALL_Combined · Bi-LSTM | 4,978 | 15,718 | 27,487 | 59,211 | 22,548 |
| M3_Features · EXP6_ALL_Combined · CatBoost | 5,967 | 16,256 | 28,254 | 56,481 | 22,577 |
| M3_Features · EXP6_ALL_Combined · LightGBM | 5,787 | 16,178 | 27,467 | 57,657 | 22,649 |
| M3_Features · EXP6_ALL_Combined · PatchTST | 5,550 | 16,388 | 29,005 | 61,034 | 23,547 |
| M3_Features · EXP6_ALL_Combined · ST-GNN | 5,956 | 17,352 | 28,860 | 57,683 | 23,152 |
| M3_Features · EXP6_ALL_Combined · TFT | 4,933 | 16,105 | 28,463 | 59,426 | 22,799 |
| M3_Features · EXP6_ALL_Combined · XGBoost | 5,728 | 15,912 | 27,689 | 56,980 | 22,440 |
| M4_RTMA · RTMA_32 · Bi-LSTM | 5,961 | 15,870 | 28,651 | 60,866 | 23,530 |
| M4_RTMA · RTMA_32 · CatBoost | 6,477 | 16,633 | 29,836 | 59,204 | 23,700 |
| M4_RTMA · RTMA_32 · LightGBM | 6,180 | 16,438 | 28,935 | 58,950 | 23,354 |
| M4_RTMA · RTMA_32 · PatchTST | 5,581 | 17,551 | 30,558 | 61,827 | 24,201 |
| M4_RTMA · RTMA_32 · ST-GNN | 6,714 | 17,843 | 31,046 | 61,137 | 24,666 |
| M4_RTMA · RTMA_32 · TFT | 6,416 | 16,649 | 30,533 | 61,811 | 24,367 |
| M4_RTMA · RTMA_32 · XGBoost | 5,976 | 16,654 | 29,434 | 59,616 | 23,529 |
| M5_Selection · S1_mi16_raw · Bi-LSTM | 5,304 | 16,317 | 28,963 | 59,911 | 23,174 |
| M5_Selection · S1_mi16_raw · CatBoost | 6,335 | 16,571 | 29,257 | 58,801 | 23,457 |
| M5_Selection · S1_mi16_raw · LightGBM | 5,977 | 16,433 | 28,742 | 58,805 | 23,204 |
| M5_Selection · S1_mi16_raw · PatchTST | 4,930 | 16,642 | 29,453 | 60,885 | 23,358 |
| M5_Selection · S1_mi16_raw · ST-GNN | 6,327 | 16,611 | 30,068 | 60,496 | 23,978 |
| M5_Selection · S1_mi16_raw · TFT | 6,094 | 16,315 | 29,904 | 60,036 | 23,656 |
| M5_Selection · S1_mi16_raw · XGBoost | 5,953 | 16,429 | 28,842 | 59,211 | 23,293 |
| M5_Selection · S2_mi12_raw · Bi-LSTM | 5,147 | 16,685 | 29,558 | 60,664 | 23,426 |
| M5_Selection · S2_mi12_raw · CatBoost | 6,659 | 17,034 | 30,413 | 60,015 | 24,127 |
| M5_Selection · S2_mi12_raw · LightGBM | 6,216 | 16,482 | 28,458 | 58,874 | 23,295 |
| M5_Selection · S2_mi12_raw · PatchTST | 5,736 | 17,277 | 30,410 | 61,085 | 24,025 |
| M5_Selection · S2_mi12_raw · ST-GNN | 5,647 | 17,271 | 31,480 | 61,430 | 24,181 |
| M5_Selection · S2_mi12_raw · TFT | 5,880 | 17,344 | 31,695 | 61,366 | 24,344 |
| M5_Selection · S2_mi12_raw · XGBoost | 6,004 | 16,610 | 29,024 | 59,648 | 23,483 |
| M5_Selection · ST1_mi16_log1p · Bi-LSTM | 3,922 | 14,078 | 26,391 | 58,276 | 21,404 |
| M5_Selection · ST1_mi16_log1p · CatBoost | 3,968 | 14,421 | 26,405 | 57,167 | 21,236 |
| M5_Selection · ST1_mi16_log1p · LightGBM | 3,949 | 14,504 | 26,299 | 57,119 | 21,220 |
| M5_Selection · ST1_mi16_log1p · PatchTST | 4,102 | 14,296 | 26,389 | 58,726 | 21,617 |
| M5_Selection · ST1_mi16_log1p · ST-GNN | 4,028 | 14,743 | 27,216 | 59,197 | 21,910 |
| M5_Selection · ST1_mi16_log1p · TFT | 4,253 | 15,438 | 28,017 | 60,327 | 22,493 |
| M5_Selection · ST1_mi16_log1p · XGBoost | 3,936 | 14,456 | 26,278 | 57,166 | 21,211 |
| M5_Selection · ST2_mi12_log1p · Bi-LSTM | 4,126 | 14,448 | 26,766 | 58,438 | 21,653 |
| M5_Selection · ST2_mi12_log1p · CatBoost | 4,051 | 14,528 | 26,439 | 57,245 | 21,320 |
| M5_Selection · ST2_mi12_log1p · LightGBM | 4,069 | 14,691 | 26,468 | 57,175 | 21,347 |
| M5_Selection · ST2_mi12_log1p · PatchTST | 4,347 | 15,732 | 28,593 | 59,944 | 22,605 |
| M5_Selection · ST2_mi12_log1p · ST-GNN | 4,201 | 14,620 | 27,246 | 57,636 | 21,602 |
| M5_Selection · ST2_mi12_log1p · TFT | 4,169 | 14,484 | 27,737 | 59,306 | 21,998 |
| M5_Selection · ST2_mi12_log1p · XGBoost | 4,039 | 14,652 | 26,629 | 57,340 | 21,386 |
| M5_Selection · T1_all20_log1p · Bi-LSTM | 3,990 | 14,810 | 26,750 | 57,709 | 21,495 |
| M5_Selection · T1_all20_log1p · CatBoost | 3,968 | 14,411 | 26,300 | 57,303 | 21,250 |
| M5_Selection · T1_all20_log1p · LightGBM | 3,945 | 14,488 | 26,301 | 56,720 | 21,125 |
| M5_Selection · T1_all20_log1p · PatchTST | 4,343 | 15,343 | 28,023 | 60,000 | 22,440 |
| M5_Selection · T1_all20_log1p · ST-GNN | 4,028 | 14,673 | 27,688 | 59,854 | 22,080 |
| M5_Selection · T1_all20_log1p · TFT | 3,960 | 14,763 | 27,977 | 60,479 | 22,270 |
| M5_Selection · T1_all20_log1p · XGBoost | 3,922 | 14,448 | 26,519 | 57,357 | 21,280 |
| M5_Selection · T1_all20_log1p_smear · Bi-LSTM | 14,027 | 36,596 | 53,519 | 85,206 | 40,203 |
| M5_Selection · T1_all20_log1p_smear · CatBoost | 14,629 | 38,826 | 57,618 | 93,042 | 43,277 |
| M5_Selection · T1_all20_log1p_smear · LightGBM | 14,593 | 39,048 | 57,727 | 92,314 | 43,156 |
| M5_Selection · T1_all20_log1p_smear · PatchTST | 14,725 | 39,738 | 60,327 | 98,669 | 45,103 |
| M5_Selection · T1_all20_log1p_smear · ST-GNN | 14,298 | 37,636 | 56,922 | 92,167 | 42,534 |
| M5_Selection · T1_all20_log1p_smear · TFT | 13,470 | 37,306 | 57,474 | 92,729 | 42,370 |
| M5_Selection · T1_all20_log1p_smear · XGBoost | 14,537 | 38,653 | 57,688 | 93,305 | 43,265 |
| M6_AsymLoss · A0.5_a0.5 · Bi-LSTM | 7,723 | 17,674 | 29,901 | 59,475 | 24,522 |
| M6_AsymLoss · A0.5_a0.5 · CatBoost | 7,597 | 18,641 | 32,052 | 61,693 | 25,482 |
| M6_AsymLoss · A0.5_a0.5 · LightGBM | 7,135 | 18,162 | 30,425 | 59,521 | 24,453 |
| M6_AsymLoss · A0.5_a0.5 · PatchTST | 7,243 | 19,351 | 32,017 | 62,501 | 25,645 |
| M6_AsymLoss · A0.5_a0.5 · ST-GNN | 8,139 | 18,773 | 31,966 | 61,045 | 25,560 |
| M6_AsymLoss · A0.5_a0.5 · TFT | 6,977 | 17,710 | 32,244 | 63,366 | 25,430 |
| M6_AsymLoss · A0.5_a0.5 · XGBoost | 6,951 | 17,745 | 29,770 | 59,442 | 24,181 |
| M6_AsymLoss · A2.0_a2.0 · Bi-LSTM | 9,187 | 21,502 | 32,791 | 61,935 | 26,934 |
| M6_AsymLoss · A2.0_a2.0 · CatBoost | 9,687 | 22,392 | 35,108 | 63,515 | 27,993 |
| M6_AsymLoss · A2.0_a2.0 · LightGBM | 9,304 | 21,772 | 33,464 | 60,716 | 26,817 |
| M6_AsymLoss · A2.0_a2.0 · PatchTST | 6,936 | 20,938 | 33,397 | 65,192 | 26,656 |
| M6_AsymLoss · A2.0_a2.0 · ST-GNN | 8,901 | 20,678 | 36,321 | 66,204 | 28,061 |
| M6_AsymLoss · A2.0_a2.0 · TFT | 10,268 | 21,475 | 37,481 | 65,692 | 28,858 |
| M6_AsymLoss · A2.0_a2.0 · XGBoost | 8,869 | 21,640 | 33,553 | 61,895 | 26,884 |
| M6_AsymLoss · V0c_a0.0 · Bi-LSTM | 6,194 | 16,574 | 28,154 | 60,057 | 23,540 |
| M6_AsymLoss · V0c_a0.0 · CatBoost | 6,461 | 16,699 | 29,666 | 59,251 | 23,700 |
| M6_AsymLoss · V0c_a0.0 · LightGBM | 6,030 | 16,362 | 28,798 | 58,764 | 23,211 |
| M6_AsymLoss · V0c_a0.0 · PatchTST | 5,769 | 16,863 | 28,947 | 61,755 | 23,907 |
| M6_AsymLoss · V0c_a0.0 · ST-GNN | 7,083 | 17,858 | 30,421 | 59,151 | 24,295 |
| M6_AsymLoss · V0c_a0.0 · TFT | 7,761 | 17,688 | 31,411 | 61,324 | 25,124 |
| M6_AsymLoss · V0c_a0.0 · XGBoost | 5,837 | 16,480 | 28,997 | 59,393 | 23,320 |
| M6_AsymLoss · V1_a1.0 · Bi-LSTM | 7,590 | 19,558 | 31,946 | 59,996 | 25,260 |
| M6_AsymLoss · V1_a1.0 · CatBoost | 8,329 | 20,032 | 33,564 | 62,709 | 26,523 |
| M6_AsymLoss · V1_a1.0 · LightGBM | 8,022 | 19,484 | 31,401 | 59,951 | 25,341 |
| M6_AsymLoss · V1_a1.0 · PatchTST | 7,544 | 18,814 | 30,951 | 61,111 | 25,233 |
| M6_AsymLoss · V1_a1.0 · ST-GNN | 9,289 | 20,313 | 33,856 | 62,103 | 26,862 |
| M6_AsymLoss · V1_a1.0 · TFT | 10,233 | 20,296 | 33,814 | 62,943 | 27,421 |
| M6_AsymLoss · V1_a1.0 · XGBoost | 7,679 | 18,903 | 30,309 | 59,489 | 24,824 |
| M6_AsymLoss · V2_a1.5 · Bi-LSTM | 9,543 | 20,606 | 32,075 | 61,552 | 26,694 |
| M6_AsymLoss · V2_a1.5 · CatBoost | 9,177 | 21,144 | 33,813 | 63,227 | 27,276 |
| M6_AsymLoss · V2_a1.5 · LightGBM | 8,706 | 20,709 | 32,391 | 60,544 | 26,162 |
| M6_AsymLoss · V2_a1.5 · PatchTST | 8,438 | 21,006 | 32,657 | 63,333 | 26,751 |
| M6_AsymLoss · V2_a1.5 · ST-GNN | 9,147 | 20,338 | 34,102 | 64,003 | 27,272 |
| M6_AsymLoss · V2_a1.5 · TFT | 8,069 | 21,336 | 37,519 | 66,224 | 27,978 |
| M6_AsymLoss · V2_a1.5 · XGBoost | 8,333 | 20,353 | 31,668 | 60,316 | 25,771 |
| M6_AsymLoss · V3_a2.5 · Bi-LSTM | 9,053 | 21,806 | 34,163 | 64,626 | 27,729 |
| M6_AsymLoss · V3_a2.5 · CatBoost | 10,376 | 23,591 | 36,929 | 66,034 | 29,366 |
| M6_AsymLoss · V3_a2.5 · LightGBM | 9,917 | 22,684 | 34,029 | 61,356 | 27,505 |
| M6_AsymLoss · V3_a2.5 · PatchTST | 7,429 | 22,179 | 35,196 | 66,566 | 27,677 |
| M6_AsymLoss · V3_a2.5 · ST-GNN | 12,855 | 24,934 | 38,486 | 65,451 | 30,775 |
| M6_AsymLoss · V3_a2.5 · TFT | 11,043 | 23,033 | 40,036 | 69,141 | 30,567 |
| M6_AsymLoss · V3_a2.5 · XGBoost | 9,332 | 22,606 | 34,324 | 62,406 | 27,511 |
| M7_Intervals · M7_Adaptive · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Intervals · M7_Adaptive · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| M7_Intervals · M7_Adaptive · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| M7_Intervals · M7_Adaptive · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Intervals · M7_Adaptive · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Intervals · M7_Adaptive · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Intervals · M7_Adaptive · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| M7_Intervals · M7_Global · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Intervals · M7_Global · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| M7_Intervals · M7_Global · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| M7_Intervals · M7_Global · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Intervals · M7_Global · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Intervals · M7_Global · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Intervals · M7_Global · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| M7_Plus_Conformal · E0_M7_Adaptive · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Plus_Conformal · E0_M7_Adaptive · CatBoost | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| M7_Plus_Conformal · E0_M7_Adaptive · LightGBM | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| M7_Plus_Conformal · E0_M7_Adaptive · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Plus_Conformal · E0_M7_Adaptive · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Plus_Conformal · E0_M7_Adaptive · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Plus_Conformal · E0_M7_Adaptive · XGBoost | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| M7_Plus_Conformal · E0_M7_Global · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Plus_Conformal · E0_M7_Global · CatBoost | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| M7_Plus_Conformal · E0_M7_Global · LightGBM | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| M7_Plus_Conformal · E0_M7_Global · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Plus_Conformal · E0_M7_Global · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Plus_Conformal · E0_M7_Global · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Plus_Conformal · E0_M7_Global · XGBoost | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| M7_Plus_Conformal · E1_Norm_Mondrian · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Plus_Conformal · E1_Norm_Mondrian · CatBoost | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| M7_Plus_Conformal · E1_Norm_Mondrian · LightGBM | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| M7_Plus_Conformal · E1_Norm_Mondrian · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Plus_Conformal · E1_Norm_Mondrian · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Plus_Conformal · E1_Norm_Mondrian · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Plus_Conformal · E1_Norm_Mondrian · XGBoost | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · Bi-LSTM | 3,425 | 14,223 | 26,955 | 59,952 | 21,678 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · CatBoost | 3,349 | 13,508 | 26,203 | 58,539 | 21,067 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · LightGBM | 3,350 | 13,664 | 25,543 | 57,270 | 20,721 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · PatchTST | 3,619 | 14,396 | 26,518 | 58,751 | 21,465 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · ST-GNN | 3,433 | 13,991 | 26,706 | 59,113 | 21,393 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · TFT | 3,477 | 14,426 | 28,363 | 61,424 | 22,264 |
| M7_Plus_Conformal · E3_CQR_Mondrian_TripWt · XGBoost | 3,369 | 13,671 | 25,834 | 58,415 | 21,028 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · Bi-LSTM | 3,425 | 14,223 | 26,955 | 59,952 | 21,678 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · CatBoost | 3,349 | 13,508 | 26,203 | 58,539 | 21,067 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · LightGBM | 3,350 | 13,664 | 25,543 | 57,270 | 20,721 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · PatchTST | 3,619 | 14,396 | 26,518 | 58,751 | 21,465 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · ST-GNN | 3,433 | 13,991 | 26,706 | 59,113 | 21,393 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · TFT | 3,477 | 14,426 | 28,363 | 61,424 | 22,264 |
| M7_Plus_Conformal · E4_Asym_CQR_0.030_0.070 · XGBoost | 3,369 | 13,671 | 25,834 | 58,415 | 21,028 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · CatBoost | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · LightGBM | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Plus_Conformal · E4_Asym_Norm_0.030_0.070 · XGBoost | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · CatBoost | 6,269 | 16,436 | 28,749 | 58,475 | 23,259 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · LightGBM | 6,033 | 16,350 | 28,441 | 58,505 | 23,102 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| M7_Plus_Conformal · E5_Delayed_ACI_g0.005 · XGBoost | 6,020 | 16,429 | 28,519 | 58,831 | 23,198 |
| M8_Enrichment · EXP1_TH2a_C8 · Bi-LSTM | 5,890 | 16,559 | 28,566 | 58,468 | 23,102 |
| M8_Enrichment · EXP1_TH2a_C8 · CatBoost | 6,339 | 16,437 | 29,089 | 58,927 | 23,438 |
| M8_Enrichment · EXP1_TH2a_C8 · LightGBM | 6,036 | 16,405 | 28,332 | 58,722 | 23,151 |
| M8_Enrichment · EXP1_TH2a_C8 · PatchTST | 5,728 | 17,145 | 29,087 | 60,914 | 23,756 |
| M8_Enrichment · EXP1_TH2a_C8 · ST-GNN | 6,172 | 17,277 | 29,684 | 60,060 | 23,900 |
| M8_Enrichment · EXP1_TH2a_C8 · TFT | 5,731 | 16,869 | 28,983 | 60,519 | 23,624 |
| M8_Enrichment · EXP1_TH2a_C8 · XGBoost | 5,910 | 16,303 | 28,380 | 58,992 | 23,145 |
| M8_Enrichment · EXP2_TH2b_C10 · Bi-LSTM | 4,997 | 15,650 | 28,074 | 58,279 | 22,410 |
| M8_Enrichment · EXP2_TH2b_C10 · CatBoost | 6,019 | 16,120 | 28,658 | 57,334 | 22,814 |
| M8_Enrichment · EXP2_TH2b_C10 · LightGBM | 5,860 | 16,175 | 28,214 | 57,469 | 22,722 |
| M8_Enrichment · EXP2_TH2b_C10 · PatchTST | 6,111 | 17,101 | 29,411 | 61,247 | 24,037 |
| M8_Enrichment · EXP2_TH2b_C10 · ST-GNN | 7,254 | 16,778 | 28,932 | 58,325 | 23,768 |
| M8_Enrichment · EXP2_TH2b_C10 · TFT | 5,646 | 15,737 | 29,579 | 59,319 | 23,126 |
| M8_Enrichment · EXP2_TH2b_C10 · XGBoost | 5,626 | 15,977 | 28,010 | 57,317 | 22,521 |
| M8_Enrichment · EXP3_TH2_Full · Bi-LSTM | 5,262 | 15,937 | 27,270 | 58,924 | 22,635 |
| M8_Enrichment · EXP3_TH2_Full · CatBoost | 6,056 | 16,446 | 28,983 | 57,660 | 23,013 |
| M8_Enrichment · EXP3_TH2_Full · LightGBM | 5,671 | 16,289 | 27,593 | 57,197 | 22,527 |
| M8_Enrichment · EXP3_TH2_Full · PatchTST | 4,742 | 15,918 | 27,890 | 59,924 | 22,700 |
| M8_Enrichment · EXP3_TH2_Full · ST-GNN | 6,174 | 17,376 | 29,108 | 59,952 | 23,795 |
| M8_Enrichment · EXP3_TH2_Full · TFT | 5,128 | 16,277 | 28,346 | 60,250 | 23,088 |
| M8_Enrichment · EXP3_TH2_Full · XGBoost | 5,573 | 16,193 | 27,721 | 57,314 | 22,509 |
| M8_Enrichment · EXP4_CleanTrain · Bi-LSTM | 5,543 | 17,310 | 27,484 | 57,720 | 22,795 |
| M8_Enrichment · EXP4_CleanTrain · CatBoost | 6,053 | 16,403 | 28,758 | 57,576 | 22,953 |
| M8_Enrichment · EXP4_CleanTrain · LightGBM | 5,711 | 16,398 | 28,260 | 57,598 | 22,742 |
| M8_Enrichment · EXP4_CleanTrain · PatchTST | 4,783 | 16,054 | 28,376 | 60,451 | 22,937 |
| M8_Enrichment · EXP4_CleanTrain · ST-GNN | 6,494 | 18,065 | 30,286 | 59,954 | 24,254 |
| M8_Enrichment · EXP4_CleanTrain · TFT | 5,598 | 16,459 | 28,382 | 59,496 | 23,146 |
| M8_Enrichment · EXP4_CleanTrain · XGBoost | 5,695 | 16,136 | 27,912 | 57,662 | 22,649 |

## 08 · Ensemble từ trọng số sẵn có

Giao thức Q4. Các ô thiếu seed được ghi theo mẫu báo cáo. [Dữ liệu gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/08_Ensemble_C3/results/ensemble_metrics.csv)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3_Full_Log1p · CatBoost | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · LightGBM | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Mean_3 | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Median_3 | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · XGBoost | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3_Full_Log1p · CatBoost | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · LightGBM | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Mean_3 | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Median_3 | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · XGBoost | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3_Full_Log1p · CatBoost | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · LightGBM | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Mean_3 | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · Median_3 | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| C3_Full_Log1p · XGBoost | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 100, 999) | Chưa đủ (thiếu 42, 100, 999) |

## 09 · Hiệu chỉnh ETA, ablation M3 và objective

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/09_C3_XGBoost_Experiments)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| by_pred_0.25 | 5,309 | 15,752 | 27,898 | 58,857 | 22,558 |
| by_pred_0.5 | 5,796 | 16,426 | 28,891 | 61,453 | 23,626 |
| by_pred_1.0 | 6,834 | 17,956 | 31,023 | 67,169 | 25,966 |
| c3_baseline | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| g1 | 5,017 | 15,383 | 27,035 | 56,647 | 21,742 |
| g1-g4 | 4,966 | 15,346 | 26,946 | 56,585 | 21,688 |
| global_0.25 | 5,803 | 15,398 | 26,779 | 55,955 | 21,889 |
| global_0.5 | 6,899 | 15,733 | 26,652 | 55,445 | 22,294 |
| global_1.0 | 9,291 | 16,654 | 26,551 | 54,510 | 23,284 |
| Objective · quantile 0,5 trên ETA gốc | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · quantile 0,5 trên log1p(ETA) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · đối chứng log1p | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| without-g2 | 5,008 | 15,283 | 27,087 | 56,783 | 21,756 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| by_pred_0.25 | 4,338 | 14,174 | 27,512 | 59,948 | 21,656 |
| by_pred_0.5 | 4,634 | 15,193 | 30,397 | 63,811 | 23,249 |
| by_pred_1.0 | 5,264 | 17,411 | 36,548 | 73,544 | 26,982 |
| c3_baseline | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| g1 | 4,036 | 13,139 | 24,291 | 57,220 | 20,262 |
| g1-g4 | 4,018 | 13,166 | 24,460 | 57,587 | 20,362 |
| global_0.25 | 4,883 | 13,350 | 24,592 | 56,762 | 20,613 |
| global_0.5 | 5,869 | 13,552 | 24,412 | 56,258 | 20,947 |
| global_1.0 | 8,030 | 14,176 | 24,185 | 55,312 | 21,777 |
| Objective · quantile 0,5 trên ETA gốc | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · quantile 0,5 trên log1p(ETA) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · đối chứng log1p | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| without-g2 | 4,028 | 13,067 | 24,439 | 57,169 | 20,256 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| by_pred_0.25 | 4,160 | 14,877 | 26,893 | 58,792 | 21,854 |
| by_pred_0.5 | 4,400 | 15,527 | 28,140 | 62,171 | 23,038 |
| by_pred_1.0 | 4,910 | 16,928 | 31,017 | 69,816 | 25,692 |
| c3_baseline | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| g1 | 3,918 | 14,180 | 25,799 | 55,732 | 20,752 |
| g1-g4 | 3,926 | 14,191 | 25,798 | 55,798 | 20,770 |
| global_0.25 | 4,637 | 14,293 | 25,577 | 55,268 | 20,949 |
| global_0.5 | 5,474 | 14,380 | 25,366 | 54,774 | 21,186 |
| global_1.0 | 7,326 | 14,715 | 25,044 | 53,838 | 21,796 |
| Objective · quantile 0,5 trên ETA gốc | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · quantile 0,5 trên log1p(ETA) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| Objective · đối chứng log1p | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) | Chưa đủ (thiếu 42, 100, 999) |
| without-g2 | 3,929 | 14,231 | 25,884 | 55,774 | 20,786 |

## 10 · M8 và chọn số cây

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/10_C3_Parallel)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10 · macro_hours | 5,320 | 12,260 | 22,816 | 54,538 | 20,132 |
| c10 · mae_log | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| c10 · pooled_hours | 5,172 | 12,845 | 23,596 | 54,261 | 20,247 |
| full · full | 4,913 | 15,136 | 27,305 | 56,194 | 21,581 |
| off · off | 4,978 | 15,289 | 26,920 | 56,305 | 21,616 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10 · macro_hours | 5,250 | 11,587 | 21,862 | 54,653 | 19,558 |
| c10 · mae_log | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| c10 · pooled_hours | 4,815 | 12,166 | 22,757 | 55,015 | 19,688 |
| full · full | 4,057 | 13,146 | 24,591 | 57,174 | 20,303 |
| off · off | 4,055 | 13,057 | 24,677 | 57,613 | 20,392 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| c10 · macro_hours | 4,905 | 12,344 | 23,476 | 55,751 | 20,477 |
| c10 · mae_log | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| c10 · pooled_hours | 4,738 | 12,694 | 23,999 | 55,505 | 20,494 |
| full · full | 3,955 | 14,312 | 25,762 | 55,658 | 20,775 |
| off · off | 3,972 | 14,255 | 25,968 | 55,963 | 20,863 |

## 11 · Tiếp cận bến, CatBoost và soft-gate

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/11_C3_Structural)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| approach-cat | 5,079 | 15,345 | 27,304 | 56,988 | 21,876 |
| approach-xgb | 5,031 | 15,449 | 27,230 | 56,703 | 21,804 |
| c3-cat | 5,038 | 15,178 | 27,019 | 56,489 | 21,672 |
| c3-xgb | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| soft-gate | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| soft_gate | 5,686 | 14,748 | 26,275 | 56,186 | 21,676 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| approach-cat | 4,092 | 13,196 | 24,757 | 56,783 | 20,266 |
| approach-xgb | 4,075 | 13,130 | 24,799 | 57,263 | 20,355 |
| c3-cat | 4,107 | 13,179 | 24,888 | 56,970 | 20,329 |
| c3-xgb | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| soft-gate | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| soft_gate | 4,518 | 12,901 | 23,971 | 56,964 | 20,311 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| approach-cat | 4,004 | 14,318 | 26,011 | 56,063 | 20,924 |
| approach-xgb | 3,988 | 14,374 | 25,879 | 55,842 | 20,858 |
| c3-cat | 4,023 | 14,396 | 26,411 | 56,064 | 20,998 |
| c3-xgb | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| soft-gate | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| soft_gate | 4,384 | 13,907 | 25,075 | 55,337 | 20,706 |

## 12 · ETA vật lý, lịch sử 60 phút và nhiều ngưỡng

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/12_C3_ETA)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-hour · approach-xgb | 4,953 | 15,405 | 26,984 | 56,539 | 21,692 |
| ordinal · c3-xgb | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| ordinal · ordinal_soft_gate | 5,949 | 16,138 | 27,716 | 57,645 | 22,613 |
| physical · c3-xgb | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| physical · physical_residual | 10,436 | 20,450 | 34,482 | 65,378 | 28,092 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-hour · approach-xgb | 4,062 | 13,130 | 24,761 | 57,216 | 20,333 |
| ordinal · c3-xgb | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| ordinal · ordinal_soft_gate | 4,729 | 13,706 | 24,348 | 57,799 | 20,816 |
| physical · c3-xgb | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| physical · physical_residual | 8,953 | 18,663 | 32,017 | 65,538 | 26,432 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-hour · approach-xgb | 3,926 | 14,154 | 25,875 | 55,750 | 20,764 |
| ordinal · c3-xgb | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| ordinal · ordinal_soft_gate | 4,578 | 15,050 | 25,780 | 55,495 | 21,163 |
| physical · c3-xgb | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| physical · physical_residual | 9,560 | 19,211 | 32,985 | 64,898 | 27,261 |

## 13 · Lịch sử AIS 3, 6 và 12 giờ

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/13_C3_History)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-12h · approach-xgb | 4,915 | 15,303 | 27,073 | 56,630 | 21,685 |
| history-3h · approach-xgb | 4,993 | 15,310 | 26,981 | 56,509 | 21,681 |
| history-6h · approach-xgb | 4,885 | 15,275 | 26,911 | 56,342 | 21,582 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-12h · approach-xgb | 4,001 | 13,058 | 24,817 | 58,033 | 20,472 |
| history-3h · approach-xgb | 4,047 | 13,087 | 24,801 | 57,376 | 20,360 |
| history-6h · approach-xgb | 4,030 | 13,089 | 24,767 | 57,496 | 20,371 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| history-12h · approach-xgb | 3,949 | 14,232 | 25,926 | 56,049 | 20,863 |
| history-3h · approach-xgb | 3,950 | 14,227 | 25,972 | 55,792 | 20,810 |
| history-6h · approach-xgb | 3,931 | 14,196 | 25,857 | 55,688 | 20,758 |

## 14 · Bốn khoảng ETA, GPS và trộn checkpoint

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/14_C3_Four_Horizons)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| blend · blend_by_pred_cal | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| blend · blend_fixed | 5,051 | 13,601 | 24,611 | 54,199 | 20,489 |
| blend · blend_global_cal | 5,266 | 12,485 | 23,110 | 54,358 | 20,158 |
| blend · blend_macro_hours | 5,320 | 12,260 | 22,816 | 54,538 | 20,132 |
| blend · blend_mae_log | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| g1 · g1_macro_hours | 5,329 | 12,374 | 23,145 | 54,526 | 20,205 |
| g1 · g1_mae_log | 5,017 | 15,383 | 27,035 | 56,647 | 21,742 |
| gps · gps_macro_hours | 5,346 | 12,113 | 22,625 | 54,721 | 20,128 |
| gps · gps_mae_log | 4,939 | 15,286 | 27,071 | 56,392 | 21,638 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| blend · blend_by_pred_cal | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| blend · blend_fixed | 4,581 | 12,256 | 22,969 | 54,841 | 19,604 |
| blend · blend_global_cal | 5,076 | 11,691 | 22,034 | 54,349 | 19,460 |
| blend · blend_macro_hours | 5,250 | 11,587 | 21,862 | 54,653 | 19,558 |
| blend · blend_mae_log | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| g1 · g1_macro_hours | 5,229 | 11,781 | 22,142 | 54,783 | 19,659 |
| g1 · g1_mae_log | 4,036 | 13,139 | 24,291 | 57,220 | 20,262 |
| gps · gps_macro_hours | 5,168 | 11,767 | 22,110 | 54,697 | 19,606 |
| gps · gps_mae_log | 4,045 | 13,051 | 24,706 | 57,081 | 20,272 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| blend · blend_by_pred_cal | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| blend · blend_fixed | 4,360 | 13,167 | 24,319 | 54,502 | 20,250 |
| blend · blend_global_cal | 4,716 | 12,583 | 23,677 | 55,027 | 20,311 |
| blend · blend_macro_hours | 4,905 | 12,344 | 23,476 | 55,751 | 20,477 |
| blend · blend_mae_log | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| g1 · g1_macro_hours | 4,958 | 12,299 | 23,471 | 55,822 | 20,506 |
| g1 · g1_mae_log | 3,918 | 14,180 | 25,799 | 55,732 | 20,752 |
| gps · gps_macro_hours | 4,942 | 12,273 | 23,393 | 55,770 | 20,471 |
| gps · gps_mae_log | 3,942 | 14,248 | 25,888 | 55,687 | 20,777 |

## 15 · Tái lập mô hình bài báo trên đặc trưng nền

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/15_SOTA_Expanding)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 5,637 | 17,064 | 30,911 | 63,556 | 24,449 |
| CatBoost | 7,593 | 18,845 | 31,289 | 61,089 | 25,165 |
| GRU | 5,651 | 18,304 | 31,657 | 64,054 | 24,944 |
| LightGBM | 8,220 | 18,504 | 30,037 | 59,177 | 24,762 |
| RandomForest | 6,521 | 18,712 | 31,470 | 60,384 | 24,555 |
| Stacked_Ensemble_GBDT | 100,083 | 121,950 | 129,846 | 132,426 | 116,277 |
| TCN | 5,456 | 17,192 | 30,810 | 61,892 | 24,014 |
| VATP_CNN_Attn_LSTM | 5,259 | 16,586 | 30,694 | 61,321 | 23,656 |
| XGBoost | 7,139 | 18,646 | 30,358 | 59,279 | 24,403 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 4,819 | 15,277 | 27,926 | 62,917 | 22,785 |
| CatBoost | 6,716 | 16,984 | 29,474 | 63,420 | 24,287 |
| GRU | 5,232 | 16,649 | 30,373 | 65,079 | 24,058 |
| LightGBM | 7,106 | 16,781 | 28,961 | 63,086 | 24,265 |
| RandomForest | 5,558 | 16,142 | 28,753 | 62,535 | 23,326 |
| Stacked_Ensemble_GBDT | 147,016 | 162,061 | 168,328 | 161,757 | 156,549 |
| TCN | 4,738 | 15,312 | 27,618 | 60,698 | 22,238 |
| VATP_CNN_Attn_LSTM | 5,048 | 15,217 | 27,930 | 60,924 | 22,439 |
| XGBoost | 6,293 | 16,292 | 28,645 | 62,942 | 23,744 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 5,047 | 14,896 | 27,827 | 59,415 | 22,504 |
| CatBoost | 6,037 | 16,205 | 28,277 | 58,204 | 22,983 |
| GRU | 4,429 | 16,665 | 27,978 | 60,289 | 22,825 |
| LightGBM | 5,944 | 15,923 | 27,089 | 57,292 | 22,521 |
| RandomForest | 4,753 | 15,544 | 27,359 | 57,312 | 21,971 |
| Stacked_Ensemble_GBDT | 129,514 | 140,738 | 143,484 | 131,225 | 134,105 |
| TCN | 3,990 | 15,169 | 26,946 | 58,281 | 21,730 |
| VATP_CNN_Attn_LSTM | 4,196 | 14,642 | 26,440 | 57,574 | 21,481 |
| XGBoost | 5,244 | 15,733 | 26,732 | 56,936 | 22,052 |

## 16 · Mô hình bài báo trên C3 *(đã chạy lại 54/54 thư mục trên RTMA `q1..q4`)*

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/16_C3_Paper_Models)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 6,293 | 18,032 | 28,476 | 57,739 | 23,319 |
| CatBoost | 5,122 | 15,270 | 26,900 | 56,195 | 21,645 |
| GRU | 6,911 | 19,501 | 32,100 | 62,149 | 25,369 |
| LightGBM | 4,991 | 15,093 | 26,523 | 56,234 | 21,508 |
| RandomForest | 4,982 | 14,648 | 26,968 | 56,753 | 21,574 |
| Stacked_Ensemble_GBDT | 95,267 | 118,966 | 126,072 | 131,153 | 112,748 |
| TCN | 6,477 | 20,084 | 33,597 | 64,494 | 26,053 |
| VATP_CNN_Attn_LSTM | 6,747 | 18,231 | 29,764 | 58,925 | 23,981 |
| XGBoost | 5,008 | 14,823 | 26,445 | 56,107 | 21,413 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 5,305 | 13,612 | 25,796 | 58,047 | 21,278 |
| CatBoost | 4,072 | 13,104 | 24,660 | 56,976 | 20,264 |
| GRU | 4,685 | 15,216 | 27,721 | 61,190 | 22,331 |
| LightGBM | 4,092 | 12,962 | 24,501 | 57,746 | 20,387 |
| RandomForest | 4,155 | 12,912 | 24,759 | 58,306 | 20,557 |
| Stacked_Ensemble_GBDT | 143,865 | 158,931 | 165,153 | 159,840 | 153,682 |
| TCN | 4,197 | 14,758 | 27,152 | 60,236 | 21,742 |
| VATP_CNN_Attn_LSTM | 4,325 | 14,095 | 26,720 | 59,852 | 21,493 |
| XGBoost | 4,077 | 12,785 | 24,268 | 57,766 | 20,314 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| BiLSTM_Attention | 6,142 | 15,141 | 25,913 | 55,781 | 21,914 |
| CatBoost | 3,981 | 14,258 | 25,748 | 55,893 | 20,823 |
| GRU | 4,614 | 16,746 | 28,787 | 59,645 | 22,870 |
| LightGBM | 3,927 | 14,209 | 25,706 | 55,815 | 20,766 |
| RandomForest | 3,780 | 13,812 | 25,105 | 55,184 | 20,394 |
| Stacked_Ensemble_GBDT | 126,949 | 139,214 | 143,296 | 134,063 | 133,367 |
| TCN | 4,500 | 16,141 | 28,295 | 60,200 | 22,758 |
| VATP_CNN_Attn_LSTM | 4,836 | 15,860 | 27,121 | 58,640 | 22,351 |
| XGBoost | 3,837 | 13,972 | 25,095 | 55,141 | 20,443 |

## 17 · Checkpoint ngắn, chờ gần bến và trộn Random Forest

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/17_C3_ETA_Refinement)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| rf_blend_by_pred | 4,897 | 13,817 | 22,889 | 52,885 | 19,949 |
| rf_blend_fixed | 4,912 | 13,792 | 23,428 | 53,163 | 20,085 |
| short_checkpoint | 6,634 | 9,254 | 21,486 | 63,352 | 21,766 |
| three_checkpoint | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| waiting_two_checkpoint | 4,971 | 13,738 | 22,417 | 53,180 | 19,965 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| rf_blend_by_pred | 4,151 | 12,477 | 21,654 | 53,001 | 18,896 |
| rf_blend_fixed | 4,140 | 12,482 | 22,109 | 53,280 | 19,012 |
| short_checkpoint | 6,476 | 9,535 | 20,446 | 59,947 | 20,586 |
| three_checkpoint | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| waiting_two_checkpoint | 4,178 | 12,362 | 21,616 | 53,294 | 18,940 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| rf_blend_by_pred | 3,867 | 13,541 | 22,752 | 53,721 | 19,730 |
| rf_blend_fixed | 3,890 | 13,547 | 23,022 | 53,469 | 19,721 |
| short_checkpoint | 6,217 | 10,276 | 21,981 | 61,531 | 21,713 |
| three_checkpoint | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| waiting_two_checkpoint | 3,963 | 13,501 | 22,526 | 54,084 | 19,815 |

## 18 · Trọng số ETA, độ tin cậy AIS và bất đồng checkpoint

[Notebook và kết quả gốc](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/18_C3_Pipeline_Upgrade)

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| ais_two_checkpoint | 5,043 | 13,704 | 22,296 | 52,895 | 19,907 |
| disagreement_global_mix | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| disagreement_grouped_mix | 5,196 | 13,269 | 21,493 | 53,535 | 19,903 |
| disagreement_two_checkpoint | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| three_checkpoint | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| weighted_two_checkpoint | 6,384 | 13,924 | 21,689 | 52,110 | 20,265 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| ais_two_checkpoint | 4,173 | 12,315 | 21,837 | 53,387 | 18,978 |
| disagreement_global_mix | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| disagreement_grouped_mix | 4,379 | 12,158 | 20,840 | 53,195 | 18,856 |
| disagreement_two_checkpoint | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| three_checkpoint | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| weighted_two_checkpoint | 5,380 | 12,159 | 21,164 | 52,547 | 19,183 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| ais_two_checkpoint | 3,982 | 13,531 | 22,617 | 54,230 | 19,876 |
| disagreement_global_mix | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| disagreement_grouped_mix | 4,067 | 13,168 | 21,711 | 54,241 | 19,715 |
| disagreement_two_checkpoint | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| three_checkpoint | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| weighted_two_checkpoint | 4,755 | 13,660 | 22,042 | 53,160 | 19,913 |

## Tái lập Optuna Q1

Bảng Q1 cung cấp kết quả tổng hợp của giao thức Q1 và bộ siêu tham số. Kết quả tái lập ba fold theo bốn khoảng nằm ở đợt 15. [CSV Optuna Q1](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/optuna_sota_q1/c2379bd2f3202777c6900ea191e6d412e01f7516e46df707104dd207c432d0ad/optuna_sota_summary.csv)
