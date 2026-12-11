# Dữ Liệu Mẫu Demo, Từ Điển Dữ Liệu & Liên Kết Tập Dữ Liệu Lớn (`04_Data/`)

Thư mục này lưu trữ bộ dữ liệu mẫu chạy Demo/kiểm thử offline tốc độ cao, từ điển dữ liệu đầy đủ 39 thuộc tính (chuẩn `Prep27 + RTMA12`), hồ sơ chất lượng 6 chiều **DAMA-DMBOK**, và liên kết truy cập các tập dữ liệu đầy đủ (> 100 MB) ngoài GitHub.

---

## 1. Bộ Dữ Liệu Mẫu Demo (`demo_sample_3000.csv` & `demo_sample_3000.parquet`)

| Thuộc tính tệp | `demo_sample_3000.csv` | `demo_sample_3000.parquet` |
| :--- | :--- | :--- |
| **Nguồn trích xuất** | Lát cắt kiểm thử sạch **Quý 4/2025** (`2025-10-01` đến `2025-12-31`, lấy mẫu phân tầng từ Q4 + RTMA `test.parquet`, seed `42`) | Cùng nguồn trích xuất (nén `zstd`) |
| **Quy mô & Bút danh hóa** | `3,000` dòng x `39` cột (`1,691` `Vessel_Hash_ID`, `2,476` `Trip_Hash_ID`, `has_raw_mmsi = false`, `has_raw_trip_id = false`, SHA-256 96-bit) | `3,000` dòng x `39` cột (khớp 100% CSV) |
| **Phân tầng thực tế** | `33.27%` Tanker (`Is_Tanker=1`), chia đều 5 khoảng rời (`600` dòng / `20.00%` mỗi nhóm: `H1_LE_24h`, `H2a_24_48h`, `H2b_48_72h`, `H3_72_168h`, `H4_GT_168h`), median `58.36h`, `100.00%` khớp RTMA | Khớp 100% CSV |
| **Dung lượng & SHA-256** | `1,095,352` bytes (`SHA-256: f6129764...877372890`, chi tiết tại `demo_sample_3000_audit.json`) | `395,816` bytes (`SHA-256: dd00a654...c8f0277062`) |
| **Điều kiện chống rò rỉ** | Hoàn toàn thuộc tập `Eval` Quý 4 (không lẫn dữ liệu `Fit` Quý 1-3) | Khớp 100% CSV |

---

## 2. Từ Điển Dữ Liệu 39 Thuộc Tính (`SCHEMA_PREPROCESSED` 27 Cột + `WEATHER_12` Cột)

### 2.1. Phần A - 27 Cột Chuẩn Tiền Xử Lý (`03_ban_tien_xu_ly_27_thuoc_tinh`)

