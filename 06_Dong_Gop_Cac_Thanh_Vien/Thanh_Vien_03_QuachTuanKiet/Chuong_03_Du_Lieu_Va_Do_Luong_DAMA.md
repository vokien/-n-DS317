# CHƯƠNG 3: DỮ LIỆU VÀ ĐO LƯỜNG CHẤT LƯỢNG DỮ LIỆU
## (DATA ASSETS & DAMA-DMBOK DATA QUALITY MEASUREMENT)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (UIT - ĐHQG-HCM)
- **Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)
- **Thành viên phụ trách:** **Quách Tuấn Kiệt** (MSSV: **24520911**) - Kỹ sư Dữ liệu & Quản trị Chất lượng DAMA
- **Nguồn số liệu thực chứng chuẩn hóa:** `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/` (`DAMA/dama_comparison_raw_vs_prep27.csv`, `DICTIONARY/`, `CORRELATION/`, `EDA/`) và `Lab3_DS317.R11_Nhom03_DataInventory.xlsx`

---

## LỜI MỞ ĐẦU CHƯƠNG 3

Trong kỷ nguyên khai phá dữ liệu lớn và học máy doanh nghiệp, nguyên lý *"Garbage In, Garbage Out"* khẳng định rằng độ tin cậy và giá trị kinh tế của một hệ thống dự báo phụ thuộc mang tính quyết định vào chất lượng của dữ liệu đầu vào. Đối với bài toán dự báo thời gian hành trình còn lại (`Target_Hours`) và thời điểm cập cảng thực tế (`ata_time`) của tàu biển thương mại, dữ liệu AIS (Automatic Identification System) thu nhận từ sóng vô tuyến VHF có đặc tính dòng dữ liệu thời gian thực quy mô cực lớn nhưng đồng thời ẩn chứa rất nhiều dị thường, nhiễu neo đậu, trùng lặp trạm thu và khuyết thiếu thuộc tính.

Chương 3 này cung cấp báo cáo kiểm toán thực chứng trên **bộ số liệu chuẩn hợp nhất `DS317_02` (`DAMA_26_Dac_Trung`)** cho tài sản dữ liệu NOAA AIS năm 2025 của đề tài, tập trung vào 4 trọng tâm:
1. **Kiểm kê tài sản dữ liệu toàn diện** theo 7 tiêu chí chuẩn mực của học phần DS317.
2. **Từ điển và hồ sơ thống kê chi tiết** cho phiên bản thô sau chia quý (`RAW_18`, `208,622,888` bản ghi) và phiên bản tiền xử lý hoàn chỉnh (`PREP_27`, `96,998,859` bản ghi).
3. **Đo lường chất lượng dữ liệu 6 chiều** theo tiêu chuẩn DAMA-DMBOK / ISO 8000 đối chứng trực tiếp `RAW_18` vs `PREP_27`.
4. **Phân tích biến động chất lượng qua 4 Quý (Data Drift)** năm 2025, làm cơ sở khoa học thiết kế các module lọc dữ liệu (M1), điền khuyết (M2) và tạo đặc trưng (M3).

---

## 3.1. TỔNG QUAN NGUỒN DỮ LIỆU VÀ KIỂM KÊ TÀI SẢN DỮ LIỆU THEO 7 TIÊU CHÍ CHUẨN

Tập dữ liệu nền tảng của đề tài được trích xuất từ Hệ thống Quản lý Duyên hải Hoa Kỳ (Marine Cadastre) do Cục Quản lý Khí quyển và Đại dương Quốc gia Hoa Kỳ (NOAA) phối hợp cùng Cục Quản lý Năng lượng Đại dương (BOEM) và Lực lượng Tuần duyên Hoa Kỳ (USCG) vận hành, bao phủ trọn vẹn 365 ngày của năm 2025 trong vùng biển Hoa Kỳ.

### Bảng 3.1: Bảng kiểm kê tài sản dữ liệu NOAA AIS 2025 theo 7 tiêu chí chuẩn đồ án DS317

