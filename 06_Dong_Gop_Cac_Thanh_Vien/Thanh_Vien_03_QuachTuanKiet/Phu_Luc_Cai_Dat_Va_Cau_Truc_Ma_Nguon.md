# PHỤ LỤC: HƯỚNG DẪN CÀI ĐẶT MÔI TRƯỜNG VÀ CẤU TRÚC MÃ NGUỒN

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Lớp DS317.R11 - Nhóm 03)
- **Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)
- **Người biên soạn:** **Quách Tuấn Kiệt** (MSSV: **24520911**) - Thành viên 03 (`TV03-D2-03`)
- **Mục đích bàn giao:** Cung cấp nguyên khối nội dung Phụ lục Cài đặt & Cấu trúc mã nguồn để Thành viên 05 (**Nguyễn Hữu Bảo Lộc**) ghép vào phần cuối Báo cáo Đồ án Cuối kỳ, và để Nhóm trưởng (**Võ Đình Kiên**) nghiệm thu tính nhất quán số liệu.

---

## Phụ lục A. Yêu cầu Hệ thống và Hướng dẫn Cài đặt Môi trường Tái lập

### A.1. Yêu cầu phần cứng và nền tảng thực thi

| Hạng mục | Cấu hình tối thiểu (Chạy Demo & Kiểm định cục bộ) | Cấu hình khuyến nghị (Tái lập toàn bộ Pipeline & Deep Learning) |
| :--- | :--- | :--- |
| **Hệ điều hành** | Windows 10/11, Ubuntu 20.04+ hoặc macOS 12+ | Linux / Kaggle Kernel (`Tesla T4 x2` GPU, `16 GB` VRAM/GPU) |
| **Phiên bản Python** | Python `3.10` - `3.12` (đã kiểm chứng trên Python `3.12.8`) | Python `3.11` (chuẩn `environment.yml`) hoặc Python `3.12` |
| **Bộ nhớ RAM** | `8 GB` RAM (chạy mượt Demo Streamlit và mẫu `demo_sample_3000.*`) | `30 GB` RAM (xử lý 2-Pass toàn bộ `208.62M` dòng `RAW_18` và `97.00M` dòng `PREP_27`) |
| **Ổ cứng trống** | `2 GB` (chứa kho Git và môi trường ảo) | `25 GB+` (nếu tải trọn bộ 2 Kaggle Datasets cục bộ) |

### A.2. Quy trình cài đặt môi trường sạch

#### Cách 1: Cài đặt bằng `venv` và `pip` (Khuyến nghị trên Python 3.10 - 3.12)

```bash
# 1. Sao chép kho mã nguồn
git clone https://github.com/vokien/-n-DS317.git
cd -n-DS317

# 2. Khởi tạo và kích hoạt môi trường ảo sạch
python -m venv .venv
# Trên Windows PowerShell:
.venv\Scripts\Activate.ps1
# Trên Linux / macOS:
# source .venv/bin/activate

# 3. Cài đặt 15 thư viện lõi từ requirements.txt
python -m pip install --upgrade pip
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

#### Cách 2: Cài đặt bằng `conda` và `environment.yml`

```bash
conda env create -f DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/environment.yml
conda activate ds317_maritime_env
```

*(Lưu ý về Deep Learning: Để tái huấn luyện 4 mô hình học sâu `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`, người dùng cài đặt bổ sung `torch>=2.2.0` tương ứng phiên bản CUDA của máy hoặc chạy trực tiếp trên Kaggle GPU `Tesla T4 x2`. Đối với chế độ Demo suy luận, kiểm định thống kê và nhóm mô hình GBDT, không bắt buộc cài PyTorch.)*

### A.3. Tải dữ liệu đầy đủ từ Kaggle Datasets (Tùy chọn khi chạy lại từ dữ liệu gốc)

Hồ sơ nộp trên GitHub đã đóng gói sẵn bộ dữ liệu mẫu offline đã bút danh hóa (`04_Data/demo_sample_3000.parquet` và `.csv`, gồm `3,000` bản ghi phân tầng đều `600` dòng/nhóm qua 5 khoảng chân trời rời `H1..H4`, dùng `Trip_Hash_ID`). Khi cần tái lập toàn bộ pipeline trên dữ liệu đầy đủ (`> 100 MB`/tệp), người dùng gắn trực tiếp 2 kho dữ liệu chính thức trên Kaggle Datasets hoặc tải qua Kaggle CLI:

```bash
# 1. Bộ dữ liệu AIS 2025 đầy đủ (RAW_18: 208,622,888 dòng; PREP_27: 96,998,859 dòng)
kaggle datasets download -d kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng --unzip

