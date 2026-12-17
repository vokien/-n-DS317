# Tong hop Thuc nghiem 27 - CatBoost Quantile (alpha=0.5, target=log1p)

Xac minh `eval_sha256`: **Khop 100%** voi chuan 17_C3_ETA_Refinement o tat ca cac cap `(fold, seed)` da thu thap.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 4.139 | 14.093 | 25.654 | 56.506 | 20.869 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 3.383 | 12.597 | 23.833 | 56.759 | 19.696 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 3.295 | 13.309 | 25.210 | 55.955 | 20.272 |

## Tong hop Conformal M7+ (3-Seed Mean theo Fold - Split Eval)

| Fold | Bien phap | Strata | PICP (%) | MPIW (h) | Winkler (h) |
|---|---|---|---:|---:|---:|
| Fold_1 | E0_M7_Global | All | 91.14% | 954.64 | 1160.45 |
| Fold_1 | E0_M7_Global | LE_168h | 93.39% | 953.51 | 983.45 |
| Fold_1 | E0_M7_Global | H1_LE_24h | 99.20% | 946.54 | 948.13 |
| Fold_1 | E0_M7_Adaptive | All | 89.19% | 810.30 | 1143.94 |
| Fold_1 | E0_M7_Adaptive | LE_168h | 92.63% | 787.47 | 806.48 |
| Fold_1 | E0_M7_Adaptive | H1_LE_24h | 91.23% | 634.94 | 641.42 |
| Fold_1 | E1_Norm_Mondrian | All | 86.89% | 592.97 | 1098.86 |
| Fold_1 | E1_Norm_Mondrian | LE_168h | 91.87% | 463.22 | 476.12 |
| Fold_1 | E1_Norm_Mondrian | H1_LE_24h | 89.97% | 289.84 | 295.54 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | All | 86.84% | 458.92 | 1129.30 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | LE_168h | 94.29% | 347.76 | 359.64 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 93.89% | 194.53 | 198.13 |
| Fold_2 | E0_M7_Global | All | 92.12% | 1060.14 | 1208.11 |
| Fold_2 | E0_M7_Global | LE_168h | 93.71% | 1059.30 | 1091.29 |
| Fold_2 | E0_M7_Global | H1_LE_24h | 99.33% | 1054.29 | 1055.67 |
| Fold_2 | E0_M7_Adaptive | All | 92.06% | 1044.63 | 1202.32 |
| Fold_2 | E0_M7_Adaptive | LE_168h | 93.42% | 1018.04 | 1033.69 |
| Fold_2 | E0_M7_Adaptive | H1_LE_24h | 90.83% | 878.28 | 883.78 |
| Fold_2 | E1_Norm_Mondrian | All | 90.14% | 835.46 | 1145.96 |
| Fold_2 | E1_Norm_Mondrian | LE_168h | 93.02% | 651.14 | 660.60 |
| Fold_2 | E1_Norm_Mondrian | H1_LE_24h | 90.77% | 367.57 | 371.70 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | All | 90.38% | 651.42 | 1105.64 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | LE_168h | 95.37% | 488.20 | 496.92 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 94.61% | 250.17 | 252.77 |
| Fold_3 | E0_M7_Global | All | 92.84% | 1032.21 | 1166.55 |
| Fold_3 | E0_M7_Global | LE_168h | 94.42% | 1031.44 | 1054.29 |
| Fold_3 | E0_M7_Global | H1_LE_24h | 99.45% | 1026.47 | 1027.23 |
| Fold_3 | E0_M7_Adaptive | All | 92.11% | 964.26 | 1119.67 |
| Fold_3 | E0_M7_Adaptive | LE_168h | 93.57% | 948.65 | 961.71 |
| Fold_3 | E0_M7_Adaptive | H1_LE_24h | 91.05% | 830.25 | 835.55 |
| Fold_3 | E1_Norm_Mondrian | All | 91.21% | 684.74 | 1015.49 |
| Fold_3 | E1_Norm_Mondrian | LE_168h | 94.51% | 575.78 | 581.56 |
| Fold_3 | E1_Norm_Mondrian | H1_LE_24h | 92.05% | 338.78 | 341.97 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | All | 91.18% | 533.93 | 1002.91 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | LE_168h | 96.74% | 436.97 | 440.73 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 95.50% | 239.34 | 241.09 |
