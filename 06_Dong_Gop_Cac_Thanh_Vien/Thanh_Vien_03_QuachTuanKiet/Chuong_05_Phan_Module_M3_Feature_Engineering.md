# BÁO CÁO ĐÓNG GÓP HỌC THUẬT CHƯƠNG 5: MODULE M3 - KỸ THUẬT TẠO ĐẶC TRƯNG MỚI (CHUẨN 3 SEEDS)

- **Thành viên thực hiện:** Quách Tuấn Kiệt (MSSV: `24520911`)
- **Notebook nguồn:** [`DS317_Thuc_Nghiem_M3_Tao_Dac_Trung_3Seeds.ipynb`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M3_Tao_Dac_Trung_3Seeds.ipynb) (`CPU30-35`, `GPU12-14`)
- **Nguồn số liệu chuẩn 3 seeds (`42, 100, 999`):** [`m3_v2_master_summary_mean_std.csv`](../../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M3_Tao_Dac_Trung/results/m3_v2_master_summary_mean_std.csv) + [`wilcoxon_summary_9runs_35variants.csv`](../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv) + [`shap_3m/`](../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/shap_feature_ranking_all12_2models.csv).

---

## 5.3.1. Kết quả Thực nghiệm Cô lập Module M3 (Mean ± Std, 3 Seeds × 3 Folds)

So với **Baseline `B0`** (`CatBoost MAE_All = 109.2108 ± 3.7896h`, `LE_168h = 24.4361h`):
- **`EXP1_G1_Berth` (`CatBoost`):** Đạt `MAE_All` tốt nhất toàn Module M3 là **`106.2916 ± 3.6147h`** (`-2.9192h`), `R2_All = 0.0623`, `LE_168h MAE = 23.4310h` (`LE_168h R2 = 0.1303`).
- **`EXP6_ALL_Combined` (`XGBoost`):** Dẫn đầu tầng điều phối `LE_168h` của M3 với **`23.2350 ± 0.0970h`** (`R2 = 0.1115`), thắng **`9/9`** lượt kiểm định Wilcoxon theo chuyến so với `B0`.