| STT | Tiêu chí chuẩn | Câu hỏi kiểm kê cốt lõi | Ngưỡng chuẩn đồ án | Kết quả thẩm định thực chứng (Bộ `DAMA_26_Dac_Trung`) | Đánh giá |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | **Nguồn gốc**<br>*(Provenance)* | Dữ liệu được thu thập từ đâu? Cơ quan nào công bố? Có giấy phép sử dụng hợp pháp không? | Nguồn mở uy tín, công khai, có điều khoản cấp phép rõ ràng cho nghiên cứu học thuật. | • Cơ quan công bố: NOAA & BOEM.<br>• Nền tảng: Marine Cadastre AIS Portal.<br>• Thu thập: Mạng lưới trạm bờ VHF của Tuần duyên Hoa Kỳ (USCG).<br>• Giấy phép: U.S. Public Domain / Open Data Policy. | **ĐẠT** |
| **2** | **Quy mô**<br>*(Volume / Scale)* | Số lượng bản ghi? Số lượng thuộc tính? Chu kỳ quan trắc? | Đủ quy mô chuỗi thời gian lớn cho chia tập theo thời gian. | • Chu kỳ quan trắc: 365/365 ngày năm 2025 (01/01/2025 - 31/12/2025).<br>• Tập thô sau chia quý (`RAW_18`, `SPLIT_POST_QUARTERS`): **208,622,888 bản ghi** (`161,303,132` Train Q1-Q3 + `47,319,756` Test Q4).<br>• Tập tiền xử lý hoàn chỉnh (`PREP_27`): **96,998,859 bản ghi** (`72,806,385` Train Q1-Q3 + `24,192,474` Test Q4). | **ĐẠT** |
| **3** | **Cấu trúc**<br>*(Structure)* | Dữ liệu có cấu trúc không? Định dạng lưu trữ là gì? | Cấu trúc bảng rõ ràng, định dạng tối ưu cho xử lý streaming. | • Dạng dữ liệu: Chuỗi thời gian địa không gian có cấu trúc.<br>• Đơn vị phân tích: Một quan trắc AIS của tàu thương mại tại thời điểm $t$ trong chuyến đi `trip_id`.<br>• Định dạng lưu trữ: Apache Parquet (kiểu PyArrow tối ưu bộ nhớ). | **ĐẠT** |
| **4** | **Nhãn dữ liệu**<br>*(Ground Truth)* | Biến mục tiêu là gì? Cơ chế gán nhãn có khách quan không? | Nhãn khách quan, không dùng ETA tự khai báo để huấn luyện. | • Biến mục tiêu: `Target_Hours = (ata_time - base_date_time) / 3600`.<br>• Nhãn khách quan `ata_time`: Thời điểm buộc bến thực tế (`status == 5.0`, `sog < 0.5` kn).<br>• Tuyệt đối không dùng ETA tự khai báo làm đặc trưng đầu vào hay nhãn. | **ĐẠT** |
| **5** | **Mức hạt dữ liệu**<br>*(Granularity)* | Tần suất lấy mẫu thời gian và không gian? | Phù hợp bài toán hồi quy chuỗi thời gian. | • Tần suất phát sóng AIS động học: 2 - 10 giây/bản ghi khi hành trình.<br>• Dòng dữ liệu được gom nhóm theo từng chuyến đi `trip_id` độc lập theo thời gian. | **ĐẠT** |
| **6** | **Chất lượng vệ sinh**<br>*(Cleanliness)* | Dữ liệu có được kiểm tra và lọc nhiễu/trùng lặp không? | Quy trình tiền xử lý rõ ràng, bảo toàn tính toàn vẹn vật lý. | • Khử trùng lặp 100% (`718,171` dòng trùng đa trạm bờ ở `RAW_18` về `0` ở `PREP_27`).<br>• Loại bỏ hoàn toàn trạng thái neo đậu tĩnh (`status = 1`: 15.57%, `status = 5`: 23.63%) ở `PREP_27`. | **ĐẠT** |
| **7** | **Pháp lý & Đạo đức**<br>*(Privacy / Ethics)* | Dữ liệu có tuân thủ quy định bảo vệ dữ liệu không? | Tuân thủ pháp luật, ẩn danh định danh tàu. | • Dữ liệu AIS công khai theo công ước SOLAS (IMO).<br>• Demo & báo cáo áp dụng cơ chế băm `MMSI` -> `Vessel_Hash_ID`, tuân thủ Luật BV dữ liệu cá nhân 91/2025/QH15 và Luật Dữ liệu 60/2024/QH15. | **ĐẠT** |

