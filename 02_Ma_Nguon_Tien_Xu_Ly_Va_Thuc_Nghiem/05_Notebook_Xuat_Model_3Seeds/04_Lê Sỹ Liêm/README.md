# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Lê Sỹ Liêm

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU16` | CPU (3 GBDT) | `DS317_Export_CPU16_M6_V3_a2.5_3Seeds.ipynb` | M6_AsymLoss/V3_a2.5 | Không | `export_cpu16_m6_v3_a2.5_artifacts.zip` |
| `CPU17` | CPU (3 GBDT) | `DS317_Export_CPU17_M1_m1_a_3Seeds.ipynb` | M1_Outlier/m1_a | Không | `export_cpu17_m1_m1_a_artifacts.zip` |
| `CPU18` | CPU (3 GBDT) | `DS317_Export_CPU18_M1_m1_b_3Seeds.ipynb` | M1_Outlier/m1_b | Không | `export_cpu18_m1_m1_b_artifacts.zip` |
| `CPU19` | CPU (3 GBDT) | `DS317_Export_CPU19_M2_V0_Baseline_3Seeds.ipynb` | M2_Impute/V0_Baseline | Không | `export_cpu19_m2_v0_baseline_artifacts.zip` |
| `CPU20` | CPU (3 GBDT) | `DS317_Export_CPU20_M2_V1_Solo_Goc_3Seeds.ipynb` | M2_Impute/V1_Solo_Goc | Không | `export_cpu20_m2_v1_solo_goc_artifacts.zip` |
| `GPU07` | GPU T4 (4 DL) | `DS317_Export_GPU07_M8_EXP3_EXP4_3Seeds.ipynb` | M8_Enrichment/EXP3_TH2_Full, M8_Enrichment/EXP4_CleanTrain | Không | `export_gpu07_m8_exp3_exp4_artifacts.zip` |
| `GPU08` | GPU T4 (4 DL) | `DS317_Export_GPU08_M1_m1a_m1b_And_M2_V0_3Seeds.ipynb` | M1_Outlier/m1_a, M1_Outlier/m1_b, M2_Impute/V0_Baseline | Không | `export_gpu08_m1_m1a_m1b_and_m2_v0_artifacts.zip` |
