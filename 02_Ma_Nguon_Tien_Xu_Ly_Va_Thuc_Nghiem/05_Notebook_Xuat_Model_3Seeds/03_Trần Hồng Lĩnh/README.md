# Phân công chạy Notebook xuất Model & Dự đoán 3 Seeds - Trần Hồng Lĩnh

- **Tổng số notebook:** 7 notebook (**5 CPU** cho 3 GBDT + **2 GPU** cho 4 Deep Learning).
- **Quy trình chuẩn:** Không xuất lại CSV đã có; mỗi notebook chỉ xuất `saved_models/`, `parameters/`, `detailed_predictions/` và đóng gói thành 1 file `*_artifacts.zip` ở `/kaggle/working/`.
- **Lưu ý Accelerator Kaggle:**
  - 5 notebook `CPU*`: chọn **Accelerator = None (CPU)** (không tốn quota GPU).
  - 2 notebook `GPU*`: chọn **Accelerator = GPU T4** (hoặc P100).
- **Lưu ý Dataset Input:** Attach bộ dữ liệu 4 quý AIS (`03_ban_tien_xu_ly_27_thuoc_tinh` + `01_ban_tho_18_thuoc_tinh` để khôi phục NaN Q1); riêng các notebook ghi **Có (attach RTMA)** cần attach thêm bộ sidecar thời tiết NOAA RTMA 2025.

| Mã NB | Loại máy | Tên tệp Notebook | Biến thể phụ trách | Cần RTMA? | File ZIP đầu ra |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `CPU11` | CPU (3 GBDT) | `DS317_Export_CPU11_M6_V0c_a0.0_3Seeds.ipynb` | M6_AsymLoss/V0c_a0.0 | Không | `export_cpu11_m6_v0c_a0.0_artifacts.zip` |
| `CPU12` | CPU (3 GBDT) | `DS317_Export_CPU12_M6_A0.5_a0.5_3Seeds.ipynb` | M6_AsymLoss/A0.5_a0.5 | Không | `export_cpu12_m6_a0.5_a0.5_artifacts.zip` |
| `CPU13` | CPU (3 GBDT) | `DS317_Export_CPU13_M6_V1_a1.0_3Seeds.ipynb` | M6_AsymLoss/V1_a1.0 | Không | `export_cpu13_m6_v1_a1.0_artifacts.zip` |
| `CPU14` | CPU (3 GBDT) | `DS317_Export_CPU14_M6_V2_a1.5_3Seeds.ipynb` | M6_AsymLoss/V2_a1.5 | Không | `export_cpu14_m6_v2_a1.5_artifacts.zip` |
| `CPU15` | CPU (3 GBDT) | `DS317_Export_CPU15_M6_A2.0_a2.0_3Seeds.ipynb` | M6_AsymLoss/A2.0_a2.0 | Không | `export_cpu15_m6_a2.0_a2.0_artifacts.zip` |
| `GPU05` | GPU T4 (4 DL) | `DS317_Export_GPU05_M6_V0c_A05_V1_3Seeds.ipynb` | M6_AsymLoss/V0c_a0.0, M6_AsymLoss/A0.5_a0.5, M6_AsymLoss/V1_a1.0 | Không | `export_gpu05_m6_v0c_a05_v1_artifacts.zip` |
| `GPU06` | GPU T4 (4 DL) | `DS317_Export_GPU06_M6_V2_A20_V3_3Seeds.ipynb` | M6_AsymLoss/V2_a1.5, M6_AsymLoss/A2.0_a2.0, M6_AsymLoss/V3_a2.5 | Không | `export_gpu06_m6_v2_a20_v3_artifacts.zip` |
