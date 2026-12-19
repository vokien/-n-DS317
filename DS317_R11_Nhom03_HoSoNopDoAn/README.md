# Hồ Sơ Nộp Đồ Án Môn Học DS317 - Nhóm 03 (DS317.R11)

Thư mục này tập hợp toàn diện các sản phẩm nghiệm thu cuối kỳ của **Nhóm 03** theo đúng cấu trúc 8 thư mục con quy định của học phần **DS317 - Khai phá dữ liệu trong doanh nghiệp**, Trường Đại học Công nghệ Thông tin (ĐHQG-HCM).

- **Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)
- **Dữ liệu nghiên cứu:** NOAA AIS 2025 (`208,622,888` bản ghi `RAW_18`, `96,998,859` bản ghi sạch `PREP_27`) kết hợp thời tiết NOAA RTMA 2025.
- **Engine thực nghiệm:** Engine v2.1 chính thức chuẩn **3 Seeds (`42, 100, 999`)** (7 mô hình × 3-Fold Expanding Window: `00_Baseline` + `M1`..`M8` + làm giàu `EXP0..EXP4` + kết hợp tích lũy `C0..C3`, tổng `49/49` notebook xuất model & `2,268` lượt kiểm toán parity).

---

## 1. Cấu Trúc 8 Thư Mục Con Chuẩn Môn Học

| STT | Thư mục nộp bài | Phân loại sản phẩm | Trách nhiệm chính | Chi tiết tài liệu hướng dẫn |
| :-: | :--- | :--- | :--- | :--- |
| 1 | [`01_BaoCao/`](01_BaoCao/README.md) | Báo cáo Đồ án Cuối kỳ 7 Chương (`.docx`, `.pdf`, 30-50 trang) | **Cả nhóm** (Võ Đình Kiên chủ trì) | [`01_BaoCao/README.md`](01_BaoCao/README.md) |
| 2 | [`02_Slides/`](02_Slides/README.md) | Bộ Slide Thuyết trình Bảo vệ 10 phần (`.pptx`, `.pdf`, 15-20 phút) | **Trần Hồng Lĩnh** chủ trì toàn bộ (các thành viên khác cung cấp nội dung đầu vào) | [`02_Slides/README.md`](02_Slides/README.md) |
| 3 | [`03_SourceCode/`](03_SourceCode/README.md) | **126 tệp (33.56 MB)**: **87 notebook sạch** trong `notebooks/` (trên tổng **98 notebook `.ipynb`** và **55 script `.py`** xuyên suốt 26 thư mục `01_`..`27_` tại `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`), Demo Streamlit 4 tab (`demo_app/`, 11 cấu hình mô hình), script kiểm định, `requirements.txt`, `environment.yml` | **Võ Đình Kiên** | [`03_SourceCode/README.md`](03_SourceCode/README.md) |
| 4 | [`04_Data/`](04_Data/README.md) | Dữ liệu mẫu demo (`demo_sample_3000.*`), từ điển 39 thuộc tính, liên kết dữ liệu lớn | **Quách Tuấn Kiệt** | [`04_Data/README.md`](04_Data/README.md) |
| 5 | [`05_Model/`](05_Model/README.md) | **2,456 tệp dữ liệu mô hình (104.34 MB)** (tổng **2,458 tệp / 104.35 MB** gồm `README.md` và `.gitkeep`): tham số cấu hình (`parameters/`), manifest (`manifests/`) và trọng số mô hình (`saved_models/`), gồm cả bộ CatBoost Quantile M7+ phục vụ Demo | **Võ Đình Kiên & Trần Hồng Lĩnh** | [`05_Model/README.md`](05_Model/README.md) |
| 6 | [`06_Results/`](06_Results/README.md) | **989 tệp kết quả (376.05 MB)** (tổng **991 tệp / 376.06 MB** gồm `README.md` và `.gitkeep`): `Engine_v2_1_3Seeds/` (852 tệp), `experiment_log.csv`, `BTVN_TongHop/` (100 tệp), `DAMA_26_Dac_Trung/` (29 tệp), `Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/` (6 tệp), `Baseline_Ridge/` (1 tệp) | **Lê Sỹ Liêm & Huỳnh Chí Kiên** | [`06_Results/README.md`](06_Results/README.md) |
| 7 | [`07_Demo/`](07_Demo/README.md) | Kịch bản demo, video quay màn hình dự phòng ($\le 3$ phút) và ảnh chụp các tab chức năng | **Đỗ Văn Lộc** | [`07_Demo/README.md`](07_Demo/README.md) |
| 8 | [`08_QuanLyNhom/`](08_QuanLyNhom/README.md) | Thuyết minh Lab 3, hồ sơ AI & pháp lý, mẫu bảng đánh giá đóng góp % & mẫu biên bản họp | **Võ Đình Kiên & Đỗ Văn Lộc** | [`08_QuanLyNhom/README.md`](08_QuanLyNhom/README.md) |

