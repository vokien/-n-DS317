# ĐẦU VÀO SLIDE THUYẾT TRÌNH - PHẦN 3: TÀI SẢN DỮ LIỆU & ĐO LƯỜNG CHẤT LƯỢNG DAMA

**Người thực hiện bàn giao:** Quách Tuấn Kiệt (MSSV: 24520911) - Data Engineer  
**Người tiếp nhận:** Trần Hồng Lĩnh (Phụ trách Tổng hợp Slide & Báo cáo Thuyết trình)  
**Tài liệu tham chiếu chuẩn hóa:** Chương 3 Báo cáo đồ án, Notebook DAMA `02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung` (`DAMA/dama_comparison_raw_vs_prep27.csv`), `Lab3_DS317.R11_Nhom03_DataInventory.xlsx`  
**Thời lượng dự kiến trình bày:** ~2 phút (4 slides)

---

## 1. TỔNG QUAN CẤU TRÚC 4 SLIDE PHẦN 3

| Slide | Tiêu đề Slide | Mục tiêu truyền tải | Hình ảnh đính kèm đề xuất |
| :--- | :--- | :--- | :--- |
| **Slide 3.1** | **Tổng quan Tài sản Dữ liệu AIS & Quy mô 4 Quý** | Chứng minh quy mô Big Data (`208.62M` bản ghi `RAW_18` -> `97.00M` bản ghi `PREP_27`), tính pháp lý chuẩn NOAA và phân rã 4 Quý năm 2025. | `CHARTS/04_target_distribution_full_and_horizons.png` |
| **Slide 3.2** | **Kiểm toán Chất lượng Dữ liệu Chuẩn DAMA (6 Chiều)** | Chứng minh tiền xử lý cải thiện vượt bậc chất lượng dữ liệu: Consistency (`51.14% -> 99.99%`, `+48.84%`), Validity (`49.66% -> 97.39%`, `+47.73%`), Accuracy (`50.32% -> 77.29%`, `+26.96%`). | `CHARTS/01_dama_6_dimensions_raw_vs_prep27.png` |
| **Slide 3.3** | **Bóc tách Dữ liệu Khuyết & Phân tích Động học Neo đậu** | Chỉ ra hai hiện tượng gốc trong `RAW_18`: nhiễu neo/buộc bến (`status = 1, 5` chiếm `39.20%`, `sog = 0` chiếm `35.29%`) và khuyết thuộc tính (`heading 2.58%`, `draft 1.87%`, `width 1.13%`). | `CHARTS/02_missing_and_imputation_flag.png` & `CHARTS/03_sog_vessel_status_raw_vs_prep27.png` |
| **Slide 3.4** | **Kiểm soát Data Drift qua 4 Quý & Tính Ổn định Mô hình** | Chỉ ra phân bố ổn định (`PSI = 0.01752 < 0.1`) và lý do chuyển sang `Expanding Window 3 Folds` giữa `Q1` (Accuracy `100%`) và `Q2-Q4` (Accuracy `70.9% - 72.4%`). | `CHARTS/05_correlation_heatmap_and_target_ranking.png` |

---

## 2. CHI TIẾT NỘI DUNG TỪNG SLIDE, LAYOUT & SPEAKER NOTES

---

### SLIDE 3.1: TỔNG QUAN TÀI SẢN DỮ LIỆU AIS & QUY MÔ 4 QUÝ

#### A. Gợi ý Layout & Thiết kế
- **Bố cục 2 cột (Split 50:50):**
  - Cột trái: Các thẻ chỉ số quy mô (Key Metrics Cards) từ `RAW_18` sang `PREP_27` qua 4 Quý.
  - Cột phải: Biểu đồ phân phối `Target_Hours` toàn dải và phân tầng chân trời (`<= 168h` chiếm `81.21%`, `> 168h` chiếm `18.79%`).

#### B. Nội dung hiển thị trên Slide (Bullet Points)
* **Quy mô Dữ liệu Cấp độ Big Data (`DAMA_26_Dac_Trung`):**
  - **RAW_18 (Dữ liệu thô sau chia quý):** `208,622,888` bản ghi | 18 thuộc tính (`161.30M` Train Q1-Q3 + `47.32M` Test Q4).
  - **PREP_27 (Sau tiền xử lý & đặc trưng):** `96,998,859` bản ghi | 27 thuộc tính (`72.81M` Train Q1-Q3 + `24.19M` Test Q4).
  - **Cấu trúc 4 Quý `PREP_27`:** Q1: `18,486,710` | Q2: `27,906,228` | Q3: `26,413,447` | Q4: `24,192,474` bản ghi.
