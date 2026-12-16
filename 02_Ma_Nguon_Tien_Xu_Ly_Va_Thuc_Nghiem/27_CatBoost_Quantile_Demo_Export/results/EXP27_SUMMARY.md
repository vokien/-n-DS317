# Tong hop Thuc nghiem 27 - CatBoost Quantile (alpha=0.5, target=log1p)

Xac minh `eval_sha256`: **Khop 100%** voi chuan 17_C3_ETA_Refinement o tat ca cac cap `(fold, seed)` da thu thap.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 4.138 | 14.099 | 25.673 | 56.519 | 20.876 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 3.379 | 12.563 | 23.735 | 56.410 | 19.600 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| CatBoost|quantile_log | 3.295 | 13.309 | 25.210 | 55.955 | 20.272 |

## Tong hop Conformal M7+ (3-Seed Mean theo Fold - Split Eval)

| Fold | Bien phap | Strata | PICP (%) | MPIW (h) | Winkler (h) |
|---|---|---|---:|---:|---:|
| Fold_1 | E0_M7_Global | All | 91.14% | 954.64 | 1159.91 |
| Fold_1 | E0_M7_Global | LE_168h | 93.39% | 953.50 | 983.45 |
| Fold_1 | E0_M7_Global | H1_LE_24h | 99.20% | 946.54 | 948.14 |
| Fold_1 | E0_M7_Adaptive | All | 89.19% | 810.30 | 1143.31 |
| Fold_1 | E0_M7_Adaptive | LE_168h | 92.63% | 787.47 | 806.48 |
| Fold_1 | E0_M7_Adaptive | H1_LE_24h | 91.23% | 634.94 | 641.42 |
| Fold_1 | E1_Norm_Mondrian | All | 87.39% | 602.28 | 1070.58 |
| Fold_1 | E1_Norm_Mondrian | LE_168h | 91.88% | 464.25 | 477.14 |
| Fold_1 | E1_Norm_Mondrian | H1_LE_24h | 89.97% | 289.84 | 295.54 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | All | 87.43% | 466.19 | 1093.28 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | LE_168h | 94.31% | 348.47 | 360.25 |
| Fold_1 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 93.89% | 194.53 | 198.13 |
| Fold_2 | E0_M7_Global | All | 92.13% | 1056.88 | 1204.15 |
| Fold_2 | E0_M7_Global | LE_168h | 93.71% | 1056.04 | 1088.03 |
| Fold_2 | E0_M7_Global | H1_LE_24h | 99.33% | 1051.00 | 1052.38 |
| Fold_2 | E0_M7_Adaptive | All | 92.07% | 1042.47 | 1199.46 |
| Fold_2 | E0_M7_Adaptive | LE_168h | 93.43% | 1016.36 | 1032.01 |
| Fold_2 | E0_M7_Adaptive | H1_LE_24h | 90.84% | 878.17 | 883.68 |
| Fold_2 | E1_Norm_Mondrian | All | 90.30% | 824.65 | 1123.70 |
| Fold_2 | E1_Norm_Mondrian | LE_168h | 93.02% | 633.34 | 642.87 |
| Fold_2 | E1_Norm_Mondrian | H1_LE_24h | 90.80% | 349.83 | 353.95 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | All | 90.40% | 632.64 | 1083.43 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | LE_168h | 95.35% | 463.74 | 472.71 |
| Fold_2 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 94.62% | 232.42 | 235.01 |
| Fold_3 | E0_M7_Global | All | 92.82% | 1029.48 | 1164.89 |
| Fold_3 | E0_M7_Global | LE_168h | 94.42% | 1028.70 | 1051.55 |
| Fold_3 | E0_M7_Global | H1_LE_24h | 99.45% | 1023.74 | 1024.49 |
| Fold_3 | E0_M7_Adaptive | All | 92.09% | 960.12 | 1117.39 |
| Fold_3 | E0_M7_Adaptive | LE_168h | 93.57% | 945.13 | 958.19 |
| Fold_3 | E0_M7_Adaptive | H1_LE_24h | 91.05% | 829.52 | 834.82 |
| Fold_3 | E1_Norm_Mondrian | All | 90.74% | 633.20 | 999.21 |
| Fold_3 | E1_Norm_Mondrian | LE_168h | 94.49% | 530.07 | 535.98 |
| Fold_3 | E1_Norm_Mondrian | H1_LE_24h | 92.05% | 315.64 | 318.82 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | All | 90.64% | 493.52 | 1003.28 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | LE_168h | 96.66% | 400.04 | 404.04 |
| Fold_3 | E4_Asym_Norm_0.030_0.070 | H1_LE_24h | 95.51% | 223.26 | 224.99 |
