# ĐẦU VÀO SLIDE THUYẾT TRÌNH - PHẦN 3: TÀI SẢN DỮ LIỆU & ĐO LƯỜNG CHẤT LƯỢNG DAMA

**Người thực hiện bàn giao:** Quách Tuấn Kiệt (MSSV: 24520911) - Data Engineer  
**Người tiếp nhận:** Trần Hồng Lĩnh (Phụ trách Tổng hợp Slide & Báo cáo Thuyết trình)  
**Tài liệu tham chiếu chuẩn hóa:** Chương 3 Báo cáo đồ án, Notebook DAMA `02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung` (`DAMA/dama_comparison_raw_vs_prep27.csv`), `11_Phan_Tich_Bo_Sung_3Seeds/` (`acctempo_diagnostic_summary.csv`, `drift_monitoring_psi_jsd_3seeds.csv` sau RTMA `q1..q4` commit `0d54634`), `Lab3_DS317.R11_Nhom03_DataInventory.xlsx`  
**Thời lượng dự kiến trình bày:** ~2 - 2.5 phút (4 slides, bổ sung AccTEMPO & 5 khoảng rời)

---

## 1. TỔNG QUAN CẤU TRÚC 4 SLIDE PHẦN 3

| Slide | Tiêu đề Slide | Mục tiêu truyền tải | Hình ảnh đính kèm đề xuất |
| :--- | :--- | :--- | :--- |
| **Slide 3.1** | **Tổng quan Tài sản Dữ liệu AIS, 5 Khoảng rời & Quy mô 4 Quý** | Chứng minh quy mô Big Data (`208.62M` `RAW_18` -> `97.00M` `PREP_27`, RTMA `q1..q4.parquet`), bút danh hóa `Vessel_Hash_ID`/`Trip_Hash_ID` và phân bổ **5 khoảng rời (`H1..H4`)**. | `CHARTS/04_target_distribution_full_and_horizons.png` |
| **Slide 3.2** | **Kiểm toán Chất lượng Dữ liệu Chuẩn DAMA (6 Chiều)** | Chứng minh tiền xử lý cải thiện vượt bậc chất lượng dữ liệu: Consistency (`51.14% -> 99.99%`, `+48.84%`), Validity (`49.66% -> 97.39%`, `+47.73%`), Accuracy (`50.32% -> 77.29%`, `+26.96%`). | `CHARTS/01_dama_6_dimensions_raw_vs_prep27.png` |
| **Slide 3.3** | **Bóc tách Dữ liệu Khuyết, Neo đậu & Chẩn đoán AccTEMPO** | Chỉ ra nhiễu neo/buộc bến (`status 1, 5`: `39.20%`) và khẳng định bằng **AccTEMPO (sau RTMA `q1..q4`)**: `V2_Enriched_M3_M4` đạt `M1 = 0.8188` (`S_san = 0.7659`), đối chứng rò rỉ `V3` tụt `S_san = 0.3923`. | `CHARTS/02_missing_and_imputation_flag.png` & `11_Phan_Tich_Bo_Sung_3Seeds/charts/fig8_acctempo_diagnostic_plane.png` |
| **Slide 3.4** | **Giám sát Data Drift (PSI/JSD 97M) & Expanding Window 3 Folds** | 6/6 biến đầu vào `Stable (PSI < 0.10)` toàn tập `97.00M` dòng; `Target_Hours` ở mức `Watch (PSI 0.119-0.150)` do khác biệt Q1 vs Q2-Q4 -> cơ sở dùng `Expanding Window 3 Folds`. | `CHARTS/05_correlation_heatmap_and_target_ranking.png` |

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
* **Phân bổ 5 khoảng rời chuẩn trên `PREP_27` (`96,998,859` dòng) & Bộ Demo bút danh hóa:**
  - `H1_LE_24h` (`[0, 24]h`): **35.93%** | `H2a_24_48h` (`(24, 48]h`): **17.58%** | `H2b_48_72h` (`(48, 72]h`): **10.62%** | `H3_72_168h` (`(72, 168]h`): **17.08%** | `H4_GT_168h` (`> 168h`): **18.79%** (tổng `<= 168h` = **81.21%**).
  - Bộ `demo_sample_3000` (Q4 + RTMA): chia đều **600 dòng (`20.00%`) mỗi khoảng `H1..H4`**, bút danh hóa 100% (`Vessel_Hash_ID`, `Trip_Hash_ID`, 0 cột MMSI/trip_id gốc).
* **Phân loại Dữ liệu & Nhãn khách quan (Không dùng $\kappa$):**
  - **Structured:** 100% đầu vào mô hình (`RAW_18`, `PREP_27`, và sidecar `weather_rtma_2025_sidecar/q1..q4.parquet` + `rtma_sidecar_manifest.json`) lưu chuẩn Apache Parquet (`schema-on-write`).
  - **Semi-structured & Thô chuyên biệt:** Tệp CSV thô NOAA (`.csv.zst`), `2,356` tệp `.json` metadata/tham số/trọng số (`2,342` trong `05_Model/`, `14` trong `06_Results/`; tổng `2,360` tệp `.json` toàn hồ sơ nộp), `config.yaml` của Demo và lưới thời tiết `RTMA` (`GRIB2 + .idx` trước khi bảng hóa). **Khẳng định KHÔNG dùng `Unstructured`.**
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

### SLIDE 3.3: BÓC TÁCH DỮ LIỆU KHUYẾT, NEO ĐẬU & CHẨN ĐOÁN ACCTEMPO

#### A. Gợi ý Layout & Thiết kế
- **Bố cục 2 cột:** Trái là tóm tắt khuyết thiếu / nhiễu neo đậu + bảng **AccTEMPO (sau RTMA `q1..q4`)**; phải là biểu đồ mặt phẳng chẩn đoán **`fig8_acctempo_diagnostic_plane.png`**.

