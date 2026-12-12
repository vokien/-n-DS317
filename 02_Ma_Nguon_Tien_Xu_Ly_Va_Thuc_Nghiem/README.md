# Mã Nguồn Tiền Xử Lý và Thực Nghiệm (`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`)

Thư mục này là trung tâm kỹ thuật và mã nguồn tính toán toàn diện của **Nhóm 03 (Lớp DS317.R11)** cho đề tài **Dự báo Thời gian Đến Cảng (Vessel ETA Prediction)** trên dữ liệu **NOAA AIS 2025** và thời tiết **NOAA RTMA 2025**.

---

## 1. Cấu Trúc Tổng Thể 6 Phân Hệ Mã Nguồn

Hệ thống mã nguồn được tổ chức theo 6 phân hệ chính:

```text
02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/
├── 01_Pipeline_Tien_Xu_Ly_Va_BTVN/               <- 7 Notebook tiền xử lý dữ liệu lớn, tải RTMA, DAMA & BTVN
├── 03_Notebook_Tach_Le_Tung_Module/              <- 10 Notebook thực nghiệm Engine v2.1 chạy 3 seed (Mean +/- Std)
├── 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/         <- 2 Notebook đối chứng làm giàu & kết hợp module (3 seeds)
├── 05_Notebook_Xuat_Model_3Seeds/                <- 49 Notebook xuất model/meta/predictions 3 seeds trên Kaggle
├── 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/         <- 18 Notebook Kaggle (6 SHAP full 3.48M + 5 Wilcoxon 35 cặp + 5 Horizon5 + 2 tổng hợp)
└── 07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/        <- 1 Notebook tái lập & tinh chỉnh Optuna 9 mô hình bài báo nền tảng trên Q1
```

---

## 2. Bảng Mô Tả Chi Tiết 3 Phân Hệ

