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
| 3 | [`03_SourceCode/`](03_SourceCode/README.md) | Toàn bộ **78 notebook sạch**, script kiểm định thống kê, Demo Streamlit (`demo_app/`), `requirements.txt`, `environment.yml` | **Võ Đình Kiên** | [`03_SourceCode/README.md`](03_SourceCode/README.md) |
| 4 | [`04_Data/`](04_Data/README.md) | Dữ liệu mẫu demo (`demo_sample_3000.*`), từ điển 39 thuộc tính, liên kết dữ liệu lớn | **Quách Tuấn Kiệt** | [`04_Data/README.md`](04_Data/README.md) |
| 5 | [`05_Model/`](05_Model/README.md) | **2,422 tệp (92.08 MB)** tham số cấu hình (`parameters/`), manifest và trọng số mô hình (`saved_models/`) | **Võ Đình Kiên & Trần Hồng Lĩnh** | [`05_Model/README.md`](05_Model/README.md) |
| 6 | [`06_Results/`](06_Results/README.md) | **943 tệp (344.75 MB)** kết quả thực nghiệm (`Engine_v2_1_3Seeds/`, `experiment_log.csv`, `11_Phan_Tich_Bo_Sung_3Seeds/` gồm `shap_3m/`, Wilcoxon 35 cặp, `bt5_clustering/`, DAMA, BTVN, Baseline Ridge) | **Lê Sỹ Liêm & Huỳnh Chí Kiên** | [`06_Results/README.md`](06_Results/README.md) |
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


## Kho GitHub dữ liệu đầy đủ - TV03-D1-06

- Repo dữ liệu: [quachtuankiet06-beep/data_DS317](https://github.com/quachtuankiet06-beep/data_DS317).
- Bản phát hành: [ds317-data-v1](https://github.com/quachtuankiet06-beep/data_DS317/releases/tag/ds317-data-v1).
- [Manifest SHA-256 và metadata](https://github.com/quachtuankiet06-beep/data_DS317/blob/main/manifest.json) ghi kích thước, thứ tự các phần, hash ZIP/Parquet, số dòng và schema thực tế.
- Phạm vi: RAW_18 (208.622.888 dòng), PREP_27 (96.998.859 dòng), RTMA train (68.489.376 dòng) và test (24.192.474 dòng). Không bao gồm CSV pre-split 320.776.922 dòng. Đây là dữ liệu đầy đủ giữ định danh nguồn, khác bộ demo đã bút danh hóa.
- Ba ZIP được chia thành 9 phần tối đa 1.900.000.000 byte/asset, lưu trên GitHub Release; không đưa dữ liệu nặng vào lịch sử Git.

Tải và ghép bằng Python 3.9+ (script dùng thư viện chuẩn, nên có ít nhất 45 GB trống khi giữ cả phần tải, ZIP và dữ liệu giải nén):

```bash
git clone https://github.com/quachtuankiet06-beep/data_DS317.git
cd data_DS317
python download_data.py --output downloaded --extract
```

Nếu tải thủ công các phần từ Release vào thư mục `parts`, chạy `python download_data.py --parts-dir parts --output downloaded --offline --extract`. Script xác minh SHA-256 từng phần, ZIP sau ghép và từng Parquet; dừng nếu sai hash. Dữ liệu nằm trong `downloaded/datasets/{RAW_18,PREP_27,weather_rtma_2025_sidecar}`. Xem [hướng dẫn đầy đủ](https://github.com/quachtuankiet06-beep/data_DS317#readme) để tải riêng từng bộ và chạy lại khi gián đoạn.

RTMA train ít hơn PREP_27 Q1-Q3 4.317.009 dòng; cần kiểm tra khóa ghép và dữ liệu thiếu, không ghép theo vị trí hoặc tuyên bố phủ 100%. Số đếm và hash xác nhận cấu trúc/toàn vẹn artifact, không chứng minh dữ liệu đạt DAMA hay không có leakage.

