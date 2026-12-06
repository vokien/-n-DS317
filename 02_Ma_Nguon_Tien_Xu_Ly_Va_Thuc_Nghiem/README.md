# Mã Nguồn Tiền Xử Lý và Thực Nghiệm (`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`)

Thư mục này là trung tâm kỹ thuật và mã nguồn tính toán toàn diện của **Nhóm 03 (Lớp DS317.R11)** cho đề tài **Dự báo Thời gian Đến Cảng (Vessel ETA Prediction)** trên dữ liệu **NOAA AIS 2025** và thời tiết **NOAA RTMA 2025**.

---

## 1. Cấu Trúc Tổng Thể 3 Phân Hệ Mã Nguồn

Hệ thống mã nguồn được tổ chức theo 3 phân hệ chính:

```text
02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/
├── 01_Pipeline_Tien_Xu_Ly_Va_BTVN/               <- 6 Notebook tiền xử lý dữ liệu lớn, kiểm kê DAMA & BTVN
├── 03_Notebook_Tach_Le_Tung_Module/              <- 9 Notebook thực nghiệm Engine v2 chạy 3 seed (Mean +/- Std)
└── 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/         <- 2 Notebook đối chứng làm giàu & kết hợp module (3 seeds)
```

---

## 2. Bảng Mô Tả Chi Tiết 3 Phân Hệ

| STT | Phân hệ mã nguồn | Số lượng Notebook | Mục đích & Đặc tính kỹ thuật | Output tương ứng trong `05_Output_Cac_Notebook/` |
| :-: | :--- | :---: | :--- | :--- |
| 1 | [`01_Pipeline_Tien_Xu_Ly_Va_BTVN/`](01_Pipeline_Tien_Xu_Ly_Va_BTVN/README.md) | 6 Notebook | Xử lý Big Data phân tán 2-Pass từ dữ liệu thô (`208,622,888` dòng `RAW_18` sau chia quý), tạo 3 phiên bản dữ liệu, kiểm toán 6 chiều DAMA (`96,998,859` dòng `PREP_27`), tích hợp thời tiết RTMA và xuất số liệu BTVN. | `01_...` đến `06_...` |
| 2 | [`03_Notebook_Tach_Le_Tung_Module/`](03_Notebook_Tach_Le_Tung_Module/README.md) | 9 Notebook | **Engine v2 tách lẻ chạy 3 seed (`SEEDS = [42, 100, 999]`, `Mean +/- Std`)**: gồm `Baseline B0` và 8 module (`M1`..`M8`), huấn luyện 7 mô hình (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) x 3-Fold Time-based Split. | `09_Notebook_Tach_Le_Tung_Module/` (kết quả 1-seed lịch sử lưu tại `07_...` & `08_...`) |
| 3 | [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) | 2 Notebook | Đối chứng không làm giàu vs làm giàu (`EXP0..EXP4`) và kết hợp đồng thời các module cải tiến (`C0..C3`) qua 3 seed (`42, 100, 999`), kèm Common-Rows & Trip-Wilcoxon Holm. | `10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/` |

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
[05_Output_Cac_Notebook/]: Kho output (kèm 781 tệp 1-seed lịch sử & kết quả 3-seed)
                                   │
                                   ▼ (Đồng bộ chuẩn hóa)
[DS317_R11_Nhom03_HoSoNopDoAn/]: 05_Model/ & 06_Results/
```

---

## 4. Phân Công Trách Nhiệm Thành Viên

- **Võ Đình Kiên (Nhóm trưởng):** Chủ trì thiết kế kiến trúc Pipeline 2-Pass, tối ưu hóa PyArrow/Polars xử lý dữ liệu lớn, xây dựng module thời tiết RTMA M4 và điều phối chạy Runner 1 & Runner 2 trên Kaggle.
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