---

## 2. Quy Chuẩn Đồng Bộ Tự Động từ Kho Output

Toàn bộ kết quả đầu ra của các notebook được quản lý tập trung tại [`05_Output_Cac_Notebook/`](../05_Output_Cac_Notebook/README.md). Nhóm sử dụng công cụ Python chuẩn hóa để kiểm kê và đồng bộ:

```bash
# 1. Kiểm tra số lượng tệp và xem trước danh sách đồng bộ (không ghi đè file)
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run

# 2. Thực hiện đồng bộ thực tế toàn bộ file số liệu và tham số nhẹ (< 95 MB) sang 05_Model/ và 06_Results/
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py
```

---

## 3. Quy Tắc Quản Trị Tệp Lớn và Git

- **Giới hạn kích thước tệp:** Các tệp nhị phân có dung lượng $> 100 \text{ MB}$ (bộ dữ liệu gốc `.parquet`, tệp dự đoán chi tiết hàng chục triệu dòng) được quản lý tự động bởi [`.gitignore`](../.gitignore) và được lưu trữ trên nền tảng đám mây **Kaggle Datasets** và **Google Drive Nhóm 03**.
- **Tính khả thi và tái lập:** Mọi thành viên và giảng viên có thể tái lập toàn bộ kết quả thực nghiệm thông qua các tệp tham số JSON (`*_meta.json`) và bộ dữ liệu mẫu offline (`04_Data/demo_sample_3000.*`) chạy trong dưới 2.0 giây.


## Kho Kaggle dữ liệu đầy đủ - TV03-D1-06

Do giới hạn dung lượng tệp và lưu trữ của GitHub (`100 MB`/tệp), toàn bộ dữ liệu đầy đủ dung lượng lớn của nhóm được lưu trữ chính thức trên **Kaggle Datasets**:

- **Bộ dữ liệu AIS đầy đủ (`RAW_18` & `PREP_27`):** [kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng](https://www.kaggle.com/datasets/kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng)
- **Bộ dữ liệu thời tiết RTMA 2025 (`weather_rtma_2025_sidecar`):** [kienvo134/dataset-noaa-rtma-2025](https://www.kaggle.com/datasets/kienvo134/dataset-noaa-rtma-2025)
- **Phạm vi dữ liệu:** `RAW_18` (`208,622,888` dòng), `PREP_27` (`96,998,859` dòng), và `weather_rtma_2025_sidecar` theo layout mới (`q1.parquet`..`q4.parquet` + `rtma_sidecar_manifest.json`, khớp 1-1 toàn bộ `96,998,859` dòng `PREP_27`). Đây là dữ liệu đầy đủ giữ định danh nguồn, khác với bộ mẫu offline đã bút danh hóa tại `04_Data/`.

Có thể gắn trực tiếp 2 dataset trên vào Kaggle Kernel (`/kaggle/input/...`) hoặc tải về máy qua Kaggle CLI:

```bash
kaggle datasets download -d kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng --unzip
kaggle datasets download -d kienvo134/dataset-noaa-rtma-2025 --unzip
```

