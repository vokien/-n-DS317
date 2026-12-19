# Tổng hợp MAE Đợt 24 · 7 Mô hình Baseline trên C3

Xac minh `eval_sha256`: **Khop 100%** voi chuan 17_C3_ETA_Refinement o tat ca cac cap `(fold, seed)` da thu thap.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 5.516 | 15.800 | 27.773 | 59.163 | 22.705 |
| bilstm_c3_macro_hours | 5.379 | 15.708 | 28.267 | 59.499 | 22.766 |
| bilstm_c3_mae_log | 5.525 | 16.071 | 29.182 | 60.001 | 23.143 |
| bilstm_c3_short_hours | 5.379 | 15.708 | 28.267 | 59.499 | 22.766 |
| bilstm_c3_three_checkpoint | 5.516 | 15.800 | 27.773 | 59.163 | 22.705 |
| bilstm_c3_two_checkpoint | 5.516 | 15.800 | 27.773 | 59.163 | 22.705 |
| cat_c3_disagreement_grouped_mix | 5.060 | 13.430 | 21.604 | 53.400 | 19.866 |
| cat_c3_macro_hours | 5.687 | 11.847 | 23.230 | 55.232 | 20.402 |
| cat_c3_mae_log | 5.040 | 15.184 | 27.039 | 56.595 | 21.700 |
| cat_c3_short_hours | 6.842 | 9.405 | 21.424 | 62.853 | 21.774 |
| cat_c3_three_checkpoint | 5.198 | 13.255 | 21.494 | 53.541 | 19.901 |
| cat_c3_two_checkpoint | 5.007 | 13.850 | 22.712 | 53.159 | 20.037 |
| lgb_c3_disagreement_grouped_mix | 5.156 | 13.434 | 21.578 | 53.348 | 19.895 |
| lgb_c3_macro_hours | 5.346 | 12.337 | 22.978 | 54.962 | 20.278 |
| lgb_c3_mae_log | 5.037 | 15.411 | 27.254 | 56.810 | 21.826 |
| lgb_c3_short_hours | 6.768 | 9.282 | 21.768 | 63.944 | 21.997 |
| lgb_c3_three_checkpoint | 5.415 | 13.216 | 21.270 | 53.582 | 19.965 |
| lgb_c3_two_checkpoint | 4.992 | 13.876 | 22.600 | 53.149 | 20.022 |
| patchtst_c3_disagreement_grouped_mix | 5.420 | 15.692 | 28.076 | 58.869 | 22.616 |
| patchtst_c3_macro_hours | 5.843 | 16.242 | 28.949 | 58.856 | 23.034 |
| patchtst_c3_mae_log | 5.303 | 15.364 | 28.606 | 60.048 | 22.824 |
| patchtst_c3_short_hours | 5.429 | 15.491 | 28.590 | 60.405 | 22.980 |
| patchtst_c3_three_checkpoint | 5.426 | 15.632 | 28.045 | 58.857 | 22.598 |
| patchtst_c3_two_checkpoint | 5.415 | 15.724 | 28.327 | 58.820 | 22.645 |
| stgnn_c3_disagreement_grouped_mix | 5.219 | 15.980 | 28.571 | 59.899 | 22.891 |
| stgnn_c3_macro_hours | 5.244 | 15.996 | 29.006 | 60.077 | 23.001 |
| stgnn_c3_mae_log | 5.212 | 16.213 | 29.540 | 59.686 | 23.026 |
| stgnn_c3_short_hours | 5.295 | 15.952 | 29.176 | 60.406 | 23.107 |
| stgnn_c3_three_checkpoint | 5.220 | 15.964 | 28.531 | 59.882 | 22.879 |
| stgnn_c3_two_checkpoint | 5.218 | 16.020 | 28.734 | 59.903 | 22.923 |
| tft_c3_disagreement_grouped_mix | 5.011 | 15.408 | 27.859 | 57.510 | 22.049 |
| tft_c3_macro_hours | 4.638 | 14.919 | 28.011 | 58.189 | 21.959 |
| tft_c3_mae_log | 5.052 | 16.126 | 29.068 | 59.510 | 22.845 |
| tft_c3_short_hours | 4.638 | 14.919 | 28.011 | 58.189 | 21.959 |
| tft_c3_three_checkpoint | 5.013 | 15.454 | 27.869 | 57.481 | 22.055 |
| tft_c3_two_checkpoint | 5.009 | 15.389 | 27.819 | 57.525 | 22.042 |
| xgb_tpe_disagreement_grouped_mix | 6.121 | 13.064 | 20.896 | 53.661 | 20.191 |
| xgb_tpe_macro_hours | 5.309 | 11.843 | 22.303 | 54.653 | 19.988 |
| xgb_tpe_mae_log | 5.074 | 15.049 | 26.522 | 56.307 | 21.546 |
| xgb_tpe_short_hours | 6.312 | 9.446 | 21.209 | 61.645 | 21.261 |
| xgb_tpe_three_checkpoint | 6.294 | 12.937 | 20.831 | 53.691 | 20.233 |
| xgb_tpe_two_checkpoint | 5.471 | 13.484 | 21.655 | 53.301 | 20.038 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 3.776 | 12.942 | 25.592 | 57.194 | 20.271 |
| bilstm_c3_macro_hours | 3.769 | 13.032 | 25.843 | 57.218 | 20.326 |
| bilstm_c3_mae_log | 3.729 | 13.107 | 26.240 | 57.989 | 20.555 |
| bilstm_c3_short_hours | 3.729 | 13.107 | 26.240 | 57.989 | 20.555 |
| bilstm_c3_three_checkpoint | 3.776 | 12.944 | 25.591 | 57.193 | 20.271 |
| bilstm_c3_two_checkpoint | 3.776 | 12.942 | 25.592 | 57.195 | 20.271 |
| cat_c3_disagreement_grouped_mix | 4.532 | 12.188 | 21.098 | 52.789 | 18.872 |
| cat_c3_macro_hours | 5.577 | 11.833 | 22.641 | 54.630 | 19.848 |
| cat_c3_mae_log | 4.111 | 13.217 | 24.993 | 57.260 | 20.416 |
| cat_c3_short_hours | 6.770 | 9.795 | 20.683 | 59.907 | 20.777 |
| cat_c3_three_checkpoint | 4.654 | 12.057 | 20.953 | 52.838 | 18.885 |
| cat_c3_two_checkpoint | 4.252 | 12.605 | 22.071 | 52.967 | 19.018 |
| lgb_c3_disagreement_grouped_mix | 4.416 | 11.931 | 20.946 | 53.730 | 18.951 |
| lgb_c3_macro_hours | 5.269 | 11.806 | 22.110 | 55.165 | 19.754 |
| lgb_c3_mae_log | 4.073 | 13.134 | 24.871 | 58.366 | 20.593 |
| lgb_c3_short_hours | 6.650 | 9.524 | 20.581 | 60.844 | 20.866 |
| lgb_c3_three_checkpoint | 4.625 | 11.853 | 20.720 | 53.808 | 19.009 |
| lgb_c3_two_checkpoint | 4.184 | 12.380 | 21.695 | 53.757 | 19.056 |
| patchtst_c3_disagreement_grouped_mix | 4.144 | 13.621 | 25.884 | 58.357 | 20.865 |
| patchtst_c3_macro_hours | 4.272 | 13.919 | 26.207 | 58.596 | 21.082 |
| patchtst_c3_mae_log | 4.108 | 13.833 | 26.790 | 59.808 | 21.334 |
| patchtst_c3_short_hours | 3.961 | 13.471 | 26.538 | 59.392 | 21.066 |
| patchtst_c3_three_checkpoint | 4.142 | 13.606 | 25.904 | 58.366 | 20.865 |
| patchtst_c3_two_checkpoint | 4.156 | 13.718 | 25.928 | 58.498 | 20.928 |
| stgnn_c3_disagreement_grouped_mix | 4.148 | 13.672 | 25.334 | 57.276 | 20.582 |
| stgnn_c3_macro_hours | 4.050 | 13.578 | 25.791 | 57.660 | 20.664 |
| stgnn_c3_mae_log | 4.058 | 14.395 | 27.157 | 59.348 | 21.391 |
| stgnn_c3_short_hours | 4.050 | 13.578 | 25.791 | 57.660 | 20.664 |
| stgnn_c3_three_checkpoint | 4.148 | 13.692 | 25.320 | 57.277 | 20.585 |
| stgnn_c3_two_checkpoint | 4.148 | 13.663 | 25.375 | 57.256 | 20.581 |
| tft_c3_disagreement_grouped_mix | 3.413 | 12.580 | 24.866 | 58.064 | 20.143 |
| tft_c3_macro_hours | 3.376 | 12.529 | 24.990 | 58.378 | 20.195 |
| tft_c3_mae_log | 3.396 | 12.841 | 25.452 | 58.639 | 20.388 |
| tft_c3_short_hours | 3.283 | 12.726 | 25.356 | 58.592 | 20.290 |
| tft_c3_three_checkpoint | 3.413 | 12.580 | 24.858 | 58.069 | 20.142 |
| tft_c3_two_checkpoint | 3.413 | 12.581 | 24.898 | 58.069 | 20.148 |
| xgb_tpe_disagreement_grouped_mix | 4.666 | 11.654 | 21.061 | 53.134 | 18.885 |
| xgb_tpe_macro_hours | 5.009 | 11.375 | 21.657 | 54.678 | 19.384 |
| xgb_tpe_mae_log | 4.046 | 12.956 | 24.411 | 57.428 | 20.286 |
| xgb_tpe_short_hours | 6.160 | 9.456 | 20.348 | 58.863 | 20.184 |
| xgb_tpe_three_checkpoint | 5.012 | 11.501 | 20.849 | 53.189 | 18.979 |
| xgb_tpe_two_checkpoint | 4.383 | 11.992 | 21.695 | 53.763 | 19.056 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| bilstm_c3_disagreement_grouped_mix | 4.140 | 14.755 | 26.495 | 56.891 | 21.322 |
| bilstm_c3_macro_hours | 3.976 | 14.943 | 26.811 | 57.505 | 21.474 |
| bilstm_c3_mae_log | 3.920 | 15.241 | 27.615 | 58.537 | 21.858 |
| bilstm_c3_short_hours | 4.088 | 14.972 | 27.380 | 58.318 | 21.794 |
| bilstm_c3_three_checkpoint | 4.141 | 14.750 | 26.492 | 56.873 | 21.317 |
| bilstm_c3_two_checkpoint | 4.010 | 14.908 | 26.668 | 57.222 | 21.400 |
| cat_c3_disagreement_grouped_mix | 4.101 | 13.414 | 22.088 | 54.253 | 19.836 |
| cat_c3_macro_hours | 5.319 | 12.285 | 23.815 | 56.332 | 20.821 |
| cat_c3_mae_log | 4.023 | 14.396 | 26.411 | 56.064 | 20.998 |
| cat_c3_short_hours | 6.470 | 10.539 | 22.270 | 61.287 | 21.861 |
| cat_c3_three_checkpoint | 4.258 | 13.342 | 22.042 | 54.181 | 19.865 |
| cat_c3_two_checkpoint | 4.034 | 13.780 | 22.904 | 54.045 | 19.946 |
| lgb_c3_disagreement_grouped_mix | 4.035 | 13.309 | 21.898 | 54.288 | 19.769 |
| lgb_c3_macro_hours | 5.025 | 12.393 | 23.391 | 56.214 | 20.633 |
| lgb_c3_mae_log | 3.989 | 14.300 | 26.010 | 56.117 | 20.923 |
| lgb_c3_short_hours | 6.335 | 10.381 | 22.095 | 62.175 | 21.947 |
| lgb_c3_three_checkpoint | 4.214 | 13.204 | 21.828 | 54.310 | 19.819 |
| lgb_c3_two_checkpoint | 3.979 | 13.610 | 22.499 | 54.216 | 19.872 |
| patchtst_c3_disagreement_grouped_mix | 4.268 | 15.911 | 27.330 | 58.670 | 22.142 |
| patchtst_c3_macro_hours | 4.218 | 15.732 | 27.513 | 58.770 | 22.126 |
| patchtst_c3_mae_log | 4.325 | 16.388 | 28.459 | 59.242 | 22.534 |
| patchtst_c3_short_hours | 4.218 | 15.732 | 27.513 | 58.770 | 22.126 |
| patchtst_c3_three_checkpoint | 4.265 | 15.911 | 27.331 | 58.671 | 22.141 |
| patchtst_c3_two_checkpoint | 4.270 | 15.910 | 27.330 | 58.671 | 22.142 |
| stgnn_c3_disagreement_grouped_mix | 4.352 | 15.000 | 26.356 | 57.066 | 21.485 |
| stgnn_c3_macro_hours | 4.343 | 15.185 | 26.728 | 57.387 | 21.648 |
| stgnn_c3_mae_log | 4.233 | 15.204 | 27.433 | 58.177 | 21.885 |
| stgnn_c3_short_hours | 4.233 | 15.204 | 27.433 | 58.177 | 21.885 |
| stgnn_c3_three_checkpoint | 4.352 | 15.010 | 26.361 | 57.068 | 21.488 |
| stgnn_c3_two_checkpoint | 4.351 | 14.996 | 26.382 | 57.054 | 21.485 |
| tft_c3_disagreement_grouped_mix | 3.929 | 14.266 | 25.396 | 57.706 | 21.163 |
| tft_c3_macro_hours | 3.808 | 14.315 | 26.171 | 58.054 | 21.307 |
| tft_c3_mae_log | 3.917 | 14.510 | 26.601 | 58.490 | 21.554 |
| tft_c3_short_hours | 3.472 | 14.277 | 26.757 | 59.069 | 21.461 |
| tft_c3_three_checkpoint | 3.925 | 14.272 | 25.398 | 57.735 | 21.170 |
| tft_c3_two_checkpoint | 3.930 | 14.277 | 25.607 | 57.672 | 21.185 |
| xgb_tpe_disagreement_grouped_mix | 4.473 | 12.947 | 21.318 | 53.947 | 19.720 |
| xgb_tpe_macro_hours | 4.599 | 12.117 | 22.891 | 54.741 | 19.989 |
| xgb_tpe_mae_log | 3.866 | 14.082 | 25.303 | 55.189 | 20.519 |
| xgb_tpe_short_hours | 5.655 | 10.409 | 21.675 | 59.640 | 21.032 |
| xgb_tpe_three_checkpoint | 4.699 | 12.742 | 21.175 | 54.082 | 19.783 |
| xgb_tpe_two_checkpoint | 4.152 | 13.261 | 22.237 | 53.533 | 19.679 |