| STT | Tên cột | Kiểu PyArrow | Vai trò (X / ID / Target) | Ý nghĩa nghiệp vụ & Miền giá trị chuẩn (`PREP_27` `96,998,859` dòng) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `mmsi` | `int64` | ID (Cấm đưa vào $X$) | Mã nhận dạng di động hàng hải 9 chữ số |
| 2 | `trip_id` | `string` | ID (Cấm đưa vào $X$) | Định danh chuyến hành trình tách theo cập bến & biên quý |
| 3 | `base_date_time` | `timestamp[us]` | Thời gian (Cấm vào $X$) | Mốc thời gian quan trắc bản tin AIS (UTC, năm 2025) |
| 4 | `longitude` | `float32` | Đầu vào $X$ | Kinh độ WGS84 (`-166.64` đến `-65.00` độ, mean `-92.26`) |
| 5 | `latitude` | `float32` | Đầu vào $X$ | Vĩ độ WGS84 (`15.00` đến `51.50` độ, mean `33.72`) |
| 6 | `sog` | `float32` | Đầu vào $X$ | Vận tốc tức thời trên mặt đất (`1.0` - `39.9` knots, mean `11.11`, missing `0.0%`) |
| 7 | `cog` | `float32` | Góc thô (Bỏ khỏi $X$) | Hướng di chuyển mặt đất (`0.0` - `359.9` độ; missing `0.0017%`; thay bằng `cog_sin/cos`) |
| 8 | `heading` | `float32` | Góc thô (Bỏ khỏi $X$) | Hướng mũi tàu la bàn (`0.0` - `359.0` độ; missing `0.8258%`; thay bằng `heading_sin/cos`) |
| 9 | `cog_sin` | `float32` | Đầu vào $X$ | $\sin(\text{radians}(\text{cog})) \in [-1, 1]$ |
| 10 | `cog_cos` | `float32` | Đầu vào $X$ | $\cos(\text{radians}(\text{cog})) \in [-1, 1]$ |
| 11 | `heading_sin` | `float32` | Đầu vào $X$ | $\sin(\text{radians}(\text{heading})) \in [-1, 1]$ |
| 12 | `heading_cos` | `float32` | Đầu vào $X$ | $\cos(\text{radians}(\text{heading})) \in [-1, 1]$ |
| 13 | `status` | `float32` | Đầu vào $X$ (Rời rạc) | Trạng thái hành hải (`0.0` - `13.0`, đã loại `1.0` neo & `5.0` buộc bến, missing `0.0130%`) |
| 14 | `vessel_type` | `int32` | Đầu vào $X$ (Rời rạc) | Mã loại tàu ITU (`70-89`, mean `74.49`, missing `0.0%`) |
| 15 | `length` | `float32` | Đầu vào $X$ | Chiều dài thân tàu (`5.0` - `400.0` m, mean `208.45`, missing `0.3894%`) |
| 16 | `width` | `float32` | Đầu vào $X$ | Chiều rộng thân tàu (`3.0` - `61.0` m, mean `31.67`, missing `1.0746%`) |
| 17 | `draft` | `float32` | Đầu vào $X$ | Mớn nước tĩnh (`0.1` - `22.2` m, mean `8.86`, missing `0.8283%`) |
| 18 | `cargo` | `float32` | Đầu vào $X$ | Mã hàng hóa (`1.0` - `207.0`, tỷ lệ khuyết `0.5074%`) |
| 19 | `berth_lon` | `float32` | Đầu vào $X$ | Kinh độ bến cập đích (`-159.36` đến `-65.84` độ) |
| 20 | `berth_lat` | `float32` | Đầu vào $X$ | Vĩ độ bến cập đích (`15.84` đến `49.68` độ) |
| 21 | `ata_time` | `timestamp[us]` | Nhãn (Cấm đưa vào $X$) | Mốc thời gian cập bến thực tế (Actual Time of Arrival) |
| 22 | `Dist_To_Berth_NM` | `float32` | Đầu vào $X$ | Cự ly trắc địa Haversine tới bến đích (`0.0` - `2,300.0` NM, median `143.82`) |
| 23 | `Area_Proxy` | `float32` | Đầu vào $X$ | Diện tích mặt boong đại diện $\text{length} \times \text{width}$ (`36` - `24,400` $\text{m}^2$, missing `1.0746%`) |
| 24 | `Volume_Proxy` | `float32` | Đầu vào $X$ | Thể tích thân vỏ đại diện $\text{length} \times \text{width} \times \text{draft}$ (`57.6` - `437,472` $\text{m}^3$, missing `1.9003%`) |
| 25 | `Is_Tanker` | `int32` | Đầu vào $X$ (Rời rạc) | Cờ nhị phân loại tàu (`1`: Tanker `32.75%`, `0`: Cargo `67.25%`) |
| 26 | `imputation_flag` | `int32` | Đầu vào $X$ (Rời rạc) | Cờ đánh dấu điền khuyết (`0`: `97.9848%`, `1`: `0.0296%`, `2`: `0.0852%`, `-1`: `1.9003%`) |
| 27 | `Target_Hours` | `float32` | Biến mục tiêu $y$ | Thời gian hành trình còn lại tới ATA (median `41.96h`, max `2,146.36h`) |

### 2.2. Phần B - 12 Cột Thời Tiết NOAA RTMA 2025 (`weather_rtma_2025_sidecar`, Module M4)

| STT | Tên cột | Kiểu PyArrow | Đơn vị / Giá trị | Ý nghĩa vật lý |
| :-: | :--- | :--- | :--- | :--- |
| 28 | `rtma_domain` | `int8` | `0..4` | `0`: OOG/Missing, `1`: CONUS (`rtma2p5`), `2`: AK, `3`: HI, `4`: PR |
| 29 | `weather_missing_flag` | `int8` | `0` hoặc `1` | Cờ `1` nếu ngoài lưới RTMA hoặc thiếu biến lõi |
| 30 | `rtma_TMP_C` | `float32` | `°C` | Nhiệt độ không khí 2 m (`TMP - 273.15`) |
| 31 | `rtma_DPT_C` | `float32` | `°C` | Nhiệt độ điểm sương 2 m (`DPT - 273.15`) |
| 32 | `rtma_PRES_hpa` | `float32` | `hPa` | Áp suất khí quyển bề mặt (`PRES / 100.0`) |
| 33 | `rtma_VIS_nm` | `float32` | `NM` | Tầm nhìn bề mặt (`VIS / 1852.0`) |
| 34 | `rtma_WIND_knots` | `float32` | `knots` | Tốc độ gió duy trì 10 m |
| 35 | `rtma_GUST_knots` | `float32` | `knots` | Tốc độ gió giật 10 m |
| 36 | `rtma_wdir_sin` | `float32` | `[-1, 1]` | $\sin(\text{radians}(\text{WDIR}))$ |
| 37 | `rtma_wdir_cos` | `float32` | `[-1, 1]` | $\cos(\text{radians}(\text{WDIR}))$ |
| 38 | `rtma_headwind_knots` | `float32` | `knots` | Thành phần gió cản dọc hướng tàu (`+` ngược mũi, `-` xuôi gió) |
| 39 | `rtma_crosswind_knots` | `float32` | `knots` | Thành phần gió ngang mạn tàu (`+` mạn phải, `-` mạn trái) |