| Biến thể (Số feats) | Mô hình | MAE `All` (h) | $R^2$ `All` | AsymCost (w=2.5) | `LE_168h` MAE (h) | `LE_168h` $R^2$ | Within 3h (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `EXP1_G1_Berth` (27) | CatBoost | 106.2916 ± 3.6147 | 0.0623 | 169,735.27 | 23.4310 ± 0.2873 | 0.1303 | 14.90% |
| `EXP1_G1_Berth` (27) | XGBoost | 106.4830 ± 3.1498 | 0.0566 | 170,607.22 | 23.4228 ± 0.2197 | 0.0871 | 17.11% |
| `EXP1_G1_Berth` (27) | LightGBM | 106.8366 ± 3.6707 | 0.0537 | 171,186.04 | 23.5451 ± 0.2634 | 0.0846 | 16.27% |
| `EXP1_G1_Berth` (27) | ST-GNN | 107.7222 ± 3.2931 | 0.0498 | 171,820.95 | 24.1510 ± 0.4325 | 0.0514 | 15.75% |
| `EXP1_G1_Berth` (27) | Bi-LSTM | 107.8291 ± 3.7411 | 0.0354 | 174,755.93 | 23.3872 ± 0.3440 | 0.0700 | 16.65% |
| `EXP1_G1_Berth` (27) | PatchTST | 109.1063 ± 3.4144 | 0.0207 | 177,571.15 | 23.6358 ± 0.3531 | 0.0565 | 17.12% |
| `EXP1_G1_Berth` (27) | TFT | 109.2498 ± 4.1372 | 0.0163 | 178,487.50 | 23.4088 ± 0.5400 | 0.0861 | 15.24% |
| `EXP2_G2_Hydrodynamics` (25) | LightGBM | 109.3491 ± 3.9737 | 0.0215 | 177,132.29 | 24.4331 ± 0.3043 | 0.0051 | 15.50% |
| `EXP2_G2_Hydrodynamics` (25) | XGBoost | 109.3828 ± 3.6492 | 0.0204 | 177,354.70 | 24.2293 ± 0.1709 | 0.0328 | 15.94% |
| `EXP2_G2_Hydrodynamics` (25) | CatBoost | 109.5157 ± 3.8547 | 0.0232 | 176,936.94 | 24.5842 ± 0.2788 | 0.0476 | 13.83% |
| `EXP2_G2_Hydrodynamics` (25) | Bi-LSTM | 109.8843 ± 3.6381 | 0.0118 | 178,781.55 | 24.3770 ± 0.4607 | -0.0694 | 18.36% |
| `EXP2_G2_Hydrodynamics` (25) | PatchTST | 110.8252 ± 3.8576 | 0.0001 | 181,113.44 | 24.5435 ± 0.2088 | -0.0439 | 16.67% |
| `EXP2_G2_Hydrodynamics` (25) | ST-GNN | 111.0752 ± 3.3181 | 0.0100 | 179,015.14 | 25.3009 ± 0.6432 | -0.0784 | 14.88% |
| `EXP2_G2_Hydrodynamics` (25) | TFT | 111.2298 ± 3.0398 | -0.0038 | 181,846.54 | 24.4059 ± 0.7156 | -0.0213 | 15.55% |
| `EXP3_G3_NonlinearETA` (23) | XGBoost | 107.4658 ± 3.5571 | 0.0445 | 172,932.76 | 23.5618 ± 0.4170 | 0.0793 | 17.08% |
| `EXP3_G3_NonlinearETA` (23) | CatBoost | 107.5020 ± 3.8786 | 0.0492 | 172,174.95 | 23.8953 ± 0.2542 | 0.0899 | 14.84% |
| `EXP3_G3_NonlinearETA` (23) | LightGBM | 107.6394 ± 3.6559 | 0.0426 | 173,243.73 | 23.7232 ± 0.2887 | 0.0607 | 16.94% |
| `EXP3_G3_NonlinearETA` (23) | Bi-LSTM | 109.0250 ± 3.7325 | 0.0185 | 177,841.83 | 23.6231 ± 0.6853 | 0.0102 | 20.22% |
| `EXP3_G3_NonlinearETA` (23) | ST-GNN | 109.0965 ± 2.8626 | 0.0325 | 174,850.46 | 24.7709 ± 1.0643 | -0.0272 | 17.36% |
| `EXP3_G3_NonlinearETA` (23) | TFT | 109.9619 ± 3.3440 | 0.0156 | 178,212.17 | 24.2480 ± 0.6803 | -0.0348 | 18.02% |
| `EXP3_G3_NonlinearETA` (23) | PatchTST | 111.5302 ± 3.6588 | -0.0037 | 181,924.35 | 24.9139 ± 0.5341 | -0.0433 | 14.48% |
| `EXP4_G4_Differentials` (23) | CatBoost | 107.4154 ± 3.5743 | 0.0492 | 172,093.56 | 23.7150 ± 0.1412 | 0.1148 | 14.33% |
| `EXP4_G4_Differentials` (23) | XGBoost | 107.4210 ± 3.2513 | 0.0447 | 172,857.57 | 23.5616 ± 0.2859 | 0.0860 | 16.48% |
| `EXP4_G4_Differentials` (23) | LightGBM | 107.5090 ± 3.5518 | 0.0427 | 173,219.87 | 23.6624 ± 0.2585 | 0.0743 | 16.20% |
| `EXP4_G4_Differentials` (23) | Bi-LSTM | 108.3445 ± 3.9190 | 0.0289 | 175,888.29 | 23.5366 ± 0.5216 | 0.0278 | 18.12% |
| `EXP4_G4_Differentials` (23) | ST-GNN | 108.4003 ± 3.3511 | 0.0410 | 173,283.96 | 24.4457 ± 0.4507 | 0.0270 | 13.69% |
| `EXP4_G4_Differentials` (23) | TFT | 109.4870 ± 3.3123 | 0.0216 | 177,115.87 | 24.2902 ± 0.4110 | -0.0057 | 14.63% |
| `EXP4_G4_Differentials` (23) | PatchTST | 109.7778 ± 3.1361 | 0.0142 | 178,501.50 | 24.4413 ± 0.9095 | -0.0330 | 16.18% |
| `EXP5_G5_RollingStats` (22) | LightGBM | 109.3101 ± 3.4979 | 0.0206 | 177,339.17 | 24.3462 ± 0.3770 | 0.0184 | 15.75% |
| `EXP5_G5_RollingStats` (22) | XGBoost | 109.3605 ± 3.2843 | 0.0218 | 177,098.52 | 24.2481 ± 0.2981 | 0.0414 | 16.04% |
| `EXP5_G5_RollingStats` (22) | CatBoost | 109.4266 ± 4.0042 | 0.0246 | 176,697.32 | 24.5076 ± 0.3387 | 0.0617 | 14.05% |
| `EXP5_G5_RollingStats` (22) | ST-GNN | 109.7658 ± 2.7867 | 0.0254 | 175,844.67 | 25.0075 ± 0.2254 | -0.0831 | 15.17% |
| `EXP5_G5_RollingStats` (22) | Bi-LSTM | 110.4915 ± 2.9548 | 0.0019 | 180,795.06 | 24.2364 ± 0.5018 | 0.0100 | 15.82% |
| `EXP5_G5_RollingStats` (22) | TFT | 110.6368 ± 3.4881 | 0.0137 | 178,595.19 | 24.9273 ± 1.0833 | -0.0291 | 14.02% |
| `EXP5_G5_RollingStats` (22) | PatchTST | 110.7962 ± 3.2815 | 0.0030 | 180,569.02 | 24.5913 ± 0.6465 | -0.0384 | 17.48% |
| `EXP6_ALL_Combined` (40) | CatBoost | 106.4888 ± 3.5587 | 0.0604 | 170,122.84 | 23.5415 ± 0.2169 | 0.1216 | 14.57% |
| `EXP6_ALL_Combined` (40) | XGBoost | 106.5286 ± 3.1651 | 0.0543 | 171,099.24 | 23.2350 ± 0.0970 | 0.1115 | 17.09% |
| `EXP6_ALL_Combined` (40) | LightGBM | 106.6973 ± 3.6629 | 0.0543 | 171,058.89 | 23.4562 ± 0.2502 | 0.0869 | 17.10% |
| `EXP6_ALL_Combined` (40) | ST-GNN | 108.1443 ± 3.3214 | 0.0416 | 173,420.54 | 24.0963 ± 0.3885 | 0.0339 | 17.10% |
| `EXP6_ALL_Combined` (40) | Bi-LSTM | 108.2770 ± 3.4853 | 0.0282 | 176,072.61 | 23.4282 ± 0.4205 | 0.0428 | 19.75% |
| `EXP6_ALL_Combined` (40) | TFT | 109.0646 ± 3.8636 | 0.0238 | 176,809.82 | 24.1126 ± 0.9293 | -0.0194 | 19.43% |
| `EXP6_ALL_Combined` (40) | PatchTST | 109.4897 ± 2.8833 | 0.0223 | 177,030.83 | 24.4085 ± 0.4187 | -0.0277 | 15.19% |
