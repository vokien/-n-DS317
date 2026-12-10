# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Đỗ Văn Lộc

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU06` | CPU (3 GBDT) | `DS317_Export_CPU06_M8_EXP1_TH2a_C8_3Seeds.ipynb` | M8_Enrichment/EXP1_TH2a_C8 | Không | `export_cpu06_m8_exp1_th2a_c8_artifacts.zip` |
| `CPU07` | CPU (3 GBDT) | `DS317_Export_CPU07_M8_EXP2_TH2b_C10_3Seeds.ipynb` | M8_Enrichment/EXP2_TH2b_C10 | Không | `export_cpu07_m8_exp2_th2b_c10_artifacts.zip` |
| `CPU08` | CPU (3 GBDT) | `DS317_Export_CPU08_M8_EXP3_TH2_Full_3Seeds.ipynb` | M8_Enrichment/EXP3_TH2_Full | Không | `export_cpu08_m8_exp3_th2_full_artifacts.zip` |
| `CPU09` | CPU (3 GBDT) | `DS317_Export_CPU09_M8_EXP4_CleanTrain_3Seeds.ipynb` | M8_Enrichment/EXP4_CleanTrain | Không | `export_cpu09_m8_exp4_cleantrain_artifacts.zip` |
| `CPU10` | CPU (3 GBDT) | `DS317_Export_CPU10_M7_Intervals_M7_Multi_3Seeds.ipynb` | M7_Intervals/M7_Multi | Không | `export_cpu10_m7_intervals_m7_multi_artifacts.zip` |
| `GPU03` | GPU T4 (4 DL) | `DS317_Export_GPU03_Combined_C1_And_M7_3Seeds.ipynb` | Combined_Modules/C1_M1_M2_M3_M7, M7_Intervals/M7_Multi | Không | `export_gpu03_combined_c1_and_m7_artifacts.zip` |
| `GPU04` | GPU T4 (4 DL) | `DS317_Export_GPU04_M8_EXP1_EXP2_3Seeds.ipynb` | M8_Enrichment/EXP1_TH2a_C8, M8_Enrichment/EXP2_TH2b_C10 | Không | `export_gpu04_m8_exp1_exp2_artifacts.zip` |