* **Phân loại Dữ liệu & Nhãn khách quan (Không dùng $\kappa$):**
  - **Structured:** 100% đầu vào mô hình (`RAW_18`, `PREP_27`, `RTMA`) lưu chuẩn Apache Parquet (`schema-on-write`).
  - **Semi-structured & Thô chuyên biệt:** Tệp CSV thô NOAA (`.csv.zst`), `556` tệp JSON metadata/log (`05_Model/`, `06_Results/`), và lưới thời tiết `RTMA` (`GRIB2 + .idx` trước khi bảng hóa). **Khẳng định KHÔNG dùng `Unstructured`.**
  - **Ground Truth `Target_Hours` (hồi quy liên tục):** Tự sinh 100% tất định từ cảm biến AIS (`status == 5.0` & `sog < 0.5` kn, không dùng ETA tự khai báo); vì không gán nhãn thủ công bởi $\ge 2$ người đánh giá nên **không áp dụng hệ số đồng thuận `kappa`**, thay bằng kiểm chứng vật lý (`Consistency = 99.99%`, Spearman $\rho = +0.6229$).

#### C. Speaker Notes (Lời thoại - ~35 giây)
> *"Kính thưa Hội đồng và Thầy Cô, nền tảng thực nghiệm của đồ án được xây dựng trên bộ dữ liệu NOAA AIS 2025 chuẩn hóa. Toàn bộ dữ liệu đầu vào mô hình đều ở dạng có cấu trúc Parquet sau khi chuyển hóa từ CSV thô và lưới khí tượng GRIB2; nhóm dùng các tệp bán cấu trúc JSON cho metadata thực nghiệm và hoàn toàn không sử dụng dữ liệu phi cấu trúc. Từ 208.62 triệu bản ghi RAW_18, pipeline lọc sạch nhiễu neo đậu tạo thành gần 97.00 triệu bản ghi PREP_27, với nhãn Target_Hours tự sinh tất định từ tín hiệu buộc bến thực tế của cảm biến AIS nên không dùng hệ số đồng thuận kappa của gán nhãn thủ công."*

#### D. Đường dẫn tệp hình ảnh minh họa
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/04_target_distribution_full_and_horizons.png`

---

### SLIDE 3.2: KIỂM TOÁN CHẤT LƯỢNG DỮ LIỆU CHUẨN DAMA (6 CHIỀU)

#### A. Gợi ý Layout & Thiết kế
- **Bố cục:** Bên trái là Biểu đồ Radar 6 chiều (`RAW_18` vs `PREP_27`); bên phải là Bảng đối chiếu chuẩn từ `dama_comparison_raw_vs_prep27.csv`.

#### B. Nội dung hiển thị trên Slide
* **Bảng so sánh đối chứng 6 chiều DAMA-DMBOK (`RAW_18` vs `PREP_27`):**

| Khía cạnh DAMA / Tương quan | Tập thô `RAW_18` | Sau Tiền xử lý `PREP_27` | Cải thiện (Delta) |
| :--- | :---: | :---: | :---: |
| **Completeness (Record Non-Cargo)** | 94.70% | **97.39%** | **+2.69%** |
| **Consistency (Kinematic)** | 51.14% | **99.99%** | **+48.84%** |
| **Accuracy (`v_implied >= 1.62 kn`)** | 50.32% | **77.29%** | **+26.96%** |
| **Timeliness (`<= 168h` Window)** | 71.97% | **81.21%** | **+9.24%** |
| **Validity (Physical Rules)** | 49.66% | **97.39%** | **+47.73%** |
| **Uniqueness (`MMSI+Timestamp`)** | 99.66% | **100.00%** | **+0.34%** |
| **Spearman $\rho$ (`Dist_To_Berth_NM`, `Target_Hours`)** | 0.2740 | **0.6229** | **+0.3489 (+127.3%)** |

#### C. Speaker Notes (Lời thoại - ~40 giây)
> *"Để kiểm chứng hiệu quả tiền xử lý, nhóm áp dụng khung kiểm toán 6 chiều DAMA-DMBOK trên bộ 208.62 triệu dòng thô và 97.00 triệu dòng PREP_27. Kết quả ghi nhận Consistency động học tăng từ 51.14% lên 99.99%, Validity tăng từ 49.66% lên 97.39%, Accuracy tăng từ 50.32% lên 77.29%, và Uniqueness đạt tuyệt đối 100% khi khử sạch 718 nghìn dòng trùng lặp. Hệ số tương quan thứ hạng Spearman giữa cự ly tới bến và thời gian còn lại tăng vọt từ 0.274 lên 0.623."*

#### D. Đường dẫn tệp hình ảnh radar
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/01_dama_6_dimensions_raw_vs_prep27.png`

---

### SLIDE 3.3: BÓC TÁCH DỮ LIỆU KHUYẾT & PHÂN TÍCH ĐỘNG HỌC NEO ĐẬU

#### A. Gợi ý Layout & Thiết kế
- **Bố cục 2 cột:** Trái là ma trận khuyết thiếu `RAW_18` -> `PREP_27`; phải là biểu đồ phân bố vận tốc `SOG` và trạng thái hành hải `status`.

