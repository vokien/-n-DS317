# Bảng Phân Công 49 Notebook Xuất Model, Parameters & Detailed Predictions (Engine v2.1 - 3 Seeds)

- **Tổng cộng:** **49 notebook** = **35 notebook CPU** (`LightGBM`, `XGBoost`, `CatBoost`) + **14 notebook GPU** (`Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`), phủ **100% toàn bộ 35 biến thể độc lập** của 11 notebook gốc Engine v2.1 trên `SEEDS = [42, 100, 999]` × `3 Folds (Q2, Q3, Q4)`.
- **Chia đều 7 thành viên:** Mỗi thành viên nhận đúng **5 notebook CPU + 2 notebook GPU**.
- **Cam kết Parity 100%:** Toàn bộ logic tiền xử lý, `RECOVER_Q1_RAW_NANS = True`, tách 80/10/10 `Fit/Val_ES/Val_Cal`, RNG cục bộ theo `SEED`, M1–M8, Duan smearing 50/50, M6 custom loss + early stopping, M7 Global & Adaptive đều giữ nguyên 100% từ Engine v2.1 gốc (`ds317-ket-hop-cac-module-3seeds.ipynb`).
- **Đầu ra của mỗi notebook (KHÔNG xuất lại các file `.csv` đã có):**
  1. `saved_models/seed_<S>/`: trọng số nhị phân (`.txt`, `.json`, `.cbm`, `.pt`).
  2. `parameters/seed_<S>/`: metadata JSON (`feature_cols`, `target_mode`, `smearing_factor`, `init_score_base`, `conformal_q90`, `dl_scaler`, `hyperparameters`, `sanity_metrics`) + `preprocessors.joblib` (fitted `m2`, `m5`, `m8`).
  3. `detailed_predictions/seed_<S>/`: `<slug>_<fold>_<model>.parquet` (`row_id, y_true, y_pred, lower, upper`, nén `zstd`) + `eval_meta_<slug>_<fold>.parquet` (`row_id, mmsi, trip_id, base_date_time, Dist_To_Berth_NM, sog, Is_Tanker, Target_Hours`).
  4. `export_manifest.json`: bảng kiểm kê SHA-256 & kích thước từng file.

> **Lưu ý kỹ thuật nhỏ về Parity CPU vs GPU cho XGBoost/CatBoost:** Các notebook `CPU*` chạy với `Accelerator = None` (`HAS_CUDA = False`), nên `LightGBM` khớp bit-for-bit 100%, `XGBoost` chạy `hist/cpu` (sai khác dấu phẩy động cực nhỏ so với `hist/cuda`), còn `CatBoost` với hàm `RMSE` chạy `task_type=CPU` (`border_count=254` thay vì `128` trên GPU — riêng `M6` custom Expectile thì cả bản gốc lẫn bản CPU đều chạy `task_type=CPU` nên khớp 100%). Mỗi file `*_meta.json` đều ghi sẵn `sanity_metrics` (`All_MAE_hours`, `LE168_MAE_hours`, `LE168_PICP_90_pct`) để đối chiếu tự động với bảng CSV 3-seed đã có.

## Bảng phân công chi tiết 49 Notebook