# 2. Bộ dữ liệu thời tiết NOAA RTMA 2025 (layout q1.parquet..q4.parquet + rtma_sidecar_manifest.json)
kaggle datasets download -d kienvo134/dataset-noaa-rtma-2025 --unzip
```

### A.4. Các lệnh kiểm thử nhanh và vận hành chính

```bash
# 1. Khởi chạy ứng dụng Web Demo Streamlit (chạy trực tiếp với trọng số thật trong 05_Model/)
streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py

# 2. Chạy kiểm định thống kê Wilcoxon và Diebold-Mariano ở chế độ demo
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py --demo

# 3. Kiểm tra trước danh sách đồng bộ kết quả sang 05_Model/ và 06_Results/ (không ghi đè)
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run

# 4. Kiểm tra trước danh sách đồng bộ notebook sạch sang 03_SourceCode/notebooks/
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py --dry-run
```

---

## Phụ lục B. Cấu trúc Mã nguồn và Hồ sơ Nộp Đồ án

### B.1. Cây thư mục tổng thể của Hồ sơ Nộp (`DS317_R11_Nhom03_HoSoNopDoAn/`)

Toàn bộ hồ sơ nộp cuối kỳ gồm **`3,600` tệp (`517.06 MB`)**, được tổ chức theo đúng 8 thư mục con quy định của học phần DS317:

```text
DS317_R11_Nhom03_HoSoNopDoAn/
├── 01_BaoCao/          <- Báo cáo Đồ án Cuối kỳ 7 Chương (.docx, .pdf)
├── 02_Slides/          <- Bộ Slide thuyết trình bảo vệ 10 phần (.pptx, .pdf)
├── 03_SourceCode/      <- 126 tệp (33.56 MB): 87 notebook sạch, demo_app/, scripts, requirements.txt, environment.yml
├── 04_Data/            <- 5 tệp (1.44 MB): demo_sample_3000.csv/.parquet, audit.json, từ điển 39 thuộc tính
├── 05_Model/           <- 2,458 tệp (104.35 MB): 2,456 tệp tham số, manifest & trọng số mô hình (100% < 100 MB/tệp)
├── 06_Results/         <- 991 tệp (376.06 MB): 989 tệp kết quả thực nghiệm, SHAP, Wilcoxon, DAMA, AccTEMPO, biểu đồ
├── 07_Demo/            <- 5 tệp: kịch bản demo, hướng dẫn và tài sản minh họa
├── 08_QuanLyNhom/      <- 10 tệp (1.63 MB): thuyết minh, khai báo AI, hồ sơ pháp lý và quản lý nhóm
└── README.md           <- Hướng dẫn điều hướng tổng thể và quy chuẩn đồng bộ
```

### B.2. Cấu trúc chi tiết Kho Mã nguồn Thực nghiệm (`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`)

Kho mã nguồn thực nghiệm tập trung chứa **`1,101` tệp (`29.76 MB`)**, gồm **`97` notebook `.ipynb`** và **`55` script `.py`**, trải rộng qua **26 thư mục con** theo trình tự thực nghiệm từ tiền xử lý đến mở rộng C3/M7+ và xuất model Demo:

| Giai đoạn | Thư mục mã nguồn | Số tệp (`.ipynb` / `.py`) | Nhiệm vụ kỹ thuật chính |
| :---: | :--- | :---: | :--- |
| **1** | `01_Pipeline_Tien_Xu_Ly_Va_BTVN/` | `8` (`7` / `0`) | Tiền xử lý 2-Pass (`RAW_18` -> `Base22` -> `PREP_27`), kiểm toán DAMA 6 chiều, Baseline Ridge, tải và ghép thời tiết NOAA RTMA 2025 (`q1..q4`), tổng hợp BTVN. |
| **2** | `03_Notebook_Tach_Le_Tung_Module/` | `11` (`10` / `0`) | Thực nghiệm Engine v2.1 tách lẻ 3 seed (`42, 100, 999`) trên 7 mô hình x 3-Fold Expanding Window cho `00_Baseline` và 8 module `M1..M8`. |
| **3** | `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/` | `3` (`2` / `0`) | Đối chứng không làm giàu vs làm giàu (`EXP0..EXP4`) và kết hợp tích lũy đa module (`C0..C3`). |
| **4** | `05_Notebook_Xuat_Model_3Seeds/` | `57` (`49` / `0`) | Bộ `49` notebook xuất tham số, trọng số Fold 3 và dự đoán chi tiết cho ma trận `2,268` lượt kiểm toán parity. |
| **5** | `06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/` | `21` (`18` / `2`) | Giải thích TreeSHAP trên `~3.48M` dòng, kiểm định Wilcoxon 35 cặp (Holm-Bonferroni), đánh giá 5 khoảng rời (`H1..H4`), chẩn đoán AccTEMPO (`V0..V3`) và Data Drift (`PSI/JSD`). |
| **6** | `07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/` | `3` (`1` / `0`) | Tái lập và tối ưu siêu tham số Optuna (`25` trials/mô hình) cho 9 mô hình SOTA từ các bài báo nền tảng trên Q1. |
| **7** | `08_Ensemble_C3/` đến `26_C3_Remaining_6Models/` | `984` (`10` / `50`) | Chuỗi thực nghiệm mở rộng sau M7+ (19 thư mục): ensemble tuyến tính/OLS (`08_`, `19_`, `20_`), cải tiến đặc trưng/lịch sử/cấu trúc/4 khoảng chân trời (`09_`..`18_`), tối ưu Optuna TPE đa fold (`21_`..`23_`), nâng cấp toàn diện 7 mô hình và 6 mô hình còn lại (`24_`..`26_C3_Remaining_6Models/`). |
| **8** | `27_CatBoost_Quantile_Demo_Export/` | `13` (`0` / `3`) | Huấn luyện và xuất bộ trọng số `CatBoost Quantile` (`C3_Quantile_Log`) kèm bộ hiệu chuẩn khoảng dự báo phục vụ ứng dụng Demo. |

### B.3. Tóm tắt kết quả Kiểm toán Tái lập (`Kiem_Tra_Tai_Lap_Code.md`)

- **Độc lập đường dẫn cục bộ:** Quét tự động toàn bộ `250` tệp `.ipynb` và `.py` cho kết quả **`0` đường dẫn máy cá nhân** (`C:\Users\...`, `/Users/...`, `/home/...`).
- **Tính toàn vẹn cú pháp Python:** `11/11` tệp `.py` trong `03_SourceCode/` (bao gồm `demo_app/`) và `dong_bo_ho_so_nop.py` biên dịch sạch (`py_compile` đạt `100%`).
- **Tính tương thích thư viện:** Kiểm thử `pip install --dry-run -r requirements.txt` trên Python `3.12.8` giải quyết trọn vẹn `45` gói phụ thuộc với **`0` xung đột phiên bản**; `environment.yml` đồng nhất 1-1 về 15 thư viện lõi.
- **Tính nhất quán đồng bộ:** `dong_bo_ho_so_nop.py --dry-run` xác nhận `3,418` tệp đủ điều kiện đồng bộ (`0` tệp vượt ngưỡng `95 MB`); mọi số liệu đếm tệp trong `README.md` cấp gốc, `03_SourceCode/README.md`, `05_Model/README.md` và `06_Results/README.md` đã được đối chiếu khớp thực tế trên đĩa.