| STT | Phân hệ mã nguồn | Số lượng Notebook | Mục đích & Đặc tính kỹ thuật | Output tương ứng trong `05_Output_Cac_Notebook/` |
| :-: | :--- | :---: | :--- | :--- |
| 1 | [`01_Pipeline_Tien_Xu_Ly_Va_BTVN/`](01_Pipeline_Tien_Xu_Ly_Va_BTVN/README.md) | 7 Notebook | Xử lý Big Data phân tán 2-Pass từ dữ liệu thô (`208,622,888` dòng `RAW_18` sau chia quý), tạo 3 phiên bản dữ liệu, kiểm toán 6 chiều DAMA (`96,998,859` dòng `PREP_27`), tải & tích hợp thời tiết RTMA và xuất số liệu BTVN. | `01_...` đến `06_...` |
| 2 | [`03_Notebook_Tach_Le_Tung_Module/`](03_Notebook_Tach_Le_Tung_Module/README.md) | 9 Notebook | **Engine v2.1 tách lẻ chạy 3 seed (`SEEDS = [42, 100, 999]`, `Mean +/- Std`)**: gồm `Baseline B0` và 8 module (`M1`..`M8`), huấn luyện 7 mô hình (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) x 3-Fold Expanding Window. | `09_Notebook_Tach_Le_Tung_Module/` |
| 3 | [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) | 2 Notebook | Đối chứng không làm giàu vs làm giàu (`EXP0..EXP4`) và kết hợp đồng thời các module cải tiến (`C0..C3`) qua 3 seed (`42, 100, 999`), kèm Common-Rows & Trip-Wilcoxon Holm. | `10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/` |
| 4 | [`05_Notebook_Xuat_Model_3Seeds/`](05_Notebook_Xuat_Model_3Seeds/B%E1%BA%A3ng%20ph%C3%A2n%20c%C3%B4ng%2049%20notebook%20xu%E1%BA%A5t%20model%203%20seed.md) | 49 Notebook | Chia đều cho 7 thành viên (`CPU01`–`CPU35`, `GPU01`–`GPU14`) để xuất tham số, trọng số Fold 3 và dự đoán chi tiết toàn bộ ma trận `2,268` lượt trên Kaggle. | `09_...`, `10_...` & `parameters_summary_3seeds.csv` |
| 5 | [`06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/`](06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/README.md) | 18 Notebook | Bộ notebook SHAP, Wilcoxon, 5 khoảng rời, AccTEMPO & PSI/JSD trên Kaggle. | `11_Phan_Tich_Bo_Sung_3Seeds/` |
| 6 | [`07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md) | 1 Notebook | Tái lập & tinh chỉnh Optuna (25 trials/mô hình) 9 mô hình SOTA từ bài báo nền tảng trên Q1 (`2,500` trips, `70/15/15`). | `12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/` |

---

## 3. Luồng Xử Lý Dữ Liệu Tổng Thể (End-to-End Pipeline)

```text
[Dữ liệu thô NOAA AIS 2025: 208.62M dòng RAW_18 sau chia quý]
               │
               ▼  (Pass 1 & 2: Deduplication, Filtering, Feature Gen)
[01_Pipeline: DS317_01] -> Tạo Bản Tiền Xử Lý PREP_27 (96.998.859 dòng)
               │
               ├────────────────────────────────────────┐
               ▼                                        ▼
[01_Pipeline: DS317_02]                    [01_Pipeline: DS317_05]
Kiểm toán DAMA 6 chiều (DAMA_26_Dac_Trung) Tích hợp Thời tiết NOAA RTMA 2025
               │                                        │
               └───────────────────┬────────────────────┘
                                   │
                                   ▼
        ┌─────────────────────────────────────────────────────┐
        │  03_Notebook_Tach_Le_Tung_Module (*_3Seeds.ipynb)   │
        │  ├── Nhóm chuẩn & làm sạch: 00_Baseline, M1, M2     │
        │  ├── Nhóm đặc trưng & khí tượng: M3, M4, M5         │
        │  └── Nhóm mất mát, khoảng tin cậy & cụm: M6, M7, M8 │
        └──────────────────────────┬──────────────────────────┘
                                   │
                                   ▼
[05_Output_Cac_Notebook/]: Kho output chuẩn hóa 3-seed (09_, 10_, 11_Phan_Tich_Bo_Sung_3Seeds)
                                   │
                                   ▼ (Đồng bộ chuẩn hóa)
[DS317_R11_Nhom03_HoSoNopDoAn/]: 05_Model/ & 06_Results/
```

---

## 4. Phân Công Trách Nhiệm Thành Viên

- **Võ Đình Kiên (Nhóm trưởng):** Chủ trì thiết kế kiến trúc Pipeline 2-Pass & Engine v2.1 (Zero-Leakage 3-seed), tối ưu hóa PyArrow/Polars xử lý dữ liệu lớn, xây dựng module thời tiết RTMA M4 và kết hợp đa module `C0..C3`.
- **Huỳnh Chí Kiên:** Phụ trách Module M1 (Lọc ngoại lai IQR) và trực quan hóa EDA trên Kaggle.
- **Đỗ Văn Lộc:** Phụ trách Module M2 (Điền khuyết chuỗi thời gian Median 3 cấp).
- **Quách Tuấn Kiệt:** Phụ trách Module M3 (Tạo đặc trưng tương tác động học và hình học).
- **Nguyễn Hữu Bảo Lộc:** Phụ trách Module M5 (Lựa chọn đặc trưng qua Mutual Information và biến đổi log1p).
- **Trần Hồng Lĩnh:** Phụ trách Module M6 (Hàm mất mát bất đối xứng Asymmetric Loss).
- **Lê Sỹ Liêm:** Phụ trách Module M7 (Dự báo khoảng sai số Conformal Prediction và kiểm định thống kê).

---

## 5. Hướng Dẫn Tái Lập Môi Trường Thực Thi

Môi trường thực thi khuyến nghị: **Kaggle Kernel (GPU Tesla T4 hoặc CPU 4-core)** hoặc máy trạm có Python >= 3.10.

```bash
# 1. Cài đặt các thư viện phụ thuộc
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt

# 2. Để chạy lại kiểm định thống kê ý nghĩa p-value:
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py

# 3. Để kiểm tra tính toàn vẹn của kết quả thực nghiệm:
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run
```
