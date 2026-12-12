# Phân tích 4 Tầng Thời gian trên Quý 4 (`Fold_3`, Seed 42) - Chuẩn Engine v2.1

- **Nguồn dữ liệu chuẩn:** [`time_group_4horizons_fold3_seed42.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/time_group_4horizons_fold3_seed42.csv) (`N = 3,482,238` tại `B0`, `3,477,993` tại `C3_Full_Log1p`).

## Đối sánh `B0 XGBoost` vs `C3_Full_Log1p XGBoost` trên Quý 4 (`Fold_3`, Seed 42)
| Tầng thời gian | Số dòng & Tỷ trọng (`C3`) | `B0 XGBoost` MAE | `C3_Full_Log1p XGBoost` MAE | $\Delta$ MAE | `Within_3h` (`B0 -> C3`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `H1_LE_24h` | 1,178,974 (33.90%) | 5.9386h | 3.9400h | **-1.9986h** | 41.08% -> **58.80%** |
| `H2_24_72h` | 957,922 (27.54%) | 21.2119h | 18.5968h | **-2.6151h** | 9.21% -> **11.44%** |
| `H3_72_168h` | 654,869 (18.83%) | 57.4930h | 54.3667h | **-3.1263h** | 3.07% -> **3.47%** |
| `H4_GT_168h` | 686,228 (19.73%) | 435.1540h | 435.2064h | **+0.0525h** | 0.37% -> **0.46%** |
| `LE_168h` | 2,791,765 (80.27%) | 23.2746h | 20.7978h | **-2.4769h** | 21.23% -> **29.57%** |
| `All` | 3,477,993 (100.00%) | 104.5779h | 102.5630h | **-2.0149h** | 17.11% -> **23.83%** |
