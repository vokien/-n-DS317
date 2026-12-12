# Phân Hệ Pipeline Tiền Xử Lý Dữ Liệu và BTVN (`01_Pipeline_Tien_Xu_Ly_Va_BTVN/`)

Thư mục này chứa các Jupyter Notebook chịu trách nhiệm xử lý luồng dữ liệu lớn (Big Data Pipeline) từ tập dữ liệu thô NOAA AIS 2025 (`208,622,888` bản ghi `RAW_18` sau chia quý) cho đến khi hình thành tập dữ liệu sạch chuẩn hóa (`96,998,859` bản ghi `PREP_27`), kiểm kê chất lượng DAMA 6 chiều, tích hợp thời tiết NOAA RTMA 2025 và xuất số liệu tổng hợp.

---

## 1. Danh Mục Các Notebook trong Phân Hệ

| STT | Tên Notebook | Dung lượng | Mục đích & Chức năng xử lý | Output tương ứng trong `05_Output_Cac_Notebook/` |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb` | ~111 KB | **Pipeline 2-Pass cốt lõi:**<br>- *Pass 1:* Khử trùng lặp trượt 7 ngày (`SlidingBatchDeduplicator`), lọc bỏ neo đậu ($status \notin \{1,5\}$, $sog \ge 1.0$), kiểm tra dải vật lý -> Tạo Bản Nền Tảng 22 cột.<br>- *Pass 2:* Tính cự ly hình học đến bến (`Dist_To_Berth_NM`), các biến tuần hoàn thời gian -> Tạo Bản Tiền Xử Lý 27 cột (`96,998,859` dòng `PREP_27`). | `01_DS317_01_Pipeline_Tien_Xu_Ly/` |
| 2 | `DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb` | ~76 KB | **Đo lường & Kiểm kê DAMA 6 chiều:** Đo định lượng Tính đầy đủ, Tính nhất quán, Tính chính xác (`Pearson r = +0.35068` full, `Spearman rho = +0.62287` mẫu), Tính kịp thời, Tính hợp lệ và Tính duy nhất giữa `RAW_18` và `PREP_27`; kiểm chứng Mask-and-Recover & LightGBM theo chuẩn zero-leakage Engine v2.1 (tách rời theo `trip_id`, phân tầng `All / LE_168h / GT_168h`). | `02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/` (29 tệp) |
| 3 | `DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb` | ~350 KB | **Kiểm chứng & Lựa chọn đặc trưng:** Hỗ trợ đọc cả 4 quý `q1..q4.parquet` lẫn `raw_labeled.parquet`; kiểm định tương quan Pearson, chọn lọc đặc trưng và Asymmetric Loss theo chuẩn zero-leakage Engine v2.1 (tách rời `train_fit / train_val_es / valid` theo `trip_id`, chỉ lọc `implied_spd >= 1.62` trên `Fit` & `Val_ES`, giữ nguyên `valid` thô và phân tầng `All / LE_168h / GT_168h`). | `03_DS317_03_Kiem_Chung_Dac_Trung/` |
| 4 | `DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb` | ~60 KB | **Mô hình cơ sở Baseline Ridge:** Huấn luyện mô hình Ridge Regression trên tập dữ liệu thô complete-case làm mốc đối chuẩn tối thiểu (Benchmark Baseline) cho toàn bộ đồ án. | `04_DS317_04_Baseline_Ridge/` (5 tệp) |
| 5 | `DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb` | ~56 KB | **Tích hợp thời tiết NOAA RTMA:** Chiếu giải tích tọa độ lưới GRIB2 (`latlon_to_grid_ij`) và ghép nối nhân quả theo mốc giờ `floor('1h')` (`t_rtma <= t_ais`, trùng khớp với `t-i-d-li-u-th-i-ti-t.ipynb`, không nội suy tương lai). Lưu ý giả định vận hành: bản tin RTMA thực tế của NOAA phát hành trễ khoảng 15-25 phút sau đầu giờ (được mô hình hóa trong `resolve_rtma_inference_hour`). | `05_DS317_05_Thoi_Tiet_RTMA_2025/` |
| 6 | `DS317_Tong_Hop_Xuat_So_Lieu_BTVN.ipynb` | ~191 KB | **Tổng hợp & Xuất số liệu BTVN:** Hỗ trợ đọc cả 4 quý `q1..q4.parquet` lẫn `train/test.parquet`; thực hiện kiểm kê chéo 3 phiên bản dữ liệu (`RAW18`, `Base22`, `Prep27`), đo lường theo 4 Quý (Q1 - Q4), đồng bộ chuẩn zero-leakage Engine v2.1 cho Phần 3 (`IMPUTE_BENCHMARK`) và Phần 5 (`TASK03`), xuất bảng CSV và biểu đồ PNG cho báo cáo BTVN BT1-BT5. | `06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/` (102 tệp) |

---

## 2. Luồng Dữ Liệu Chi Tiết

```text
[NOAA AIS 2025 RAW: 13.15 GB]
             │
             ▼
[DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb]
   │
   ├──> Pass 1: Deduplication + Kinematic Filter -> 02_ban_nen_tang_22_thuoc_tinh
   └──> Pass 2: Spatial Math + Feature Gen       -> 03_ban_tien_xu_ly_27_thuoc_tinh (96,998,859 dòng PREP_27)
             │
             ├─────────────────────────────────────────────────┐
             ▼                                                 ▼
[DS317_02_Kham_Pha_Kiem_Ke...]               [DS317_05_Tich_Hop_Thoi_Tiet_RTMA...]
Xuất 29 file DAMA, Dict & Biểu đồ            Ghép nối gió, sóng, áp suất RTMA
             │                                                 │
             └────────────────────────┬────────────────────────┘
                                      │
                                      ▼
                    [DS317_Tong_Hop_Xuat_So_Lieu_BTVN.ipynb]
                    Xuất 102 file tổng hợp số liệu kiểm kê & benchmark
```

---

## 3. Phân Công Trách Nhiệm Thành Viên

- **Võ Đình Kiên:** Chủ trì lập trình và tối ưu hóa bộ nhớ cho Notebook `DS317_01` (xử lý streaming chunk PyArrow) và Notebook `DS317_05` (ghép nối không gian thời gian RTMA).
- **Quách Tuấn Kiệt:** Chủ trì Notebook `DS317_02` (đo lường 6 chiều DAMA, xây dựng từ điển dữ liệu 27 thuộc tính) và phối hợp chạy `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`.
- **Huỳnh Chí Kiên:** Phụ trách thiết kế và trích xuất các biểu đồ EDA từ Notebook `DS317_02` và `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`.
- **Trần Hồng Lĩnh:** Phụ trách Notebook `DS317_04` (huấn luyện Baseline Ridge Regression).
- **Nguyễn Hữu Bảo Lộc:** Phụ trách Notebook `DS317_03` (kiểm chứng phân phối và độ tương quan các biến).

---

## 4. Hướng Dẫn Tái Lập và Chạy Mẫu

Do dữ liệu đầu vào là tập Big Data hàng chục GB, các notebook này được thiết kế tối ưu để chạy trên môi trường **Kaggle Notebook**:
1. Đẩy notebook lên Kaggle kèm theo dataset `NOAA_AIS_2025` và `RTMA_2025`.
2. Khởi chạy tuần tự: `DS317_01` -> `DS317_02` -> `DS317_05` -> `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`.
3. Tải các file zip kết quả ở mục Output của Kaggle và giải nén vào thư mục [`05_Output_Cac_Notebook/`](../../05_Output_Cac_Notebook/README.md).
