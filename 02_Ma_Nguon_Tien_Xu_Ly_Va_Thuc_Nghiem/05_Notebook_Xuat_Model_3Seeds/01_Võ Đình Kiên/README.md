# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Võ Đình Kiên

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU01` | CPU (3 GBDT) | `DS317_Export_CPU01_00_Baseline_B0_3Seeds.ipynb` | 00_Baseline/B0 | Không | `export_cpu01_00_baseline_b0_artifacts.zip` |
| `CPU02` | CPU (3 GBDT) | `DS317_Export_CPU02_M4_RTMA_32_3Seeds.ipynb` | M4_RTMA/RTMA_32 | Có (attach RTMA) | `export_cpu02_m4_rtma_32_artifacts.zip` |
| `CPU03` | CPU (3 GBDT) | `DS317_Export_CPU03_Combined_C1_M1_M2_M3_M7_3Seeds.ipynb` | Combined_Modules/C1_M1_M2_M3_M7 | Không | `export_cpu03_combined_c1_m1_m2_m3_m7_artifacts.zip` |
| `CPU04` | CPU (3 GBDT) | `DS317_Export_CPU04_Combined_C2_Plus_M4_M8_3Seeds.ipynb` | Combined_Modules/C2_Plus_M4_M8 | Có (attach RTMA) | `export_cpu04_combined_c2_plus_m4_m8_artifacts.zip` |
| `CPU05` | CPU (3 GBDT) | `DS317_Export_CPU05_Combined_C3_Full_Log1p_3Seeds.ipynb` | Combined_Modules/C3_Full_Log1p | Có (attach RTMA) | `export_cpu05_combined_c3_full_log1p_artifacts.zip` |
| `GPU01` | GPU T4 (4 DL) | `DS317_Export_GPU01_00_Baseline_And_M4_RTMA_3Seeds.ipynb` | 00_Baseline/B0, M4_RTMA/RTMA_32 | Có (attach RTMA) | `export_gpu01_00_baseline_and_m4_rtma_artifacts.zip` |
| `GPU02` | GPU T4 (4 DL) | `DS317_Export_GPU02_Combined_C2_C3_3Seeds.ipynb` | Combined_Modules/C2_Plus_M4_M8, Combined_Modules/C3_Full_Log1p | Có (attach RTMA) | `export_gpu02_combined_c2_c3_artifacts.zip` |