---

## 3.2. TỪ ĐIỂN DỮ LIỆU CHUẨN HÓA (DATA DICTIONARY)

Hệ thống từ điển dữ liệu được thống nhất theo **Bộ `DAMA_26_Dac_Trung`**:
- **Tập thô (`RAW_18`):** `208,622,888` bản ghi, 18 thuộc tính trích trực tiếp từ các tệp quý `01_ban_tho_18_thuoc_tinh/q1..q4.parquet`.
- **Tập tiền xử lý (`PREP_27`):** `96,998,859` bản ghi, 27 thuộc tính từ `03_ban_tien_xu_ly_27_thuoc_tinh/q1..q4.parquet` (bổ sung `Dist_To_Berth_NM`, `Area_Proxy`, `Volume_Proxy`, `Is_Tanker`, 4 biến lượng giác `cog_sin/cos`, `heading_sin/cos`, và `imputation_flag`).

### 3.2.1. Thống kê các thuộc tính số & tỷ lệ khuyết thiếu trên `RAW_18` (208,622,888 bản ghi)

### Bảng 3.2: Từ điển và thống kê mô tả các cột chính trong `RAW_18` (`data_dictionary_raw18_full.csv`)

| STT | Tên thuộc tính | Tổng bản ghi | Hợp lệ (`non_null`) | Số ô khuyết | Tỷ lệ khuyết (%) | Min - Max | Mean | Median (P50) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `longitude` | 208,622,888 | 208,622,888 | 0 | 0.0000% | -179.74 - +179.77 | -92.87 | -90.00 |
| 2 | `latitude` | 208,622,888 | 208,622,888 | 0 | 0.0000% | -25.28 - 84.60 | 33.72 | 30.44 |
| 3 | `sog` | 208,622,888 | 208,528,676 | 94,212 | 0.0452% | 0.0 - 99.9 kn | 5.74 kn | 1.80 kn |
| 4 | `cog` | 208,622,888 | 207,401,843 | 1,221,045 | 0.5853% | 0.0 - 359.9 deg | 187.27 | 187.30 |
| 5 | `heading` | 208,622,888 | 203,244,597 | 5,378,291 | 2.5780% | 0.0 - 359.0 deg | 184.58 | 182.00 |
| 6 | `status` | 208,622,888 | 208,436,223 | 186,665 | 0.0895% | 0 - 13 | 1.42 | 0.00 |
| 7 | `vessel_type` | 208,622,888 | 208,622,888 | 0 | 0.0000% | 70 - 89 | 74.44 | 70.00 |
| 8 | `length` | 208,622,888 | 207,744,718 | 878,170 | 0.4209% | 1.0 - 419.0 m | 197.25 m | 190.00 m |
| 9 | `width` | 208,622,888 | 206,273,280 | 2,349,608 | 1.1262% | 2.0 - 61.0 m | 30.65 m | 32.00 m |
| 10 | `draft` | 208,622,888 | 204,720,918 | 3,901,970 | 1.8703% | 0.1 - 22.2 m | 8.55 m | 8.50 m |
| 11 | `cargo` | 208,622,888 | 207,493,445 | 1,129,443 | 0.5414% | 1 - 248 | 74.30 | 71.00 |
| 12 | `berth_lon` | 208,622,888 | 208,622,888 | 0 | 0.0000% | -159.36 - -65.84 | -93.53 | -90.31 |
| 13 | `berth_lat` | 208,622,888 | 208,622,888 | 0 | 0.0000% | 15.84 - 49.69 | 34.34 | 30.71 |
| 14 | `Dist_To_Berth_NM` | 208,622,888 | 208,622,888 | 0 | 0.0000% | 0.0 - 8,398.19 NM | 240.67 NM | 76.17 NM |
| 15 | `Target_Hours` | 208,622,888 | 208,622,888 | 0 | 0.0000% | 0.0 - 2,170.59 h | 182.85 h | 70.16 h |

