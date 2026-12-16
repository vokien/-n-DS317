# Tổng hợp MAE Đợt 24 · 7 Mô hình Baseline trên C3

Xac minh `eval_sha256`: **Khop 100%** voi chuan 17_C3_ETA_Refinement o tat ca cac cap `(fold, seed)` da thu thap.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 5.537 | 15.931 | 28.137 | 59.900 | 22.957 |
| bilstm_c3_macro_hours | 5.405 | 15.868 | 28.706 | 60.415 | 23.076 |
| bilstm_c3_mae_log | 5.546 | 16.202 | 29.546 | 60.702 | 23.387 |
| bilstm_c3_short_hours | 5.405 | 15.868 | 28.706 | 60.415 | 23.076 |
| bilstm_c3_three_checkpoint | 5.537 | 15.931 | 28.137 | 59.900 | 22.957 |
| bilstm_c3_two_checkpoint | 5.537 | 15.931 | 28.137 | 59.900 | 22.957 |
| cat_c3_disagreement_grouped_mix | 5.058 | 13.424 | 21.585 | 53.322 | 19.845 |
| cat_c3_macro_hours | 5.687 | 11.847 | 23.230 | 55.232 | 20.402 |
| cat_c3_mae_log | 5.038 | 15.178 | 27.019 | 56.489 | 21.672 |
| cat_c3_short_hours | 6.842 | 9.405 | 21.424 | 62.853 | 21.774 |
| cat_c3_three_checkpoint | 5.197 | 13.249 | 21.476 | 53.465 | 19.880 |
| cat_c3_two_checkpoint | 5.005 | 13.844 | 22.693 | 53.084 | 20.016 |
| lgb_c3_disagreement_grouped_mix | 5.156 | 13.443 | 21.601 | 53.395 | 19.911 |
| lgb_c3_macro_hours | 5.346 | 12.337 | 22.976 | 54.958 | 20.276 |
| lgb_c3_mae_log | 5.037 | 15.419 | 27.278 | 56.864 | 21.843 |
| lgb_c3_short_hours | 6.768 | 9.282 | 21.768 | 63.944 | 21.997 |
| lgb_c3_three_checkpoint | 5.415 | 13.221 | 21.291 | 53.628 | 19.979 |
| lgb_c3_two_checkpoint | 4.992 | 13.884 | 22.625 | 53.197 | 20.038 |
| patchtst_c3_disagreement_grouped_mix | 5.418 | 15.725 | 28.120 | 58.740 | 22.603 |
| patchtst_c3_macro_hours | 5.850 | 16.345 | 29.126 | 58.954 | 23.107 |
| patchtst_c3_mae_log | 5.301 | 15.388 | 28.632 | 59.864 | 22.794 |
| patchtst_c3_short_hours | 5.430 | 15.548 | 28.676 | 60.407 | 23.008 |
| patchtst_c3_three_checkpoint | 5.424 | 15.667 | 28.093 | 58.728 | 22.586 |
| patchtst_c3_two_checkpoint | 5.413 | 15.756 | 28.371 | 58.705 | 22.634 |
| stgnn_c3_disagreement_grouped_mix | 5.196 | 15.806 | 28.217 | 59.358 | 22.678 |
| stgnn_c3_macro_hours | 5.229 | 15.884 | 28.748 | 59.656 | 22.844 |
| stgnn_c3_mae_log | 5.189 | 16.044 | 29.205 | 59.117 | 22.810 |
| stgnn_c3_short_hours | 5.287 | 15.897 | 29.069 | 60.332 | 23.060 |
| stgnn_c3_three_checkpoint | 5.197 | 15.790 | 28.177 | 59.343 | 22.666 |
| stgnn_c3_two_checkpoint | 5.195 | 15.847 | 28.386 | 59.343 | 22.706 |
| tft_c3_disagreement_grouped_mix | 5.009 | 15.366 | 27.787 | 57.334 | 21.993 |
| tft_c3_macro_hours | 4.650 | 14.930 | 28.091 | 58.305 | 22.008 |
| tft_c3_mae_log | 5.051 | 16.086 | 28.997 | 59.257 | 22.773 |
| tft_c3_short_hours | 4.650 | 14.930 | 28.091 | 58.305 | 22.008 |
| tft_c3_three_checkpoint | 5.011 | 15.413 | 27.796 | 57.299 | 21.998 |
| tft_c3_two_checkpoint | 5.006 | 15.348 | 27.748 | 57.354 | 21.988 |
| xgb_tpe_disagreement_grouped_mix | 6.124 | 13.094 | 20.986 | 53.835 | 20.250 |
| xgb_tpe_macro_hours | 5.312 | 11.864 | 22.359 | 54.748 | 20.022 |
| xgb_tpe_mae_log | 5.076 | 15.084 | 26.632 | 56.516 | 21.615 |
| xgb_tpe_short_hours | 6.314 | 9.461 | 21.246 | 61.704 | 21.284 |
| xgb_tpe_three_checkpoint | 6.297 | 12.963 | 20.915 | 53.861 | 20.289 |
| xgb_tpe_two_checkpoint | 5.473 | 13.515 | 21.753 | 53.483 | 20.100 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 3.782 | 13.047 | 25.844 | 57.925 | 20.495 |
| bilstm_c3_macro_hours | 3.775 | 13.141 | 26.087 | 57.880 | 20.534 |
| bilstm_c3_mae_log | 3.750 | 13.287 | 26.617 | 58.988 | 20.880 |
| bilstm_c3_short_hours | 3.750 | 13.287 | 26.617 | 58.988 | 20.880 |
| bilstm_c3_three_checkpoint | 3.782 | 13.053 | 25.840 | 57.922 | 20.495 |
| bilstm_c3_two_checkpoint | 3.782 | 13.047 | 25.849 | 57.924 | 20.495 |
| cat_c3_disagreement_grouped_mix | 4.414 | 12.209 | 21.035 | 52.567 | 18.769 |
| cat_c3_macro_hours | 5.577 | 11.833 | 22.641 | 54.630 | 19.848 |
| cat_c3_mae_log | 4.107 | 13.179 | 24.888 | 56.970 | 20.329 |
| cat_c3_short_hours | 6.770 | 9.795 | 20.683 | 59.907 | 20.777 |
| cat_c3_three_checkpoint | 4.571 | 12.059 | 20.882 | 52.621 | 18.792 |
| cat_c3_two_checkpoint | 4.172 | 12.603 | 21.990 | 52.734 | 18.921 |
| lgb_c3_disagreement_grouped_mix | 4.278 | 11.963 | 20.898 | 53.541 | 18.853 |
| lgb_c3_macro_hours | 5.269 | 11.806 | 22.110 | 55.166 | 19.754 |
| lgb_c3_mae_log | 4.069 | 13.102 | 24.779 | 58.108 | 20.517 |
| lgb_c3_short_hours | 6.650 | 9.524 | 20.581 | 60.844 | 20.866 |
| lgb_c3_three_checkpoint | 4.549 | 11.858 | 20.660 | 53.619 | 18.928 |
| lgb_c3_two_checkpoint | 4.119 | 12.416 | 21.625 | 53.506 | 18.973 |
| patchtst_c3_disagreement_grouped_mix | 4.114 | 13.514 | 25.739 | 58.022 | 20.739 |
| patchtst_c3_macro_hours | 4.263 | 13.874 | 26.092 | 58.304 | 20.992 |
| patchtst_c3_mae_log | 4.099 | 13.790 | 26.697 | 59.586 | 21.263 |
| patchtst_c3_short_hours | 3.948 | 13.372 | 26.300 | 58.696 | 20.859 |
| patchtst_c3_three_checkpoint | 4.085 | 13.523 | 25.769 | 58.035 | 20.735 |
| patchtst_c3_two_checkpoint | 4.230 | 13.629 | 25.776 | 58.202 | 20.857 |
| stgnn_c3_disagreement_grouped_mix | 4.139 | 13.662 | 25.350 | 57.767 | 20.678 |
| stgnn_c3_macro_hours | 4.046 | 13.585 | 25.761 | 58.017 | 20.731 |
| stgnn_c3_mae_log | 4.065 | 14.471 | 27.290 | 60.065 | 21.576 |
| stgnn_c3_short_hours | 4.046 | 13.585 | 25.761 | 58.017 | 20.731 |
| stgnn_c3_three_checkpoint | 4.143 | 13.676 | 25.335 | 57.779 | 20.683 |
| stgnn_c3_two_checkpoint | 4.138 | 13.673 | 25.381 | 57.738 | 20.677 |
| tft_c3_disagreement_grouped_mix | 3.420 | 12.650 | 24.993 | 58.399 | 20.253 |
| tft_c3_macro_hours | 3.382 | 12.599 | 25.121 | 58.739 | 20.312 |
| tft_c3_mae_log | 3.398 | 12.879 | 25.576 | 58.953 | 20.485 |
| tft_c3_short_hours | 3.289 | 12.809 | 25.545 | 59.002 | 20.427 |
| tft_c3_three_checkpoint | 3.421 | 12.657 | 24.987 | 58.398 | 20.254 |
| tft_c3_two_checkpoint | 3.418 | 12.650 | 25.028 | 58.411 | 20.259 |
| xgb_tpe_disagreement_grouped_mix | 4.444 | 11.802 | 21.059 | 52.981 | 18.787 |
| xgb_tpe_macro_hours | 5.009 | 11.374 | 21.654 | 54.673 | 19.382 |
| xgb_tpe_mae_log | 4.043 | 12.928 | 24.339 | 57.236 | 20.228 |
| xgb_tpe_short_hours | 6.160 | 9.457 | 20.349 | 58.865 | 20.185 |
| xgb_tpe_three_checkpoint | 4.804 | 11.647 | 20.844 | 53.030 | 18.885 |
| xgb_tpe_two_checkpoint | 4.241 | 12.075 | 21.648 | 53.616 | 18.975 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 4.015 | 14.878 | 26.609 | 57.048 | 21.348 |
| bilstm_c3_macro_hours | 3.976 | 14.943 | 26.811 | 57.505 | 21.474 |
| bilstm_c3_mae_log | 3.920 | 15.241 | 27.615 | 58.537 | 21.858 |
| bilstm_c3_short_hours | 4.088 | 14.972 | 27.380 | 58.318 | 21.794 |
| bilstm_c3_three_checkpoint | 4.015 | 14.880 | 26.646 | 57.012 | 21.345 |
| bilstm_c3_two_checkpoint | 4.013 | 14.902 | 26.627 | 57.270 | 21.405 |
| cat_c3_disagreement_grouped_mix | 4.078 | 13.499 | 22.104 | 54.196 | 19.834 |
| cat_c3_macro_hours | 5.319 | 12.285 | 23.815 | 56.332 | 20.821 |
| cat_c3_mae_log | 4.023 | 14.396 | 26.411 | 56.064 | 20.998 |
| cat_c3_short_hours | 6.470 | 10.539 | 22.270 | 61.287 | 21.861 |
| cat_c3_three_checkpoint | 4.258 | 13.415 | 22.052 | 54.120 | 19.868 |
| cat_c3_two_checkpoint | 4.018 | 13.790 | 22.910 | 54.048 | 19.943 |
| lgb_c3_disagreement_grouped_mix | 3.996 | 13.346 | 21.917 | 54.300 | 19.765 |
| lgb_c3_macro_hours | 5.025 | 12.393 | 23.391 | 56.214 | 20.633 |
| lgb_c3_mae_log | 3.989 | 14.300 | 26.010 | 56.117 | 20.923 |
| lgb_c3_short_hours | 6.335 | 10.381 | 22.095 | 62.175 | 21.947 |
| lgb_c3_three_checkpoint | 4.083 | 13.277 | 21.873 | 54.347 | 19.792 |
| lgb_c3_two_checkpoint | 3.979 | 13.610 | 22.499 | 54.216 | 19.872 |
| patchtst_c3_disagreement_grouped_mix | 4.265 | 15.934 | 27.387 | 58.727 | 22.165 |
| patchtst_c3_macro_hours | 4.218 | 15.732 | 27.513 | 58.770 | 22.126 |
| patchtst_c3_mae_log | 4.325 | 16.388 | 28.459 | 59.242 | 22.534 |
| patchtst_c3_short_hours | 4.218 | 15.732 | 27.513 | 58.770 | 22.126 |
| patchtst_c3_three_checkpoint | 4.265 | 15.929 | 27.393 | 58.728 | 22.165 |
| patchtst_c3_two_checkpoint | 4.266 | 15.948 | 27.384 | 58.720 | 22.166 |
| stgnn_c3_disagreement_grouped_mix | 4.231 | 15.092 | 26.576 | 57.325 | 21.543 |
| stgnn_c3_macro_hours | 4.343 | 15.185 | 26.728 | 57.387 | 21.648 |
| stgnn_c3_mae_log | 4.233 | 15.204 | 27.433 | 58.177 | 21.885 |
| stgnn_c3_short_hours | 4.233 | 15.204 | 27.433 | 58.177 | 21.885 |
| stgnn_c3_three_checkpoint | 4.231 | 15.092 | 26.593 | 57.320 | 21.545 |
| stgnn_c3_two_checkpoint | 4.231 | 15.091 | 26.598 | 57.325 | 21.546 |
| tft_c3_disagreement_grouped_mix | 3.747 | 14.400 | 25.712 | 57.941 | 21.213 |
| tft_c3_macro_hours | 3.808 | 14.315 | 26.171 | 58.054 | 21.307 |
| tft_c3_mae_log | 3.917 | 14.510 | 26.601 | 58.490 | 21.554 |
| tft_c3_short_hours | 3.472 | 14.277 | 26.757 | 59.069 | 21.461 |
| tft_c3_three_checkpoint | 3.743 | 14.404 | 25.703 | 57.956 | 21.214 |
| tft_c3_two_checkpoint | 3.799 | 14.367 | 25.851 | 57.925 | 21.241 |
| xgb_tpe_disagreement_grouped_mix | 4.142 | 13.134 | 21.426 | 54.029 | 19.652 |
| xgb_tpe_macro_hours | 4.599 | 12.117 | 22.891 | 54.741 | 19.989 |
| xgb_tpe_mae_log | 3.866 | 14.082 | 25.303 | 55.189 | 20.519 |
| xgb_tpe_short_hours | 5.655 | 10.409 | 21.675 | 59.640 | 21.032 |
| xgb_tpe_three_checkpoint | 4.435 | 12.933 | 21.269 | 54.107 | 19.730 |
| xgb_tpe_two_checkpoint | 3.981 | 13.353 | 22.297 | 53.584 | 19.646 |
