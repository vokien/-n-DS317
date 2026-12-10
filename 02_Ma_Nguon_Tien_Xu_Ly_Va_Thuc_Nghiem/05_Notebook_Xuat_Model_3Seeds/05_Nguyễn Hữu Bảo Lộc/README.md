# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Nguyễn Hữu Bảo Lộc

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU21` | CPU (3 GBDT) | `DS317_Export_CPU21_M5_T1_all20_log1p_3Seeds.ipynb` | M5_Selection/T1_all20_log1p | Không | `export_cpu21_m5_t1_all20_log1p_artifacts.zip` |
| `CPU22` | CPU (3 GBDT) | `DS317_Export_CPU22_M5_T1_all20_log1p_smear_3Seeds.ipynb` | M5_Selection/T1_all20_log1p_smear | Không | `export_cpu22_m5_t1_all20_log1p_smear_artifacts.zip` |
| `CPU23` | CPU (3 GBDT) | `DS317_Export_CPU23_M5_S1_mi16_raw_3Seeds.ipynb` | M5_Selection/S1_mi16_raw | Không | `export_cpu23_m5_s1_mi16_raw_artifacts.zip` |
| `CPU24` | CPU (3 GBDT) | `DS317_Export_CPU24_M5_S2_mi12_raw_3Seeds.ipynb` | M5_Selection/S2_mi12_raw | Không | `export_cpu24_m5_s2_mi12_raw_artifacts.zip` |
| `CPU25` | CPU (3 GBDT) | `DS317_Export_CPU25_M5_ST1_mi16_log1p_3Seeds.ipynb` | M5_Selection/ST1_mi16_log1p | Không | `export_cpu25_m5_st1_mi16_log1p_artifacts.zip` |
| `GPU09` | GPU T4 (4 DL) | `DS317_Export_GPU09_M5_T1_T1smear_S1_3Seeds.ipynb` | M5_Selection/T1_all20_log1p, M5_Selection/T1_all20_log1p_smear, M5_Selection/S1_mi16_raw | Không | `export_gpu09_m5_t1_t1smear_s1_artifacts.zip` |
| `GPU10` | GPU T4 (4 DL) | `DS317_Export_GPU10_M5_S2_ST1_ST2_3Seeds.ipynb` | M5_Selection/S2_mi12_raw, M5_Selection/ST1_mi16_log1p, M5_Selection/ST2_mi12_log1p | Không | `export_gpu10_m5_s2_st1_st2_artifacts.zip` |