#### B. Nội dung hiển thị trên Slide
* **Các trường khuyết chính trong `RAW_18` và mức giảm ở `PREP_27`:**
  - `heading`: **2.58%** (`5.38M` dòng) -> giảm còn **0.83%** (`0.80M` dòng).
  - `draft`: **1.87%** (`3.90M` dòng) -> giảm còn **0.83%** (`0.80M` dòng).
  - `width`: **1.13%** (`2.35M`) -> **1.07%**; `cog`: **0.59%** (`1.22M`) -> **0.0017%**; `sog`: **0.05%** (`94k`) -> **0.00%**.
* **Hiện tượng Nhiễu Tàu Neo Đậu (`status_raw_vs_prep27.csv`):**
  - Trong `RAW_18`, trạng thái buộc bến (`status = 5`: **23.63%**) và neo đậu (`status = 1`: **15.57%**) chiếm tới **39.20%** dữ liệu; `35.29%` bản ghi có `sog = 0.0` kn.
  - Ở `PREP_27`, bộ lọc loại sạch `status 1, 5` về **0.0%**, đưa `status = 0` (đang chạy máy) từ `58.98%` lên **98.67%**.

#### C. Speaker Notes (Lời thoại - ~35 giây)
> *"Phân tích sâu tập RAW_18 cho thấy gần 39.2% bản tin xuất phát từ tàu đang neo hoặc buộc bến và 35.3% có vận tốc bằng 0, đồng thời nhiều trường thân vỏ như mớn nước và hướng mũi tàu bị khuyết do lỗi truyền nhận AIS. Sau bước tiền xử lý PREP_27, các bản tin neo đậu được loại bỏ hoàn toàn, đưa trạng thái tàu đang hành trình lên 98.67% và làm sạch phần lớn các trường động học."*

#### D. Đường dẫn tệp hình ảnh minh họa
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/02_missing_and_imputation_flag.png`
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/03_sog_vessel_status_raw_vs_prep27.png`

---

### SLIDE 3.4: KIỂM SOÁT DATA DRIFT QUA 4 QUÝ & CHIẾN LƯỢC EXPANDING WINDOW

#### A. Gợi ý Layout & Thiết kế
- **Bố cục:** Biểu đồ tương quan đặc trưng kết hợp bảng biến động chất lượng qua 4 Quý và sơ đồ `Expanding Window 3 Folds`.

#### B. Nội dung hiển thị trên Slide
* **Kiểm tra ổn định phân phối & Biến động mùa vụ Q1-Q4:**
  - Chỉ số trôi dạt phân phối đo tại BT5: `PSI = 0.01752 < 0.1` (phân phối tổng thể ổn định).
  - Sự khác biệt giữa Quý 1 (tập huấn luyện nền lọc nhãn chuẩn: `Accuracy = 100.0%`, `Pearson r = +0.75603`) và Q2-Q4 (`Accuracy = 70.90% - 72.41%`, ~`20%` hành trình `> 168h`) tạo thách thức thực tế cho tổng quát hóa.
* **Chiến lược Đánh giá Chuỗi thời gian Nghiêm ngặt (`Expanding Window 3 Folds`):**
  - Fold 1: Train `Q1` -> Eval `Q2` | Fold 2: Train `Q1+Q2` -> Eval `Q3` | Fold 3: Train `Q1+Q2+Q3` -> Eval `Q4`.
  - Lấy mẫu quy chuẩn `2,500` chuyến/quý (`Fit_Rows ≈ 4.05M` ở Fold trung bình, `Eval_Rows ≈ 3.55M`), không rò rỉ tương lai.

#### C. Speaker Notes (Lời thoại - ~30 giây)
> *"Chỉ số trôi dạt phân phối PSI đạt 0.0175, cho thấy dữ liệu năm 2025 ổn định ở mức tổng thể. Tuy nhiên do đặc thù lọc sạch Q1 khác với tập kiểm thử thực tế Q2 đến Q4, nhóm bắt buộc sử dụng giao thức Expanding Window 3 Fold theo trình tự thời gian để đánh giá công bằng năng lực ngoại suy của 7 mô hình Engine v2 mà không xảy ra rò rỉ dữ liệu."*

#### D. Đường dẫn tệp hình ảnh minh họa
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/05_correlation_heatmap_and_target_ranking.png`

---

## 3. CHECKLIST TỔNG HỢP GỬI TRẦN HỒNG LĨNH

| Hạng mục kiểm tra | Trạng thái | Ghi chú kỹ thuật |
| :--- | :---: | :--- |
| **Nội dung 4 slide** | Đầy đủ | Đồng bộ 100% theo `DAMA_26_Dac_Trung` |
| **Speaker notes** | Đầy đủ | Khớp thời lượng thuyết trình ~2 phút |
| **Số liệu DAMA** | Chuẩn 100% | Khớp tuyệt đối với `dama_comparison_raw_vs_prep27.csv` và Chương 3 |
| **Tệp hình ảnh PNG** | Đã sẵn sàng | 100% biểu đồ từ `02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/` |
| **Độ độc lập module** | Hoàn thành | Bàn giao dạng text & asset |
