# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Huỳnh Chí Kiên

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU26` | CPU (3 GBDT) | `DS317_Export_CPU26_M5_ST2_mi12_log1p_3Seeds.ipynb` | M5_Selection/ST2_mi12_log1p | Không | `export_cpu26_m5_st2_mi12_log1p_artifacts.zip` |
| `CPU27` | CPU (3 GBDT) | `DS317_Export_CPU27_M2_V2_Solo_NoiSuy_3Seeds.ipynb` | M2_Impute/V2_Solo_NoiSuy | Không | `export_cpu27_m2_v2_solo_noisuy_artifacts.zip` |
| `CPU28` | CPU (3 GBDT) | `DS317_Export_CPU28_M2_V3_Solo_HinhHoc_3Seeds.ipynb` | M2_Impute/V3_Solo_HinhHoc | Không | `export_cpu28_m2_v3_solo_hinhhoc_artifacts.zip` |
| `CPU29` | CPU (3 GBDT) | `DS317_Export_CPU29_M2_V4_Full_Combined_3Seeds.ipynb` | M2_Impute/V4_Full_Combined | Không | `export_cpu29_m2_v4_full_combined_artifacts.zip` |
| `CPU30` | CPU (3 GBDT) | `DS317_Export_CPU30_M3_EXP1_G1_Berth_3Seeds.ipynb` | M3_Features/EXP1_G1_Berth | Không | `export_cpu30_m3_exp1_g1_berth_artifacts.zip` |
| `GPU11` | GPU T4 (4 DL) | `DS317_Export_GPU11_M2_V1_V2_V3_3Seeds.ipynb` | M2_Impute/V1_Solo_Goc, M2_Impute/V2_Solo_NoiSuy, M2_Impute/V3_Solo_HinhHoc | Không | `export_gpu11_m2_v1_v2_v3_artifacts.zip` |
| `GPU12` | GPU T4 (4 DL) | `DS317_Export_GPU12_M2_V4_And_M3_G1_G2_3Seeds.ipynb` | M2_Impute/V4_Full_Combined, M3_Features/EXP1_G1_Berth, M3_Features/EXP2_G2_Hydrodynamics | Không | `export_gpu12_m2_v4_and_m3_g1_g2_artifacts.zip` |