*(Cùng 3 cột khóa/thời gian không khuyết: `mmsi`, `trip_id`, `base_date_time`, `ata_time`.)*

---

### 3.2.2. Hồ sơ thống kê phiên bản tiền xử lý hoàn chỉnh (`PREP_27` - 96,998,859 bản ghi)

### Bảng 3.3: Thống kê 23 thuộc tính định lượng/cờ trong `PREP_27` (`data_dictionary_prep27_full.csv`)

| STT | Tên thuộc tính | Tổng bản ghi | Khuyết (`missing`) | Tỷ lệ khuyết (%) | Min - Max | Mean | Median (P50) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `longitude` | 96,998,859 | 0 | 0.0000% | -166.64 - -65.00 | -92.26 | -86.00 |
| 2 | `latitude` | 96,998,859 | 0 | 0.0000% | 15.00 - 51.50 | 33.72 | 32.39 |
| 3 | `sog` | 96,998,859 | 0 | 0.0000% | 1.0 - 39.9 kn | 11.11 kn | 11.50 kn |
| 4 | `cog` | 96,998,859 | 1,601 | 0.0017% | 0.0 - 359.9 deg | 190.60 | 187.80 |
| 5 | `heading` | 96,998,859 | 800,981 | 0.8258% | 0.0 - 359.0 deg | 189.05 | 187.00 |
| 6 | `cog_sin` | 96,998,859 | 1,601 | 0.0017% | -1.0 - 1.0 | -0.0481 | -0.0628 |
| 7 | `cog_cos` | 96,998,859 | 1,601 | 0.0017% | -1.0 - 1.0 | 0.0240 | 0.0209 |
| 8 | `heading_sin` | 96,998,859 | 800,981 | 0.8258% | -1.0 - 1.0 | -0.0458 | -0.0698 |
| 9 | `heading_cos` | 96,998,859 | 800,981 | 0.8258% | -1.0 - 1.0 | 0.0226 | 0.0175 |
| 10 | `status` | 96,998,859 | 12,580 | 0.0130% | 0.0 - 13.0 | 0.0748 | 0.00 |
| 11 | `vessel_type` | 96,998,859 | 0 | 0.0000% | 70 - 89 | 74.49 | 71.00 |
| 12 | `length` | 96,998,859 | 377,690 | 0.3894% | 5.0 - 400.0 m | 208.45 m | 199.00 m |
| 13 | `width` | 96,998,859 | 1,042,396 | 1.0746% | 3.0 - 61.0 m | 31.67 m | 32.00 m |
| 14 | `draft` | 96,998,859 | 803,451 | 0.8283% | 0.1 - 22.2 m | 8.86 m | 8.70 m |
| 15 | `cargo` | 96,998,859 | 492,181 | 0.5074% | 1.0 - 207.0 | 74.44 | 71.00 |
| 16 | `berth_lon` | 96,998,859 | 0 | 0.0000% | -159.36 - -65.84 | -93.29 | -90.20 |
| 17 | `berth_lat` | 96,998,859 | 0 | 0.0000% | 15.84 - 49.68 | 34.83 | 32.83 |
| 18 | `Dist_To_Berth_NM` | 96,998,859 | 0 | 0.0000% | 0.0 - 2,300.00 NM | 296.52 NM | 143.82 NM |
| 19 | `Area_Proxy` | 96,998,859 | 1,042,396 | 1.0746% | 36.0 - 24,400.0 m^2 | 7,156.86 | 5,984.00 |
| 20 | `Volume_Proxy` | 96,998,859 | 1,843,279 | 1.9003% | 57.6 - 437,472.0 m^3 | 71,397.69 | 54,764.80 |
| 21 | `Is_Tanker` | 96,998,859 | 0 | 0.0000% | 0 - 1 | 0.3275 | 0.00 |
| 22 | `imputation_flag` | 96,998,859 | 0 | 0.0000% | -1 - 2 | -0.0170 | 0.00 |
| 23 | `Target_Hours` | 96,998,859 | 0 | 0.0000% | 0.0 - 2,146.36 h | 133.51 h | 41.96 h |

