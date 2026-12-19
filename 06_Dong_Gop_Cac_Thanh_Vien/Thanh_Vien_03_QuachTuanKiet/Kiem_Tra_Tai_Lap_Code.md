# BÁO CÁO RÀ SOÁT TÍNH TÁI LẬP MÃ NGUỒN, MÔI TRƯỜNG VÀ ĐỒNG BỘ HỒ SƠ NỘP
## (SOURCE CODE REPRODUCIBILITY, ENVIRONMENT & SUBMISSION SYNC AUDIT REPORT)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (UIT - ĐHQG-HCM)
- **Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)
- **Thành viên thực hiện rà soát:** **Quách Tuấn Kiệt** (MSSV: **24520911**) - Kỹ sư Dữ liệu (`TV03-D2-03`)
- **Phạm vi kiểm toán cập nhật (Đợt 2 - sau chuỗi thực nghiệm mở rộng tới `27_CatBoost_Quantile_Demo_Export/`):**
  - Toàn bộ **`251` tệp mã nguồn** (`.ipynb` và `.py`) thuộc:
    - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`: `98` notebook `.ipynb` + `55` script `.py` (trong `1,103` tệp / `29.80 MB`, tổ chức qua **26 thư mục con** từ `01_Pipeline_Tien_Xu_Ly_Va_BTVN/` đến `27_CatBoost_Quantile_Demo_Export/`).
    - `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/`: `87` notebook `.ipynb` sạch trong `notebooks/` + `10` script `.py` (`8` tệp trong `demo_app/`, `dong_bo_ma_nguon.py`, `kiem_dinh_thong_ke_wilcoxon_dm.py`) + `requirements.txt` + `environment.yml`.
    - `05_Output_Cac_Notebook/dong_bo_ho_so_nop.py`: `1` script đồng bộ tự động hồ sơ nộp.
- **Ngày hoàn thành kiểm toán Đợt 1:** 27/11/2026
- **Ngày cập nhật kiểm toán Đợt 2:** 17/12/2026 (đồng bộ sau commit `0d54634` - RTMA `q1..q4` và chuỗi thực nghiệm mở rộng đến Đợt 27)

---

## 1. MỤC TIÊU VÀ TIÊU CHÍ KIỂM TOÁN TÁI LẬP (AUDIT CRITERIA)

Tính tái lập (Reproducibility) là tiêu chuẩn cốt lõi của đồ án khoa học dữ liệu. Đợt kiểm toán Đợt 2 thực hiện 5 nhóm kiểm chứng thực tế trên kho mã nguồn hiện hành:

1. **Không tồn tại đường dẫn tuyệt đối máy cá nhân (Zero Personal Hardcoded Paths):** Quét tự động toàn bộ `251` tệp `.ipynb` và `.py` đối với các mẫu đường dẫn cục bộ (`[A-Za-z]:\Users\...`, `/Users/...`, `/home/...`).
2. **Kiểm chứng cú pháp biên dịch (`py_compile`):** Biên dịch kiểm tra cú pháp toàn bộ `11` tệp `.py` trong `03_SourceCode/` (gồm `demo_app/` và 2 script gốc) cùng `05_Output_Cac_Notebook/dong_bo_ho_so_nop.py`.
3. **Kiểm thử giải quyết phụ thuộc môi trường (`requirements.txt` & `environment.yml`):** Thực thi `python -m pip install --dry-run -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt` trên Python `3.12.8` (`win_amd64`) và đối chiếu tính nhất quán với `environment.yml`.
4. **Kiểm thử dry-run hai công cụ đồng bộ hồ sơ nộp:**
   - `python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run`
   - `python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py --dry-run`
5. **Đối chiếu số đếm tệp thực tế trên đĩa với các tệp `README.md`:** Cập nhật dứt điểm các con số cũ (`78`/`86` notebook, `2,422` tệp `05_Model`, `943` tệp `06_Results`, layout RTMA `train/test.parquet`) sang số đo thực tế.

---

## 2. TỔNG HỢP KẾT QUẢ KIỂM CHỨNG THỰC TẾ (ĐỢT 2)

| Hạng mục kiểm thử | Lệnh / Công cụ kiểm chứng | Phạm vi đo thực tế | Kết quả thực tế | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **1. Quét hardcoded path cá nhân** | Regex scan (`C:\Users\`, `/Users/`, `/home/`) | Toàn bộ **`251` tệp** `.ipynb` + `.py` (`02_Ma_Nguon...`, `03_SourceCode/`, `dong_bo_ho_so_nop.py`) | **`0` phát hiện** đường dẫn cá nhân | **ĐẠT** |
| **2. Kiểm tra cú pháp Python** | `py_compile.compile(..., doraise=True)` | **`11` tệp `.py`** (`8` tệp `demo_app/`, `dong_bo_ma_nguon.py`, `kiem_dinh_thong_ke_wilcoxon_dm.py`, `dong_bo_ho_so_nop.py`) | **`11/11` OK, `0` lỗi cú pháp** | **ĐẠT** |
| **3. Giải quyết phụ thuộc `requirements.txt`** | `python -m pip install --dry-run -r ...` (Python `3.12.8`, Windows amd64) | `15` thư viện lõi trong `requirements.txt` (`torch` là tùy chọn cho 4 mô hình DL) | **Resolve sạch `45` wheel** tương thích `cp312-win_amd64`, **`0` xung đột phiên bản** (ví dụ: `numpy 2.5.5`, `pandas 3.1.2`, `scipy 1.18.1`, `scikit-learn 1.10.0`, `lightgbm 4.7.0`, `xgboost 3.4.1`, `catboost 1.2.10`, `optuna 5.1.0`, `streamlit 1.68.0`, `pyarrow 26.0.1`) | **ĐẠT** |
| **4. Đối chiếu `environment.yml`** | Đọc và so khớp 1-1 với `requirements.txt` | `ds317_maritime_env` (`python=3.11`, `conda-forge` + `pip`) | Khớp đầy đủ `15/15` thư viện lõi cùng ngưỡng phiên bản tối thiểu; giữ `torch>=2.2.0` ở dạng ghi chú tùy chọn GPU/CPU | **ĐẠT** |
| **5. Dry-run đồng bộ output** | `python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run` | `05_Output_Cac_Notebook/` (`3,435` tệp, `475.32 MB`) | **`3,418` tệp đủ điều kiện đồng bộ**, **`0` tệp bị bỏ qua** do vượt ngưỡng `95 MB` | **ĐẠT** |
| **6. Dry-run đồng bộ mã nguồn sạch** | `python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py --dry-run` | `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/` -> `03_SourceCode/notebooks/` | Quét thấy **`98` notebook `.ipynb` hợp lệ** (`87` notebook cốt lõi `01_`..`07_` đã lưu sẵn trong `03_SourceCode/notebooks/`, cộng `DS317_5b_fixed_data_RTMA.ipynb` và `10` notebook mở rộng tại `08_`, `20_`, `22_`, `23_`) | **ĐẠT** |

---

## 3. BẢNG KIỂM KÊ SỐ ĐẾM THỰC TẾ TRÊN ĐĨA (ĐÃ ĐỒNG BỘ VÀO CÁC README)

### 3.1. Kho mã nguồn gốc `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`

Tổng cộng: **`1,103` tệp (`29.80 MB`)**, gồm **`98` notebook `.ipynb`** và **`55` script `.py`**, tổ chức qua **26 thư mục con** (không có thư mục đánh số `02_`):

| Nhóm phân hệ | Thư mục con | Tổng tệp | `.ipynb` | `.py` | Dung lượng (MB) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Cốt lõi (Giai đoạn 1-6)** | `01_Pipeline_Tien_Xu_Ly_Va_BTVN/` | 9 | 8 | 0 | 0.69 |
| **Cốt lõi (Giai đoạn 1-6)** | `03_Notebook_Tach_Le_Tung_Module/` | 11 | 10 | 0 | 2.91 |
| **Cốt lõi (Giai đoạn 1-6)** | `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/` | 3 | 2 | 0 | 0.53 |
| **Cốt lõi (Giai đoạn 1-6)** | `05_Notebook_Xuat_Model_3Seeds/` | 57 | 49 | 0 | 13.10 |
| **Cốt lõi (Giai đoạn 1-6)** | `06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/` | 21 | 18 | 2 | 1.78 |
| **Cốt lõi (Giai đoạn 1-6)** | `07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/` | 3 | 1 | 0 | 0.07 |
| **Mở rộng C3 & M7+ (20 thư mục)** | `08_Ensemble_C3/` đến `26_C3_Remaining_6Models/` | 985 | 10 | 50 | 10.56 |
| **Xuất Model Demo M7+** | `27_CatBoost_Quantile_Demo_Export/` | 13 | 0 | 3 | 0.15 |
| **Tệp gốc** | `README.md` | 1 | 0 | 0 | 0.01 |
| **TỔNG CỘNG** | **26 thư mục con + `README.md`** | **1,103** | **98** | **55** | **29.80** |

### 3.2. Hồ sơ nộp cuối kỳ `DS317_R11_Nhom03_HoSoNopDoAn/`

Tổng cộng: **`3,600` tệp (`517.06 MB`)**, toàn bộ dưới ngưỡng giới hạn `100 MB`/tệp của GitHub:

| Thư mục con | Số tệp thực tế (toàn thư mục) | Số tệp dữ liệu chính (chưa tính `README.md`/`.gitkeep` gốc) | Dung lượng (MB) | Ghi chú đồng bộ Đợt 2 |
| :--- | :---: | :---: | :---: | :--- |
| `01_BaoCao/` | 2 | - | 0.005 | Đang tập hợp bản thảo 7 chương |
| `02_Slides/` | 2 | - | 0.005 | Đang tập hợp nội dung 10 phần |
| `03_SourceCode/` | 126 | `87` `.ipynb` + `10` `.py` + `29` tệp hỗ trợ/tài nguyên | 33.56 | Đã cập nhật `03_SourceCode/README.md` |
| `04_Data/` | 5 | `demo_sample_3000.*`, `audit.json`, `TuDien_39_ThuocTinh.csv` | 1.44 | Đã cập nhật layout RTMA `q1..q4.parquet` |
| `05_Model/` | 2,458 | **2,456 tệp** (`2,306` `parameters/`, `99` `saved_models/`, `50` `manifests/`, `1` summary CSV) | 104.35 | Đã cập nhật `05_Model/README.md` |
| `06_Results/` | 991 | **989 tệp** (`Engine_v2_1_3Seeds` `852`, `BTVN_TongHop` `100`, `DAMA` `29`, `Optuna_Q1` `6`, `Baseline_Ridge` `1`, `experiment_log.csv` `1`) | 376.06 | Đã cập nhật `06_Results/README.md` |
| `07_Demo/` | 5 | Kịch bản demo, hướng dẫn và tài sản minh họa | 0.02 | Khớp hiện trạng |
| `08_QuanLyNhom/` | 10 | Hồ sơ quản lý, AI, pháp lý, thuyết minh | 1.63 | Khớp hiện trạng |
| `README.md` (gốc) | 1 | - | 0.006 | Đã cập nhật toàn bộ số đếm mới & layout RTMA |
| **TỔNG CỘNG** | **3,600** | - | **517.06** | **Đã đồng bộ chéo 100%** |

---

## 4. PHÂN TÍCH TÍNH ĐỘC LẬP MÔI TRƯỜNG VÀ KHUYẾN NGHỊ VẬN HÀNH

### 4.1. Điểm mạnh đã kiểm chứng
1. **100% không có đường dẫn máy cá nhân:** Qua quét tự động `251` tệp `.ipynb` và `.py`, không có bất kỳ đường dẫn cứng cục bộ nào (`C:\Users\...`, `/Users/...`, `/home/...`).
2. **Cơ chế phân giải đường dẫn động (`locate_inputs()` và `Path(__file__).resolve()`):**
   - Toàn bộ nhóm notebook huấn luyện Engine v2.1 (`03_Notebook_Tach_Le_Tung_Module/`, `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`, `05_Notebook_Xuat_Model_3Seeds/`, `06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/`) sử dụng cơ chế quét `glob.glob('/kaggle/input/**/...')` để tự động nhận diện thư mục `PREP_27` và `weather_rtma_2025_sidecar` (`q1..q4.parquet`) mà không phụ thuộc cứng vào tên slug Kaggle.
   - Hai script đồng bộ (`dong_bo_ho_so_nop.py`, `dong_bo_ma_nguon.py`) và ứng dụng Demo (`demo_app/`) đều dùng `pathlib.Path(__file__).resolve()` nên hoạt động độc lập hệ điều hành (Windows, Linux, macOS).
3. **Đồng bộ hồ sơ nộp đạt chuẩn:** Bước đồng bộ tự động từ `05_Output_Cac_Notebook/` sang `05_Model/` và `06_Results/` đã được thực thi và xác minh sau đợt cập nhật RTMA `q1..q4` (`commit 0d54634`); kiểm tra lại bằng `--dry-run` xác nhận `3,418` tệp hợp lệ, `0` tệp vượt ngưỡng `95 MB`.

### 4.2. Lưu ý khi tái lập cục bộ ngoài Kaggle
- **Biến môi trường cho 2 notebook BTVN đời đầu (`DS317_03`, `DS317_05`):** Có tham chiếu thư mục làm việc `/kaggle/working/...`. Khi chạy cục bộ trên máy trạm không phải Kaggle, người dùng gán biến môi trường `OUTPUT_DIR=./outputs` hoặc dùng bộ dữ liệu mẫu offline `04_Data/demo_sample_3000.parquet` đã bút danh hóa.
- **Tùy chọn PyTorch (`torch>=2.2.0`):** Được tách khỏi danh sách cài mặc định của `requirements.txt` để tránh xung đột driver CUDA trên máy chỉ chạy CPU/Demo Streamlit; khi huấn luyện lại 4 mô hình Deep Learning (`Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`), cài đặt bản `torch` phù hợp CUDA của máy hoặc chạy trực tiếp trên Kaggle GPU `Tesla T4 x2`.

---

## 5. KẾT LUẬN VÀ TÀI LIỆU BÀN GIAO

- **Kết luận nghiệm thu `TV03-D2-03`:** Kho mã nguồn và hồ sơ nộp `DS317_R11_Nhom03_HoSoNopDoAn/` đạt chuẩn tái lập (**0 hardcoded personal paths trên 251 tệp mã nguồn**, **`11/11` script `.py` biên dịch sạch**, **`requirements.txt` giải quyết phụ thuộc không xung đột trên Python 3.12**, **số đếm tệp trong 4 tệp `README.md` khớp 100% với ổ đĩa**).
- **Tài liệu bàn giao kèm theo cho TV05 (Nguyễn Hữu Bảo Lộc) và TV01 (Võ Đình Kiên):**
  - Phụ lục Báo cáo: [`Phu_Luc_Cai_Dat_Va_Cau_Truc_Ma_Nguon.md`](Phu_Luc_Cai_Dat_Va_Cau_Truc_Ma_Nguon.md) (sẵn sàng ghép vào phần cuối Báo cáo Đồ án Cuối kỳ).
  - Các tệp README đã đồng bộ số đếm thực tế: `DS317_R11_Nhom03_HoSoNopDoAn/README.md`, `03_SourceCode/README.md`, `05_Model/README.md`, `06_Results/README.md`.