---

## 3. Tiêu Chuẩn Chất Lượng Dữ Liệu 6 Chiều DAMA-DMBOK

Bảng đối chiếu chất lượng trích từ [`05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/DAMA/dama_comparison_raw_vs_prep27.csv`](../../05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/DAMA/dama_comparison_raw_vs_prep27.csv) (`RAW_18`: `208,622,888` dòng vs `PREP_27`: `96,998,859` dòng):

| Chiều chất lượng DAMA | Bản thô `RAW_18` (`208.62M` dòng) | Bản sạch `PREP_27` (`97.00M` dòng) | Chênh lệch |
| :--- | :---: | :---: | :---: |
| **1. Tính đầy đủ (Completeness - Record Non-Cargo / Field)** | `94.6955%` / `99.6181%` | `97.3901%` / `99.6937%` | `+2.6946%` / `+0.0756%` |
| **2. Tính nhất quán (Consistency - Kinematic / `<=168h`)** | `51.1433%` / `40.3009%` | `99.9870%` / `81.1977%` | `+48.8437%` / `+40.8968%` |
| **3. Tính chính xác (Accuracy - `v_implied >= 1.62kn`)** | `50.3233%` (`r = +0.26336`, `rho = +0.27402`) | `77.2877%` (`r = +0.35068`, `rho = +0.62287`) | `+26.9644%` |
| **4. Tính kịp thời (Timeliness - Causal 2025 / `<=168h`)** | `99.9575%` / `71.9671%` | `100.0000%` / `81.2076%` | `+0.0425%` / `+9.2405%` |
| **5. Tính hợp lệ (Validity - Physical Rules)** | `49.6629%` | `97.3901%` | `+47.7272%` |
| **6. Tính duy nhất (Uniqueness - `MMSI+Timestamp`)** | `99.6558%` (`718,171` trùng) | `100.0000%` (`0` trùng) | `+0.3442%` |

---

## 4. Liên Kết Bộ Dữ Liệu Đầy Đủ Ngoài GitHub (Kaggle & Google Drive)

Do giới hạn dung lượng tệp của GitHub (`100 MB`), toàn bộ dữ liệu thô (`320,776,922` dòng pre-split / `13.15 GB` nén gốc), `RAW_18` (`208,622,888` dòng sau chia quý), `PREP_27` (`96,998,859` dòng), và sidecar thời tiết RTMA 2025 được lưu trữ tại các nguồn chính thức sau:

- **Dataset NOAA AIS 2025 Full Year (Kaggle Dataset):**
  - `https://www.kaggle.com/datasets/kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng`
  - Đường dẫn mount trên Kaggle Kernel: `/kaggle/input/noaa-ais-2025-full-year-tin-x-l-nn-tng` (hoặc `/kaggle/input/datasets/kienvo134/`)
- **Notebook Tiền xử lý & Baseline tham khảo trên Kaggle:**
  - Tiền xử lý nền tảng: `https://www.kaggle.com/code/kienvo134/t-i-v-x-l-noaa-ais-2025-full-year?scriptVersionId=371126211`
  - Baseline thực nghiệm: `https://www.kaggle.com/code/kienvo134/baseline-th-c-nghi-m`
- **Dataset Thời tiết NOAA RTMA 2025 Sidecar (Kaggle Dataset):**
  - `/kaggle/input/datasets/kienvo134/dataset-noaa-rtma-2025/` (`weather_rtma_2025_sidecar/{train,test}.parquet`)
- **Kho lưu trữ Google Drive dùng chung của Nhóm 03 (theo [`Nhom_03.txt`](../../00_Quan_Ly_Va_Tai_Lieu_Chung/Nhom_03.txt)):**
  - `https://drive.google.com/drive/folders/1o-AYkqTawWejyt4N9J-BupZTDJr6AsP-?usp=sharing`
- **Kaggle Datasets công bố Benchmark 5 Khoảng & M7+ Artifacts (Engine v2.1 - 3 Seeds):**
  - **Dataset 1 - Benchmark 5 khoảng rời (`v2`, 36 cấu hình gốc + 7 biến thể M7+ × 7 mô hình × 8 tầng & 12 strata M7+):**
    `https://www.kaggle.com/datasets/kienvo134/ds317-5horizons-benchmark-3seeds`
  - **Dataset 2 - Trọn bộ M7+ Safe Conformal 3-Seed Full Artifacts (`412` files, `11,282.50 MB`, xác thực SHA-256):**
    `https://www.kaggle.com/datasets/kienvo134/ds317-m7-plus-3seeds-artifacts`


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