*(Bổ sung 4 cột định danh/thời gian không khuyết: `mmsi`, `trip_id`, `base_date_time`, `ata_time`. Lưu ý: ở tập `PREP_27`, Q1 được điền khuyết sạch thân vỏ theo quý huấn luyện, còn Q2-Q4 giữ nguyên bản chất thiếu gốc để tránh rò rỉ dữ liệu và giao cho Module M2 xử lý theo từng fold Expanding Window.)*

---

## 3.3. ĐO LƯỜNG CHẤT LƯỢNG DỮ LIỆU 6 CHIỀU DAMA-DMBOK (`RAW_18` vs `PREP_27`)

Bảng đối chứng chuẩn xác trích xuất từ `DAMA/dama_comparison_raw_vs_prep27.csv`, `dama_raw_overall.csv`, `dama_prep27_overall.csv` và `CORRELATION/target_correlations_raw_vs_prep27.csv`:

### Bảng 3.4: Bảng đối chứng chất lượng dữ liệu 6 chiều DAMA giữa `RAW_18` và `PREP_27`

| STT | Chiều chất lượng DAMA / Chỉ số đo lường | `RAW_18` (`208,622,888`) | `PREP_27` (`96,998,859`) | Mức cải thiện Delta | Nhận xét thực chứng |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1a** | Completeness (Record All) | 94.2348% | **96.9054%** | **+2.6706%** | Vượt ngưỡng chuẩn 95.0% ISO 8000 |
| **1b** | Completeness (Record Non-Cargo) | 94.6955% | **97.3901%** | **+2.6946%** | Khôi phục phần lớn các ô khuyết |
| **1c** | Completeness (Field All) | 99.6181% | **99.6937%** | **+0.0756%** | Độ đầy đủ trường rất cao |
| **1d** | Completeness (Field Non-Cargo) | 99.6269% | **99.7014%** | **+0.0745%** | Ổn định gần tuyệt đối |
| **2a** | **Consistency (Kinematic)** | 51.1433% | **99.9870%** | **+48.8437%** | Loại bỏ nhiễu neo đậu `status 1, 5` & `sog < 1.0` |
| **2b** | Consistency (Operational `<=168h`) | 40.3009% | **81.1977%** | **+40.8968%** | Tập trung mạnh vào khung điều độ 7 ngày |
| **3** | **Accuracy (`v_implied >= 1.62 kn`)** | 50.3233% | **77.2877%** | **+26.9644%** | Q1 đạt 100%, Q2-Q4 giữ thực tế ~70.9 - 72.4% |
| **4a** | Timeliness (2025 Causal) | 99.9575% | **100.0000%** | **+0.0425%** | Không rò rỉ dữ liệu ngoài năm 2025 |
| **4b** | Timeliness (`<= 168h` Window) | 71.9671% | **81.2076%** | **+9.2405%** | Cửa sổ 7 ngày tăng từ 71.97% lên 81.21% |
| **5** | **Validity (Physical Rules)** | 49.6629% | **97.3901%** | **+47.7272%** | Chuẩn hóa toàn bộ dải giá trị hợp lệ |
| **6** | **Uniqueness (`MMSI+Timestamp`)** | 99.6558% | **100.0000%** | **+0.3442%** | Khử sạch `718,171` bản ghi trùng về `0` |
| **-** | **Pearson $r$ (`Dist_To_Berth_NM`, `Target_Hours`) [Full]** | **+0.26336** | **+0.35068** | **+0.08732** | Tương quan tuyến tính tăng 33.16% |
| **-** | **Spearman $\rho$ (`Dist_To_Berth_NM`, `Target_Hours`) [Sample 320k]** | **+0.27402** | **+0.62287** | **+0.34885** | Tương quan thứ hạng tăng **+127.31%** |