#### B. Nội dung hiển thị trên Slide
* **Nhiễu Neo đậu & Khuyết thiếu (`RAW_18` -> `PREP_27`):**
  - `RAW_18`: trạng thái buộc bến (`status = 5`: **23.63%**) + neo đậu (`status = 1`: **15.57%**) chiếm **39.20%**; `sog = 0` chiếm **35.29%**. `PREP_27` loại sạch về **0.0%**, đưa `status = 0` lên **98.67%**.
  - Giảm khuyết: `heading` (`2.58% -> 0.83%`), `draft` (`1.87% -> 0.83%`), `sog` (`0.05% -> 0.00%`).
* **Chẩn đoán Chất lượng Định hướng Tác vụ AccTEMPO (`acctempo_diagnostic_summary.csv`, sau RTMA `q1..q4`):**
  - `V0_Raw18`: `M1 = 0.7948` (`S_perf = 0.9304`, `S_san = 0.6459` - dưới ngưỡng khỏe `0.75`).
  - `V1_Prep27_Clean`: `M1 = 0.8144` (`S_perf = 0.8490`, **`S_san = 0.7702`** - đạt khỏe).
  - **`V2_Enriched_M3_M4`**: **`M1 = 0.8188 +/- 0.0011`** (`S_perf = 0.8612`, **`S_san = 0.7659`**) - **cao nhất toàn hệ thống** sau khi hoàn thiện RTMA `q1..q4`.
  - `V3_Leak_Control` (đối chứng rò rỉ): `M1 = 0.6320` (`S_perf = 0.9891` nhưng **`S_san = 0.3923`** - phát hiện ngay rò rỉ dữ liệu).

#### C. Speaker Notes (Lời thoại - ~40 giây)
> *"Phân tích sâu RAW_18 cho thấy 39.2% bản tin xuất phát từ tàu neo hoặc buộc bến; PREP_27 loại sạch nhiễu này và đưa trạng thái hành trình lên 98.67%. Để chứng minh chất lượng dữ liệu không đến từ rò rỉ, nhóm áp dụng chẩn đoán AccTEMPO sau đồng bộ RTMA q1 đến q4: V1_Prep27 nâng độ lành mạnh S_san lên 0.7702, và V2_Enriched_M3_M4 đạt điểm tổng hợp M1 cao nhất là 0.8188 trong khi vẫn giữ S_san trên ngưỡng 0.75. Ngược lại, nhánh đối chứng rò rỉ V3 có S_perf ảo 0.9891 nhưng S_san lập tức tụt xuống 0.3923."*

#### D. Đường dẫn tệp hình ảnh minh họa
- `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/charts/fig8_acctempo_diagnostic_plane.png`
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/02_missing_and_imputation_flag.png`
- `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/CHARTS/03_sog_vessel_status_raw_vs_prep27.png`

---

### SLIDE 3.4: KIỂM SOÁT DATA DRIFT QUA 4 QUÝ & CHIẾN LƯỢC EXPANDING WINDOW

#### A. Gợi ý Layout & Thiết kế
- **Bố cục:** Biểu đồ tương quan đặc trưng kết hợp bảng biến động chất lượng qua 4 Quý và sơ đồ `Expanding Window 3 Folds`.

#### B. Nội dung hiển thị trên Slide
* **Giám sát Data Drift (PSI/JSD) toàn tập `96,998,859` dòng (`drift_monitoring_psi_jsd_3seeds.csv`):**
  - **6/6 biến đặc trưng đầu vào** (`sog`, `Dist_To_Berth_NM`, `length`, `width`, `draft`, `Is_Tanker`) đều ở trạng thái **`Stable (PSI < 0.10)`** qua cả 3 cặp `Q1 vs Q2/Q3/Q4` (`sog PSI = 0.0107 - 0.0142`, `Dist PSI = 0.0075 - 0.0251`).
  - Riêng biến mục tiêu **`Target_Hours`** ở mức **`Watch (PSI = 0.1188 - 0.1496, JSD = 0.0146 - 0.0183)`** do sự khác biệt có chủ đích giữa Q1 (`Accuracy = 100.0%`, `Pearson r = +0.75603`) và Q2-Q4 (`Accuracy = 70.90% - 72.41%`, giữ đầy đủ đuôi dài `H4_GT_168h`).
* **Chiến lược Đánh giá Chuỗi thời gian Nghiêm ngặt (`Expanding Window 3 Folds`):**
  - Fold 1: Train `Q1` -> Eval `Q2` | Fold 2: Train `Q1+Q2` -> Eval `Q3` | Fold 3: Train `Q1+Q2+Q3` -> Eval `Q4`.
  - Đánh giá phân tầng trên **5 khoảng rời (`H1..H4`)** + 3 tầng tổng (`All`, `LE_168h`, `GT_168h`) qua 3 seeds (`42, 100, 999`), không rò rỉ tương lai.

#### C. Speaker Notes (Lời thoại - ~30 giây)
> *"Kiểm định trôi phân phối trên toàn bộ 97 triệu bản ghi cho thấy cả 6 biến đầu vào đều ổn định với PSI dưới 0.10. Chỉ riêng biến mục tiêu Target_Hours ở mức Watch 0.12 đến 0.15 do đặc thù Q1 lọc sạch khác với Q2 đến Q4 giữ đầy đủ nhóm hành trình trên 168 giờ; vì vậy nhóm áp dụng giao thức Expanding Window 3 Fold theo trình tự thời gian và đánh giá chi tiết trên 5 khoảng rời để đảm bảo tính khách quan."*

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