| STT | Thành viên | Mã NB | Loại máy | Tên tệp Notebook | Biến thể | Cần RTMA? |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| 1 | Võ Đình Kiên | `CPU01` | CPU (3 GBDT) | `01_Võ Đình Kiên/DS317_Export_CPU01_00_Baseline_B0_3Seeds.ipynb` | 00_Baseline/B0 | Không |
| 2 | Võ Đình Kiên | `CPU02` | CPU (3 GBDT) | `01_Võ Đình Kiên/DS317_Export_CPU02_M4_RTMA_32_3Seeds.ipynb` | M4_RTMA/RTMA_32 | Có (attach RTMA) |
| 3 | Võ Đình Kiên | `CPU03` | CPU (3 GBDT) | `01_Võ Đình Kiên/DS317_Export_CPU03_Combined_C1_M1_M2_M3_M7_3Seeds.ipynb` | Combined_Modules/C1_M1_M2_M3_M7 | Không |
| 4 | Võ Đình Kiên | `CPU04` | CPU (3 GBDT) | `01_Võ Đình Kiên/DS317_Export_CPU04_Combined_C2_Plus_M4_M8_3Seeds.ipynb` | Combined_Modules/C2_Plus_M4_M8 | Có (attach RTMA) |
| 5 | Võ Đình Kiên | `CPU05` | CPU (3 GBDT) | `01_Võ Đình Kiên/DS317_Export_CPU05_Combined_C3_Full_Log1p_3Seeds.ipynb` | Combined_Modules/C3_Full_Log1p | Có (attach RTMA) |
| 6 | Võ Đình Kiên | `GPU01` | GPU T4 (4 DL) | `01_Võ Đình Kiên/DS317_Export_GPU01_00_Baseline_And_M4_RTMA_3Seeds.ipynb` | 00_Baseline/B0, M4_RTMA/RTMA_32 | Có (attach RTMA) |
| 7 | Võ Đình Kiên | `GPU02` | GPU T4 (4 DL) | `01_Võ Đình Kiên/DS317_Export_GPU02_Combined_C2_C3_3Seeds.ipynb` | Combined_Modules/C2_Plus_M4_M8, Combined_Modules/C3_Full_Log1p | Có (attach RTMA) |
| 8 | Đỗ Văn Lộc | `CPU06` | CPU (3 GBDT) | `02_Đỗ Văn Lộc/DS317_Export_CPU06_M8_EXP1_TH2a_C8_3Seeds.ipynb` | M8_Enrichment/EXP1_TH2a_C8 | Không |
| 9 | Đỗ Văn Lộc | `CPU07` | CPU (3 GBDT) | `02_Đỗ Văn Lộc/DS317_Export_CPU07_M8_EXP2_TH2b_C10_3Seeds.ipynb` | M8_Enrichment/EXP2_TH2b_C10 | Không |
| 10 | Đỗ Văn Lộc | `CPU08` | CPU (3 GBDT) | `02_Đỗ Văn Lộc/DS317_Export_CPU08_M8_EXP3_TH2_Full_3Seeds.ipynb` | M8_Enrichment/EXP3_TH2_Full | Không |
| 11 | Đỗ Văn Lộc | `CPU09` | CPU (3 GBDT) | `02_Đỗ Văn Lộc/DS317_Export_CPU09_M8_EXP4_CleanTrain_3Seeds.ipynb` | M8_Enrichment/EXP4_CleanTrain | Không |
| 12 | Đỗ Văn Lộc | `CPU10` | CPU (3 GBDT) | `02_Đỗ Văn Lộc/DS317_Export_CPU10_M7_Intervals_M7_Multi_3Seeds.ipynb` | M7_Intervals/M7_Multi | Không |
| 13 | Đỗ Văn Lộc | `GPU03` | GPU T4 (4 DL) | `02_Đỗ Văn Lộc/DS317_Export_GPU03_Combined_C1_And_M7_3Seeds.ipynb` | Combined_Modules/C1_M1_M2_M3_M7, M7_Intervals/M7_Multi | Không |
| 14 | Đỗ Văn Lộc | `GPU04` | GPU T4 (4 DL) | `02_Đỗ Văn Lộc/DS317_Export_GPU04_M8_EXP1_EXP2_3Seeds.ipynb` | M8_Enrichment/EXP1_TH2a_C8, M8_Enrichment/EXP2_TH2b_C10 | Không |
| 15 | Trần Hồng Lĩnh | `CPU11` | CPU (3 GBDT) | `03_Trần Hồng Lĩnh/DS317_Export_CPU11_M6_V0c_a0.0_3Seeds.ipynb` | M6_AsymLoss/V0c_a0.0 | Không |
| 16 | Trần Hồng Lĩnh | `CPU12` | CPU (3 GBDT) | `03_Trần Hồng Lĩnh/DS317_Export_CPU12_M6_A0.5_a0.5_3Seeds.ipynb` | M6_AsymLoss/A0.5_a0.5 | Không |
| 17 | Trần Hồng Lĩnh | `CPU13` | CPU (3 GBDT) | `03_Trần Hồng Lĩnh/DS317_Export_CPU13_M6_V1_a1.0_3Seeds.ipynb` | M6_AsymLoss/V1_a1.0 | Không |
| 18 | Trần Hồng Lĩnh | `CPU14` | CPU (3 GBDT) | `03_Trần Hồng Lĩnh/DS317_Export_CPU14_M6_V2_a1.5_3Seeds.ipynb` | M6_AsymLoss/V2_a1.5 | Không |
| 19 | Trần Hồng Lĩnh | `CPU15` | CPU (3 GBDT) | `03_Trần Hồng Lĩnh/DS317_Export_CPU15_M6_A2.0_a2.0_3Seeds.ipynb` | M6_AsymLoss/A2.0_a2.0 | Không |
| 20 | Trần Hồng Lĩnh | `GPU05` | GPU T4 (4 DL) | `03_Trần Hồng Lĩnh/DS317_Export_GPU05_M6_V0c_A05_V1_3Seeds.ipynb` | M6_AsymLoss/V0c_a0.0, M6_AsymLoss/A0.5_a0.5, M6_AsymLoss/V1_a1.0 | Không |
| 21 | Trần Hồng Lĩnh | `GPU06` | GPU T4 (4 DL) | `03_Trần Hồng Lĩnh/DS317_Export_GPU06_M6_V2_A20_V3_3Seeds.ipynb` | M6_AsymLoss/V2_a1.5, M6_AsymLoss/A2.0_a2.0, M6_AsymLoss/V3_a2.5 | Không |
| 22 | Lê Sỹ Liêm | `CPU16` | CPU (3 GBDT) | `04_Lê Sỹ Liêm/DS317_Export_CPU16_M6_V3_a2.5_3Seeds.ipynb` | M6_AsymLoss/V3_a2.5 | Không |
| 23 | Lê Sỹ Liêm | `CPU17` | CPU (3 GBDT) | `04_Lê Sỹ Liêm/DS317_Export_CPU17_M1_m1_a_3Seeds.ipynb` | M1_Outlier/m1_a | Không |
| 24 | Lê Sỹ Liêm | `CPU18` | CPU (3 GBDT) | `04_Lê Sỹ Liêm/DS317_Export_CPU18_M1_m1_b_3Seeds.ipynb` | M1_Outlier/m1_b | Không |
| 25 | Lê Sỹ Liêm | `CPU19` | CPU (3 GBDT) | `04_Lê Sỹ Liêm/DS317_Export_CPU19_M2_V0_Baseline_3Seeds.ipynb` | M2_Impute/V0_Baseline | Không |
| 26 | Lê Sỹ Liêm | `CPU20` | CPU (3 GBDT) | `04_Lê Sỹ Liêm/DS317_Export_CPU20_M2_V1_Solo_Goc_3Seeds.ipynb` | M2_Impute/V1_Solo_Goc | Không |
| 27 | Lê Sỹ Liêm | `GPU07` | GPU T4 (4 DL) | `04_Lê Sỹ Liêm/DS317_Export_GPU07_M8_EXP3_EXP4_3Seeds.ipynb` | M8_Enrichment/EXP3_TH2_Full, M8_Enrichment/EXP4_CleanTrain | Không |
| 28 | Lê Sỹ Liêm | `GPU08` | GPU T4 (4 DL) | `04_Lê Sỹ Liêm/DS317_Export_GPU08_M1_m1a_m1b_And_M2_V0_3Seeds.ipynb` | M1_Outlier/m1_a, M1_Outlier/m1_b, M2_Impute/V0_Baseline | Không |
| 29 | Nguyễn Hữu Bảo Lộc | `CPU21` | CPU (3 GBDT) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_CPU21_M5_T1_all20_log1p_3Seeds.ipynb` | M5_Selection/T1_all20_log1p | Không |
| 30 | Nguyễn Hữu Bảo Lộc | `CPU22` | CPU (3 GBDT) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_CPU22_M5_T1_all20_log1p_smear_3Seeds.ipynb` | M5_Selection/T1_all20_log1p_smear | Không |
| 31 | Nguyễn Hữu Bảo Lộc | `CPU23` | CPU (3 GBDT) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_CPU23_M5_S1_mi16_raw_3Seeds.ipynb` | M5_Selection/S1_mi16_raw | Không |
| 32 | Nguyễn Hữu Bảo Lộc | `CPU24` | CPU (3 GBDT) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_CPU24_M5_S2_mi12_raw_3Seeds.ipynb` | M5_Selection/S2_mi12_raw | Không |
| 33 | Nguyễn Hữu Bảo Lộc | `CPU25` | CPU (3 GBDT) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_CPU25_M5_ST1_mi16_log1p_3Seeds.ipynb` | M5_Selection/ST1_mi16_log1p | Không |
| 34 | Nguyễn Hữu Bảo Lộc | `GPU09` | GPU T4 (4 DL) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_GPU09_M5_T1_T1smear_S1_3Seeds.ipynb` | M5_Selection/T1_all20_log1p, M5_Selection/T1_all20_log1p_smear, M5_Selection/S1_mi16_raw | Không |
| 35 | Nguyễn Hữu Bảo Lộc | `GPU10` | GPU T4 (4 DL) | `05_Nguyễn Hữu Bảo Lộc/DS317_Export_GPU10_M5_S2_ST1_ST2_3Seeds.ipynb` | M5_Selection/S2_mi12_raw, M5_Selection/ST1_mi16_log1p, M5_Selection/ST2_mi12_log1p | Không |
| 36 | Huỳnh Chí Kiên | `CPU26` | CPU (3 GBDT) | `06_Huỳnh Chí Kiên/DS317_Export_CPU26_M5_ST2_mi12_log1p_3Seeds.ipynb` | M5_Selection/ST2_mi12_log1p | Không |
| 37 | Huỳnh Chí Kiên | `CPU27` | CPU (3 GBDT) | `06_Huỳnh Chí Kiên/DS317_Export_CPU27_M2_V2_Solo_NoiSuy_3Seeds.ipynb` | M2_Impute/V2_Solo_NoiSuy | Không |
| 38 | Huỳnh Chí Kiên | `CPU28` | CPU (3 GBDT) | `06_Huỳnh Chí Kiên/DS317_Export_CPU28_M2_V3_Solo_HinhHoc_3Seeds.ipynb` | M2_Impute/V3_Solo_HinhHoc | Không |
| 39 | Huỳnh Chí Kiên | `CPU29` | CPU (3 GBDT) | `06_Huỳnh Chí Kiên/DS317_Export_CPU29_M2_V4_Full_Combined_3Seeds.ipynb` | M2_Impute/V4_Full_Combined | Không |
| 40 | Huỳnh Chí Kiên | `CPU30` | CPU (3 GBDT) | `06_Huỳnh Chí Kiên/DS317_Export_CPU30_M3_EXP1_G1_Berth_3Seeds.ipynb` | M3_Features/EXP1_G1_Berth | Không |
| 41 | Huỳnh Chí Kiên | `GPU11` | GPU T4 (4 DL) | `06_Huỳnh Chí Kiên/DS317_Export_GPU11_M2_V1_V2_V3_3Seeds.ipynb` | M2_Impute/V1_Solo_Goc, M2_Impute/V2_Solo_NoiSuy, M2_Impute/V3_Solo_HinhHoc | Không |
| 42 | Huỳnh Chí Kiên | `GPU12` | GPU T4 (4 DL) | `06_Huỳnh Chí Kiên/DS317_Export_GPU12_M2_V4_And_M3_G1_G2_3Seeds.ipynb` | M2_Impute/V4_Full_Combined, M3_Features/EXP1_G1_Berth, M3_Features/EXP2_G2_Hydrodynamics | Không |
| 43 | Quách Tuấn Kiệt | `CPU31` | CPU (3 GBDT) | `07_Quách Tuấn Kiệt/DS317_Export_CPU31_M3_EXP2_G2_Hydrodynamics_3Seeds.ipynb` | M3_Features/EXP2_G2_Hydrodynamics | Không |
| 44 | Quách Tuấn Kiệt | `CPU32` | CPU (3 GBDT) | `07_Quách Tuấn Kiệt/DS317_Export_CPU32_M3_EXP3_G3_NonlinearETA_3Seeds.ipynb` | M3_Features/EXP3_G3_NonlinearETA | Không |
| 45 | Quách Tuấn Kiệt | `CPU33` | CPU (3 GBDT) | `07_Quách Tuấn Kiệt/DS317_Export_CPU33_M3_EXP4_G4_Differentials_3Seeds.ipynb` | M3_Features/EXP4_G4_Differentials | Không |
| 46 | Quách Tuấn Kiệt | `CPU34` | CPU (3 GBDT) | `07_Quách Tuấn Kiệt/DS317_Export_CPU34_M3_EXP5_G5_RollingStats_3Seeds.ipynb` | M3_Features/EXP5_G5_RollingStats | Không |
| 47 | Quách Tuấn Kiệt | `CPU35` | CPU (3 GBDT) | `07_Quách Tuấn Kiệt/DS317_Export_CPU35_M3_EXP6_ALL_Combined_3Seeds.ipynb` | M3_Features/EXP6_ALL_Combined | Không |
| 48 | Quách Tuấn Kiệt | `GPU13` | GPU T4 (4 DL) | `07_Quách Tuấn Kiệt/DS317_Export_GPU13_M3_G3_G4_3Seeds.ipynb` | M3_Features/EXP3_G3_NonlinearETA, M3_Features/EXP4_G4_Differentials | Không |
| 49 | Quách Tuấn Kiệt | `GPU14` | GPU T4 (4 DL) | `07_Quách Tuấn Kiệt/DS317_Export_GPU14_M3_G5_ALL_3Seeds.ipynb` | M3_Features/EXP5_G5_RollingStats, M3_Features/EXP6_ALL_Combined | Không |