### Phân tích cơ chế cải thiện qua dữ liệu thực tế (`status_raw_vs_prep27.csv`, `missing_comparison_raw_vs_prep27.csv`)
1. **Nhiễu tàu neo/buộc bến trong `RAW_18`:** Theo `status_raw_vs_prep27.csv`, trong `208,622,888` dòng thô, tàu đang buộc bến (`status = 5`: `49,290,248` dòng, **23.6265%**) và neo đậu (`status = 1`: `32,482,022` dòng, **15.5697%**) chiếm tổng cộng **39.1962%**, đồng thời có **35.2912%** bản ghi có `sog = 0.0`. Sau lọc ở `PREP_27`, `status = 5` và `status = 1` giảm về `0.0%`, tỷ lệ `status = 0` tăng từ `58.9782%` lên `98.6749%`, giúp `Consistency (Kinematic)` tăng vọt từ `51.1433%` lên `99.9870%`.
2. **Giảm khuyết thiếu ở các cột động học & thân vỏ:** `sog` giảm khuyết từ `94,212` (`0.0452%`) xuống `0`; `cog` giảm từ `1,221,045` (`0.5853%`) xuống `1,601` (`0.0017%`); `heading` giảm từ `5,378,291` (`2.5780%`) xuống `800,981` (`0.8258%`); `draft` giảm từ `3,901,970` (`1.8703%`) xuống `803,451` (`0.8283%`).
3. **Phân rã chân trời `Target_Hours` (`target_horizon_breakdown_raw_vs_prep27.csv`):** Tỷ lệ bản ghi trong khung `<= 168h` (H1-H4) ở `PREP_27` đạt **81.2076%** (`0-24h`: 35.93%, `24-48h`: 17.58%, `48-72h`: 10.62%, `72-168h`: 17.08%), còn nhóm tầm xa `> 168h` chiếm **18.7924%**.

---

## 3.4. PHÂN TÍCH BIẾN ĐỘNG QUA 4 QUÝ NĂM 2025 (DATA DRIFT)

### Bảng 3.5: Chỉ số chất lượng 6 chiều DAMA theo từng Quý của `RAW_18` (`dama_raw_by_quarter.csv`)

| Chỉ số (`RAW_18`) | Quý 1 (Q1) | Quý 2 (Q2) | Quý 3 (Q3) | Quý 4 (Q4) |
| :--- | :---: | :---: | :---: | :---: |
| **Rows** | 57,639,006 | 53,468,044 | 50,196,082 | 47,319,756 |
| **Completeness (Rec All)** | 95.3536% | 93.7445% | 93.6891% | 94.0047% |
| **Consistency (Kinematic)** | 47.2293% | 52.7169% | 53.4302% | 51.7068% |
| **Accuracy (`>= 1.62 kn`)** | 44.9129% | 52.7127% | 53.4819% | 50.8631% |
| **Validity (Physical)** | 46.1791% | 51.1626% | 51.5550% | 50.2050% |
| **Uniqueness** | 99.9600% | 99.9404% | 99.0979% | 99.5553% |
| **Duplicate rows** | 23,065 | 31,845 | 452,832 | 210,429 |

