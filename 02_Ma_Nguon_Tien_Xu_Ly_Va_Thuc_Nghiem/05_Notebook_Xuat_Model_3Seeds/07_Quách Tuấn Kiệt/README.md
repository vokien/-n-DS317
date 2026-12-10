# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Quách Tuấn Kiệt

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU31` | CPU (3 GBDT) | `DS317_Export_CPU31_M3_EXP2_G2_Hydrodynamics_3Seeds.ipynb` | M3_Features/EXP2_G2_Hydrodynamics | Không | `export_cpu31_m3_exp2_g2_hydrodynamics_artifacts.zip` |
| `CPU32` | CPU (3 GBDT) | `DS317_Export_CPU32_M3_EXP3_G3_NonlinearETA_3Seeds.ipynb` | M3_Features/EXP3_G3_NonlinearETA | Không | `export_cpu32_m3_exp3_g3_nonlineareta_artifacts.zip` |
| `CPU33` | CPU (3 GBDT) | `DS317_Export_CPU33_M3_EXP4_G4_Differentials_3Seeds.ipynb` | M3_Features/EXP4_G4_Differentials | Không | `export_cpu33_m3_exp4_g4_differentials_artifacts.zip` |
| `CPU34` | CPU (3 GBDT) | `DS317_Export_CPU34_M3_EXP5_G5_RollingStats_3Seeds.ipynb` | M3_Features/EXP5_G5_RollingStats | Không | `export_cpu34_m3_exp5_g5_rollingstats_artifacts.zip` |
| `CPU35` | CPU (3 GBDT) | `DS317_Export_CPU35_M3_EXP6_ALL_Combined_3Seeds.ipynb` | M3_Features/EXP6_ALL_Combined | Không | `export_cpu35_m3_exp6_all_combined_artifacts.zip` |
| `GPU13` | GPU T4 (4 DL) | `DS317_Export_GPU13_M3_G3_G4_3Seeds.ipynb` | M3_Features/EXP3_G3_NonlinearETA, M3_Features/EXP4_G4_Differentials | Không | `export_gpu13_m3_g3_g4_artifacts.zip` |
| `GPU14` | GPU T4 (4 DL) | `DS317_Export_GPU14_M3_G5_ALL_3Seeds.ipynb` | M3_Features/EXP5_G5_RollingStats, M3_Features/EXP6_ALL_Combined | Không | `export_gpu14_m3_g5_all_artifacts.zip` |