### Bảng 3.6: Chỉ số chất lượng 6 chiều DAMA theo từng Quý của `PREP_27` (`dama_prep27_by_quarter.csv`)

| Chỉ số (`PREP_27`) | Quý 1 (Q1) | Quý 2 (Q2) | Quý 3 (Q3) | Quý 4 (Q4) |
| :--- | :---: | :---: | :---: | :---: |
| **Rows** | 18,486,710 | 27,906,228 | 26,413,447 | 24,192,474 |
| **Completeness (Rec All)** | 99.5418% | 96.3739% | 96.0996% | 96.3835% |
| **Completeness (Rec Non-Cargo)** | **100.0000%** | 96.8968% | 96.4101% | 97.0347% |
| **Consistency (Kinematic)** | **100.0000%** | 99.9916% | 99.9708% | 99.9896% |
| **Accuracy (`>= 1.62 kn`)** | **100.0000%** | 72.3934% | 72.4095% | 70.9036% |
| **Timeliness (`<= 168h`)** | 91.1192% | 78.3791% | 78.5886% | 79.7558% |
| **Validity (Physical)** | **100.0000%** | 96.8968% | 96.4101% | 97.0347% |
| **Uniqueness** | **100.0000%** | **100.0000%** | **100.0000%** | **100.0000%** |
| **Pearson $r$ (`Dist`, `Target`)** | **+0.75603** | +0.33163 | +0.36659 | +0.31305 |

> [!TIP]
> **Ý nghĩa thiết kế Expanding Window từ Q1 đến Q4:**
> 1. Quý 1 (`Q1_PURE`) được lọc chặt theo nhãn huấn luyện (`Accuracy = 100.0%`, `Pearson r = +0.75603`), trong khi các quý Q2, Q3, Q4 giữ lại toàn dải quan trắc hành hải (`Accuracy = 70.90% - 72.41%`, ~20% bản ghi có `Target_Hours > 168h`).
> 2. Sự khác biệt có chủ đích giữa Q1 và Q2-Q4 giải thích lý do phải dùng chiến lược **Expanding Window 3 Folds** (`Q1 -> Q2`, `Q1+Q2 -> Q3`, `Q1+Q2+Q3 -> Q4`) cùng thiết kế **Dual InnerVal (`ValClean` vs `ValCal`)** và đánh giá phân tầng (`All` / `LE_168h` / `GT_168h`) trong Engine v2.
> 3. Chỉ số trôi dạt phân phối đo tại BT5 (`bang_chi_so_troi_du_lieu_psi.csv`) đạt `PSI = 0.01752 < 0.1` (trạng thái ổn định).

---

## 3.5. KẾT LUẬN CHƯƠNG 3 VÀ HÀM Ý CHO PIPELINE 7 MODULE

1. **Tài sản dữ liệu hợp nhất:** Toàn bộ quy trình báo cáo, slide và Web Demo `app.py` dùng chung bộ số liệu duy nhất `DAMA_26_Dac_Trung` (`RAW_18`: `208,622,888` dòng -> `PREP_27`: `96,998,859` dòng).
2. **Bằng chứng định lượng cho các Module tiền xử lý:**
   - **Module M1 (Lọc ngoại lai):** Triệt tiêu nhiễu neo đậu/trôi dạt, nâng `Consistency (Kinematic)` từ `51.14%` lên `99.99%` và `Validity` từ `49.66%` lên `97.39%`.
   - **Module M2 (Điền khuyết):** Khử phần lớn khuyết thiếu tại `heading`, `draft`, `width`, `length` trên các quý mở rộng Q2-Q4 mà không gây rò rỉ tương lai.
   - **Module M3 (Chế tác đặc trưng):** Tăng cường tín hiệu động học tiếp cận bến (`Dist_To_Berth_NM` đạt Spearman $\rho = 0.62287$ trên `PREP_27`), tạo nền tảng cho 7 mô hình Engine v2 (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`).
