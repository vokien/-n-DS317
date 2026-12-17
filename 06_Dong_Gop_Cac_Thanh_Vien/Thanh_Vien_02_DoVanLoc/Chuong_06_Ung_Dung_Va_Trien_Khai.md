# Chương 6: Ứng dụng, Triển khai và Giám sát vận hành

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Lớp `DS317.R11` - Nhóm `03`)
- **Thành viên phụ trách:** Đỗ Văn Lộc (MSSV: `24520977` - TV02), tích hợp mục Đánh giá Rủi ro, Thiên lệch & Tuân thủ Pháp lý từ Nguyễn Hữu Bảo Lộc (MSSV: `24520983` - TV05).
- **Nguồn đối chiếu chính thức:** `Thanh_Vien_02_DoVanLoc/app.py`, `config.yaml`, `Demo_User_Flow.drawio`, `Dac_Ta_Use_Case_Web_Demo.md`, `Kien_Truc_Du_Lieu_Lon_Va_BI.md` (TV01), `drift_monitoring_psi_jsd_3seeds.csv`, `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md` (TV05).

---

## 6.1. Kiến trúc triển khai và Tích hợp hệ thống doanh nghiệp

### 6.1.1. Tích hợp từ Pipeline Dữ liệu lớn đến tầng Phục vụ (`Serve`)
Hệ thống dự báo ETA tàu biển được thiết kế theo mô hình **Delta / Lakehouse mô phỏng qua các tầng lưu trữ cột Apache Parquet (Medallion Architecture)**:
1. **Tầng `Bronze` (`RAW_18` & RTMA sidecar):** Thu thập và giải nén cuốn chiếu `320,776,922` bản tin AIS thô (`1.5M` dòng/chunk) thành `208,622,888` dòng `RAW_18`, đồng bộ dữ liệu thời tiết lưới NOAA RTMA 2025.
2. **Tầng `Silver` (`PREP_27` - `96,998,859` dòng):** Thực thi bộ tiền xử lý `2-Pass Rolling Stream` gồm làm sạch ngoại lai vật lý (`M1`), điền khuyết 3 cấp (`M2`), tách chuyến nhân quả theo quý thuần (`Q1..Q4_PURE`), sinh đặc trưng thủy động lực (`M3`), thời tiết biển (`M4`) và lịch sử chuỗi ngắn hạn (`M8_C10`).
3. **Tầng `Gold` (`Engine_v2_1_3Seeds` & Model Registry):** Lưu trữ trọng số đã huấn luyện từ Kaggle (`Fold 3`, `Seed 42`) dưới định dạng chuẩn `.cbm` (`CatBoost`), `.json` (`XGBoost`), `.txt` (`LightGBM`), `.joblib` (preprocessor M2/M8 và các bộ hiệu chuẩn `M7+`, trong đó bộ riêng cho mô hình triển khai là `m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`), cùng các bảng tổng hợp thực nghiệm `benchmark_5horizons`, `shap_3m`, `acctempo`, `drift_monitoring_psi_jsd_3seeds.csv` và `EXP27_SUMMARY.md`.
4. **Tầng `Serve` (Web Demo `app.py` & Lớp ngữ nghĩa BI):** Giao diện Streamlit nạp trực tiếp tập dữ liệu mẫu `demo_sample_3000.parquet` (hoặc tệp AIS mới do điều phối viên tải lên), áp dụng **chung một hàm biến đổi đặc trưng 57 cột (`M3 + M4 + M8`)** trong `components/model_inference.py` nhằm loại bỏ hoàn toàn nguy cơ lệch logic (`code drift`) giữa lúc huấn luyện và lúc triển khai thực tế.

### 6.1.2. Ánh xạ mô hình dữ liệu Kho BI (`Star Schema`)
Theo mô hình hóa đa chiều Kimball tại `Kien_Truc_Du_Lieu_Lon_Va_BI.md`, dữ liệu phục vụ bảng điều độ và thống kê đội tàu được tổ chức xoay quanh bảng sự kiện **`Fact_Voyage_ETA_Dispatch`** (độ hạt: `1` bản tin quan trắc của `1` chuyến tàu tại `base_date_time`) liên kết với 5 bảng chiều:
- `Dim_Time`: Thông tin thời gian bản tin (`quarter`, `month`, `day_of_week`, `hour_of_day`, cờ mùa đông `is_winter_q4`).
- `Dim_Vessel`: Thông tin tàu đã bút danh hóa (`Vessel_Hash_ID`, nhóm tàu `70-79` / `80-89`, kích thước `length`, `width`, `draft`, `Area_Proxy`, `Volume_Proxy`).
- `Dim_Berth_Voyage`: Thông tin chuyến đi bút danh hóa (`Trip_Hash_ID`), tọa độ bến đích (`berth_lon`, `berth_lat`), bến được phân bổ (`Berth_Assigned`) và khung giờ (`Horizon_Group`).
- `Dim_Weather_RTMA`: 12 biến khí tượng bề mặt quanh vị trí tàu (`rtma_WIND_knots`, `rtma_GUST_knots`, `rtma_headwind_knots`, `rtma_crosswind_knots`, `rtma_VIS_nm`, `rtma_PRES_hpa`).
- `Dim_Model_Experiment`: Siêu dữ liệu cấu hình mô hình (`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p)`), biến thể và số lượng đặc trưng (`57`).

---

## 6.2. Thiết kế Ứng dụng Web Demo Điều độ Cầu bến (`app.py`)

### 6.2.1. Tinh gọn hướng người dùng (2 Tab tác nghiệp chính)
Để bám sát luồng công việc thực tế của **Điều phối viên cầu bến**, Web Demo được tinh gọn thành cấu trúc **2 tab chức năng cốt lõi** (loại bỏ các bảng kiểm toán kỹ thuật phức tạp khỏi giao diện mặc định và chỉ mở khóa khi bật công tắc `Chế độ Kỹ thuật` ở cuối thanh bên):

1. **Thanh bên (`Sidebar` - Bộ lọc & Cấu hình chung):**
   - **Chọn nguồn dữ liệu AIS:** Dùng mặc định `demo_sample_3000.parquet` (`3,000` dòng, `39` cột, `1,691` tàu `Vessel_Hash_ID`, `2,476` chuyến `Trip_Hash_ID`, phân bổ cân bằng `600` bản ghi cho mỗi khung trong 5 khung giờ rời) hoặc tải lên tệp `.csv`/`.parquet` mới.
   - **Chọn tàu theo dõi & Khu bến:** Chọn trực tiếp mã tàu bút danh hóa (`VSL-...`) và chọn cấu hình cụm bến (`Cảng 2 Bến` hoặc `Tổ hợp 4 Bến chuyên dụng`).
   - **Tổ hợp suy luận khóa cứng duy nhất (Nguyên tắc số 5):** Mã nguồn `config.yaml` và `components/model_inference.py` khóa duy nhất tổ hợp 1-checkpoint **`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Safe Conformal`** (`Thực nghiệm 27 - EXP27_SUMMARY.md`: trung bình 3-Seed Fold 1-3 đạt `0-24h MAE = 4.138 / 3.379 / 3.295h`, `LE_168h MAE = 20.876 / 19.600 / 20.272h`; trọng số triển khai Seed 42 Fold 3 đạt `H1_LE_24h MAE = 3.264h`, `MedAE = 1.397h`, `Within_3h = 66.63%`, `LE_168h MAE = 20.209h`, `R2 = 0.2534`), kèm tùy chọn bật/tắt `Biên an toàn thực tế (7 ngày tới)` (so sánh với `E0 M7 Adaptive` và `M7+ E4 Asym Norm` khi bật `Chế độ Kỹ thuật`).
     - *Lý do lựa chọn thay cho hai ứng viên Đợt 24 (`xgb_tpe_macro_hours` và `cat_tpe_disagreement_grouped_mix`):* Trong bảng tổng hợp `Đợt 24` (`tong_hop_mae_full.md`), `cat_tpe_disagreement_grouped_mix` dẫn đầu `LE_168h` toàn cục (`19.840 / 18.671 / 19.690h` ở Fold 1-3) nhưng là phương án trộn đa checkpoint (`short_hours`, `macro_hours`, `mae_log` theo quy tắc bất đồng `Val_Cal`), làm tăng độ phức tạp nạp/suy luận nhiều tệp và có `0-24h MAE` cao hơn (`5.183 / 4.272 / 4.122h`). Trong nhóm 1-checkpoint, `xgb_tpe_macro_hours` dẫn đầu chỉ số gộp `LE_168h` (`20.022 / 19.382 / 19.989h`) nhờ tối ưu mốc dừng `macro_hours` trên các khung trung hạn, nhưng lại chịu sai số lớn hơn ở khung cận cảng `[0, 24]h` (`5.312 / 5.009 / 4.599h`). Vì tác nghiệp điều độ cầu bến trên Web Demo ưu tiên độ chính xác trực tiếp ở khung `[0, 24]h` để gọi hoa tiêu (`-3h`) và chốt tổ công nhân bốc xếp, Nhóm trưởng và TV02 thống nhất chốt **`CatBoostRegressor (Quantile:alpha=0.5, target=log1p)`** (Thực nghiệm 27) để giảm `0-24h MAE` xuống `3.295h` ở Fold 3 (thấp hơn `xgb_tpe_macro_hours` `1.304h`), giữ `LE_168h` sát nút (`20.272h`), đảm bảo kiến trúc 1-checkpoint gọn nhẹ (`1.24 MB`) và tích hợp bộ hiệu chuẩn `M7+` riêng biệt (`m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`).
2. **Tab 1 - `Điều độ Cầu Bến` (Quy trình 4 bước):**
   - **Bước 1 (Kiểm tra tàu đang chọn):** Hiển thị 4 thẻ KPI trực quan (*Dự kiến cập bến*, *Khung giờ an toàn 90%*, *Lịch tàu đã đăng ký*, *Trạng thái lịch `XANH`/`VÀNG`/`ĐỎ`*) và khuyến nghị hành động tức thời (giữ bến, báo hoa tiêu, hoặc dời khung bến). Hệ thống gắn banner minh bạch ghi rõ `Pred_Hours` và khung an toàn 90% được tính từ mô hình AI thật, còn `Lịch tàu đã đăng ký` / `Self_Reported_Offset_h` (`rng(42)`) là tham số mô phỏng minh họa.
   - **Bước 2 (Lịch cầu bến & Phát hiện trùng giờ):** Biểu đồ Gantt theo trục thời gian còn lại tới cập bến (vạch đứng 0h, 24h, 48h, 72h), thanh khung an toàn 90%, cảnh báo `⚠️` khi khoảng cách 2 tàu chung bến `< 4.0` giờ và bộ lọc theo 5 khung giờ rời.
   - **Bước 3 (Tổng hợp thiệt hại & Danh sách hành động):** Biểu đồ tròn tỷ lệ tàu `Đúng lịch` / `Cần lưu ý` / `Trễ nhiều`, ước tính tổng rủi ro chi phí nhàn rỗi (`Est_Idle_Cost_USD`) theo đơn giá tham chiếu `ILWU 56.85 USD/giờ/người` và phí lưu tàu điều chỉnh được, kèm nút tải danh sách khuyến nghị `.csv`.
   - **Bước 4 (Đánh giá hiệu quả điều độ thực tế):** Đối chiếu khi dữ liệu có cột `Target_Hours` thông qua 4 chỉ số cảng (*Cảng chờ tàu*, *Cập bến đúng lịch %*, *Đúng giờ đón hoa tiêu %*, *Tàu neo chờ bến*).
3. **Tab 2 - `Thống kê Đội tàu` (Quy trình 3 bước + Chế độ Kỹ thuật):**
   - **Bước 1 (Tổng quan & 5 khung giờ):** Đếm theo từng tàu duy nhất (`Vessel_Hash_ID`, bản tin mới nhất) và cho phép chuyển đổi nổi bật giữa 2 nút nguồn phân loại: **`Đội tàu hiện tại (Dự báo ETA)`** và **`Đội tàu hiện tại (Thực tế AIS)`**, hiển thị 5 thẻ + biểu đồ cột cho 5 khoảng rời đóng bên phải (`[0, 24]` giờ, `(24, 48]` giờ, `(48, 72]` giờ, `(72, 168]` giờ, `> 168` giờ).
   - **Bước 2 (Bản đồ cụm cảng đích):** Tự động đặt tâm vào cụm cảng đích và tự động tính mức zoom phù hợp quanh khu vực cảng (`height = 560px`), phân biệt Tàu hàng (`70-79`) và Tàu dầu (`80-89`), kèm tùy chọn mở rộng tầm nhìn `Toàn tuyến ngoài khơi`.
   - **Bước 3 (Yếu tố ảnh hưởng mạnh nhất):** Xếp hạng tầm quan trọng đặc trưng và biểu đồ tương quan Cự ly - Thời gian còn lại (với mốc `24h`, `48h`, `168h`). Khi bật `Chế độ Kỹ thuật`, tab bổ sung các bảng đối chứng chính thức từ `benchmark_5horizons`, `wilcoxon_summary`, `shap_3m` và `m7_plus_bang_chung_cai_thien`.

### 6.2.2. Đặc tả Use Case và Luồng sử dụng (`Demo_User_Flow.drawio`)
Toàn bộ tương tác được đặc tả đầy đủ theo chuẩn phân tích nghiệp vụ 13 trường trong `Dac_Ta_Use_Case_Web_Demo.md` (`.docx`) và mô hình hóa trực quan bằng sơ đồ UML Use Case + User Flow đơn sắc trong `Demo_User_Flow.drawio`:
- `UC-1.1`: Nạp dữ liệu tàu, chọn tàu (`VSL-...`) và cấu hình khu bến (`2` hoặc `4` bến).
- `UC-1.2`: Kiểm tra dự báo ETA, khung an toàn 90% và cảnh báo lệch lịch cho tàu đang chọn (Bước 1 Tab 1).
- `UC-1.3`: Xem biểu đồ Gantt cầu bến, phát hiện trùng giờ (`< 4h`), ước tính chi phí rủi ro USD và xuất `.csv` (Bước 2 & 3 Tab 1).
- `UC-1.4`: Đối chiếu 4 chỉ số hiệu quả điều độ thực tế (Bước 4 Tab 1).
- `UC-2.1`: Thống kê đội tàu duy nhất theo 5 khung giờ (chuyển đổi ETA vs Thực tế AIS) và quan sát bản đồ cảng tự động zoom (Tab 2).

### 6.2.3. Kiến trúc luồng xử lý suy luận trực tuyến (`Inference Flow`)
Khi người dùng chọn nguồn dữ liệu ở `app.py`, luồng xử lý bên dưới thực hiện tuần tự 4 bước chuẩn xác định (`deterministic`):
1. **`prepare_ais_dataframe()` (`components/data_loader.py`):** Chuẩn hóa kiểu `base_date_time`/`ata_time`, đảm bảo có cột `Vessel_Hash_ID` (bút danh hóa nếu dữ liệu mới nạp còn cột thô), phân loại `Vessel_Group` và gán `Horizon_Group` theo 5 khoảng rời nếu có `Target_Hours`.
2. **`preprocess_features()` (`components/model_inference.py`):** Dò cột chuyến (`_resolve_trip_col` hỗ trợ cả `trip_id` lẫn `Trip_Hash_ID`), sắp xếp nhân quả theo chuyến và thời gian để tính `20` đặc trưng `M3`, `12` đặc trưng `RTMA` (`M4`), `5` đặc trưng chuỗi quá khứ `M8_C10` (`sog_lag_1`, `sog_roll_mean_5`, `sog_roll_std_5`, `closing_speed_past`, `eta_kinematic_prior`) và gán cụm hành trình GMM/scaler từ `preprocessors.joblib`.
3. **`predict_eta_hours()`:** Nạp `CatBoostRegressor` (`Quantile:alpha=0.5`) từ tệp trọng số `combined_modules_c3_quantile_log_Fold_3_CatBoost.cbm`, dự đoán theo không gian `log1p` và biến đổi ngược `expm1` (kèm ngưỡng sàn vật lý `>= 0.25` giờ).
4. **Hiệu chuẩn Conformal `M7+` (`compute_conformal_bounds()`):** Nạp bộ hiệu chuẩn riêng cho phần dư Quantile (`m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`), tính xác suất neo/chậm (`p_dwell`) từ bộ phân lớp phụ trợ và tính biên `[Conformal_Lower_h, Conformal_Upper_h]` 90% thích ứng theo nhóm tàu và chặng hành trình (kiểm chứng trên `demo_sample_3000.parquet` đạt `MAE 0-24h = 3.36h`, `MAE <= 168h = 24.65h`, độ phủ `M7+ E4_Asym_Norm` trên `<= 168h` đạt `95.83%` với thời gian suy luận ~`200 ms`).

### 6.2.4. Lý giải chênh lệch sai số giữa các ngày gần cảng và xa cảng trong vận hành
Trong thực nghiệm và trên giao diện vận hành, sai số tuyệt đối trung bình (`MAE`) ở các khung xa cảng (`(24, 48]`, `(48, 72]`, `(72, 168]` và `> 168` giờ) lớn hơn nhiều lần so với khung gần cảng (`[0, 24]` giờ, chỉ khoảng `3.3 - 4.3` giờ) do 4 nguyên nhân trực tiếp:
- **Sai số tuyệt đối tăng tỷ lệ thuận với độ lớn của ETA:** `MAE` đo bằng giờ tuyệt đối; cùng một mức sai số tương đối khoảng `40% - 50%` (`WAPE`), tàu chỉ còn `10` giờ vào bến sẽ lệch khoảng `4` giờ, còn tàu cách cảng `5` ngày (`120` giờ) tất yếu lệch khoảng `50 - 60` giờ.
- **Biến cố ngoài dữ liệu AIS tích lũy theo thời gian:** Ở khung `[0, 24]` giờ, tàu đã vào luồng tiếp cận cảng, quãng đường ngắn và vận tốc ổn định nên dễ dự báo. Ngược lại, khi còn cách cảng `2 - 7` ngày hoặc hơn `7` ngày, tàu có thể gặp gió bão giữa biển, giảm tốc tiết kiệm nhiên liệu (slow steaming), ghé cảng trung gian hoặc phải neo chờ bến đột xuất; các biến cố tương lai này chưa xuất hiện trong bản tin AIS tại thời điểm dự báo.
- **Phương sai đuôi dài và hiện tượng neo chờ (`> 168` giờ):** Nhóm hành trình dài ngày có phân phối thời gian lệch phải mạnh do tàu neo chờ dài hạn hoặc đổi lịch khai thác, tạo ra mức bất định nội tại lớn không thể triệt tiêu hoàn toàn chỉ từ dữ liệu AIS.
- **Hiệu ứng khuếch đại của phép biến đổi `log1p` - `expm1`:** Huấn luyện trên thang `log1p(ETA)` giúp mô hình nén sai số rất sắc ở vùng gần cảng (`[0, 24]` giờ, phục vụ gọi hoa tiêu và tổ bốc xếp), nhưng khi biến đổi ngược `expm1`, cùng một độ lệch nhỏ trên thang log sẽ bị nhân lớn hơn nhiều lần ở các mốc ETA xa.

Vì bản chất trên, trong thực tế điều độ, người vận hành sử dụng dự báo điểm kết hợp khoảng an toàn `M7+` để chốt nhân công và cầu bến ở tầm gần (`[0, 24]` giờ và `(24, 48]` giờ), còn các khung xa (`(72, 168]` giờ và `> 168` giờ) chỉ dùng để theo dõi sớm lưu lượng đội tàu và lập kế hoạch dự phòng dài hạn.

---

## 6.3. Giám sát Vận hành, Chế độ lỗi và Cơ chế Tái huấn luyện

Để bảo đảm mô hình duy trì độ tin cậy khi triển khai dài hạn trước biến động thời tiết mùa vụ và lưu lượng cảng, hệ thống áp dụng kế hoạch giám sát bám sát `BT4 - Kế hoạch giám sát mô hình.docx` và kết quả `drift_monitoring_psi_jsd_3seeds.csv`:

### 6.3.1. Kết quả giám sát Trôi dữ liệu thực nghiệm (`PSI` & `JSD` trên `97.00M` dòng)
| So sánh giai đoạn | Đặc trưng giám sát | `PSI` | `JSD` | Ngưỡng & Trạng thái | Nhận định vận hành |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `Q1_Q3_TrainFull` vs `Q4_TestFull` | `sog` (vận tốc) | `0.0049` | `0.0006` | `Stable (< 0.10)` | Phân bố tốc độ toàn đội tàu giữ ổn định vào Q4 |
| `Q1_Q3_TrainFull` vs `Q4_TestFull` | `Dist_To_Berth_NM` | `0.0115` | `0.0014` | `Stable (< 0.10)` | Phân bố cự ly tiếp cận bến ổn định |
| `Q1_Q3_TrainFull` vs `Q4_TestFull` | `Target_Hours` | `0.0040` | `0.0005` | `Stable (< 0.10)` | Không có dịch chuyển đột biến giữa Train gộp và Test Q4 |
| `Q1_Full` vs `Q4_Full` | `Target_Hours` | `0.1188` | `0.0146` | `Watch (0.10 - 0.25)` | Phản ánh biến thiên mùa vụ tự nhiên từ mùa xuân (`Q1`, mean `63.80h`) sang mùa đông (`Q4`, mean `145.22h`), là lý do bắt buộc dùng Expanding Window |
| `Q1_Q3_TrainFull` vs `Q4_TestFull` | `length`, `width`, `draft`, `Is_Tanker` | `0.0001 - 0.0073` | `<= 0.0009` | `Stable (< 0.10)` | Cơ cấu đội tàu thương mại ổn định qua các quý |

### 6.3.2. Giám sát 4 Chế độ lỗi (`F1-F4`) và Ngưỡng cảnh báo
| Mã lỗi | Tên chế độ lỗi | Dấu hiệu nhận diện trong vận hành | Khuyến nghị hành động xử lý |
| :---: | :--- | :--- | :--- |
| **`F1`** | **Rò rỉ thời gian & nguồn gốc** *(Temporal/Target Leakage)* | `MAE` ở khung xa (`72-168h`) giảm bất thường; chỉ số `AccTEMPO S_san` giảm sâu trong khi `S_perf` tăng ảo (như mẫu kiểm chứng `V3_Leak_Control`: `S_perf = 0.9891`, `S_san = 0.3923`). | Kiểm tra nghiêm giao thức `as-of` timestamp, cấm dùng biến tổng hợp toàn trình trong Feature Store, chạy kiểm toán tự động trước mỗi lần đóng gói mô hình. |
| **`F2`** | **Suy giảm chất lượng AIS & Lỗi cảm biến** *(Data Quality / Sensor Failures)* | Tỷ lệ khuyết thiếu `sog`, `draft`, `heading`, `rtma_*` tăng đột biến (`weather_missing_flag > 20%`, thiếu tọa độ bến `> 5%`); xuất hiện giá trị phi vật lý (`sog = 102.2`, `heading = 511`); mất tín hiệu liên tục `> 2` giờ. | Kích hoạt bộ lọc miền vật lý `M1`, gắn cờ cảnh báo trên giao diện điều độ để cảnh giác với độ bất định cao ở các tàu bị gián đoạn tín hiệu. |
| **`F3`** | **Trôi phân phối dữ liệu & khái niệm** *(Data Drift & Concept Drift)* | `PSI > 0.25` trên `Dist_To_Berth_NM` hoặc `sog`; tỷ lệ bao phủ thực tế `PICP_90` giảm xuống `< 85%`; hoặc sai số `LE_168h MAE > 25.0h` / `Underprediction_pct > 45.0%`. | Nếu Data Drift: cập nhật bộ chuẩn hóa (`Scaler`/`M8`) và tập huấn luyện cửa sổ mới. Nếu Concept Drift (nghẽn cảng/bão mùa): bổ sung biến mật độ luồng tàu quanh cảng và kích hoạt Retrain. |
| **`F4`** | **Nhãn nhiễu & Mất cân bằng tầng** *(Label Noise & Imbalance)* | Bản ghi `ata_time` mâu thuẫn logic trước lúc qua phao số 0; tỷ trọng nhóm tàu `> 168h` vượt `25%` hoặc thay đổi cơ cấu tàu hàng/tàu dầu mạnh làm lệch `MAE` chung. | Cách ly nhãn nhiễu khỏi tập tính KPI giám sát và tập Retrain; theo dõi tách biệt theo `5` khoảng rời (`H1..H4`) và cân bằng trọng số mẫu (`sample_weight`). |

### 6.3.3. Chiến lược Tái huấn luyện (`Retraining Strategy`)
Hệ thống triển khai 3 cơ chế tái huấn luyện bổ trợ lẫn nhau:
1. **Tái huấn luyện định kỳ theo cửa sổ trượt (`Scheduled Rolling Retrain`):** Định kỳ hằng quý (`Q+1`), bổ sung dữ liệu quý mới đã kiểm định sạch theo nguyên tắc `Zero-Leakage` (`80/10/10` theo `Trip_Hash_ID`) để cập nhật bộ đặc trưng `M8`, trọng số `C3_Full_Log1p` và bộ hiệu chuẩn `M7+` nhằm thích ứng với biến động mùa vụ (đặc biệt giai đoạn bão mùa đông `Q4`).
2. **Tái huấn luyện kích hoạt theo ngưỡng (`Drift-Triggered Retrain`):** Tự động gửi cảnh báo và khởi chạy quy trình tái huấn luyện ngay khi phát hiện đồng thời hoặc đơn lẻ: `PSI >= 0.25`, `PICP_90 < 85.0%` trong 7 ngày liên tiếp, hoặc `LE_168h MAE > 25.0h`.
3. **Đánh giá Đối chứng Song song (`Champion - Challenger Shadow Deployment`):** Mô hình mới huấn luyện (`Challenger`) phải chạy song song ở chế độ ẩn trên dữ liệu thực tế mới nhất và vượt mô hình đang chạy (`Champion`: `C3_Full_Log1p + CatBoostRegressor Quantile:alpha=0.5` + `E4_Asym_Norm`) cả về `H1_LE_24h` / `LE_168h MAE`, `Underprediction_pct` lẫn chi phí `Exp_Berth_Cost_USD` (được kiểm chứng bằng Wilcoxon Holm `p < 0.05`) trước khi hoán đổi tệp trọng số trong `config.yaml`.

---

## 6.4. Rủi ro, Thiên lệch thuật toán và Tuân thủ Pháp lý *(Tổng hợp từ tài liệu TV05)*

Phần đánh giá dưới đây được đối chiếu từ tài liệu chuyên đề `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md` do Nguyễn Hữu Bảo Lộc (TV05) biên soạn:

### 6.4.1. Đánh giá rủi ro và thiên lệch thuật toán (`Bias & Safety`)
- **Con người làm trung tâm (Luật Trí tuệ nhân tạo số 134/2025/QH15, Điều 4):** Hệ thống Web Demo chỉ đóng vai trò gợi ý thời điểm cập bến và khoảng tin cậy hỗ trợ lập lịch; quyền ra quyết định chốt bến và điều động hoa tiêu thuộc hoàn toàn về điều phối viên con người.
- **Minh bạch năng lực và giới hạn (Thông tư 05/2026/TT-BKHCN):** Báo cáo và giao diện công khai rõ sự khác biệt sai số giữa vùng điều độ `LE_168h` (`MAE ~ 20.9h`) và toàn tập có đuôi dài `> 168h` (`MAE > 106h`), cũng như tách biệt minh bạch giữa đầu ra AI thật (`Pred_Hours`) và tham số mô phỏng kịch bản (`Self_Reported_Offset_h`).
- **Thiên lệch phạm vi dữ liệu:** Mô hình chỉ được huấn luyện trên dữ liệu lãnh hải Hoa Kỳ cho tàu hàng (`70-79`) và tàu dầu (`80-89`). Không được áp dụng suy rộng trực tiếp cho cảng biển Việt Nam, tàu khách hay tàu cá khi chưa qua bước hiệu chuẩn lại trên dữ liệu địa phương (`domain adaptation`).
- **An toàn hàng hải:** Mô hình chỉ phục vụ lập kế hoạch nguồn lực bờ (shore-side berth planning), tuyệt đối không kết nối điều khiển tự động phương tiện và không dùng cho mục đích điều hướng an toàn hàng hải.

### 6.4.2. Tuân thủ pháp luật Việt Nam và điều kiện dữ liệu NOAA
1. **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP:** Dù dữ liệu AIS tàu thương mại chủ yếu gắn với pháp nhân vận tải và không chứa thông tin cá nhân thuyền viên, MMSI vẫn tiềm ẩn rủi ro truy xuất liên kết gián tiếp với chủ sở hữu cá nhân. Nhóm giảm thiểu triệt để rủi ro bằng cách **loại bỏ hoàn toàn cột `mmsi` và `trip_id` thô** trong bộ dữ liệu phát hành `demo_sample_3000` (từ phiên bản cập nhật có `has_raw_mmsi = false`, `has_raw_trip_id = false`), thay thế bằng mã **`Vessel_Hash_ID`** và **`Trip_Hash_ID`** (bút danh hóa chuẩn SHA-256 cắt ngắn trên tập công khai).
2. **Luật Dữ liệu 60/2024/QH15:** Dữ liệu AIS/RTMA là dữ liệu mở từ nước ngoài hợp pháp theo Điều 23 khoản 1; chất lượng dữ liệu được kiểm chứng đối xứng với 6 tiêu chí Điều 12 khoản 1 thông qua quy trình DAMA-DMBOK 6 chiều (Chương 3).
3. **Thông tư 49/2026/TT-BGDĐT & Quyết định 851/QĐ-ĐHCNTT:** Toàn bộ mức độ hỗ trợ của công cụ AI trong mã nguồn, tài liệu và thực nghiệm đều được công bố minh bạch trong `Ban_Khai_Bao_Su_Dung_AI.md/.docx`.
4. **Điều kiện sử dụng dữ liệu NOAA (Hoa Kỳ):** Sản phẩm sử dụng dữ liệu công khai phi thương mại và thực hiện ghi nguồn chuẩn mực ở chân trang ứng dụng cùng tài liệu kèm theo:
   > *Dữ liệu AIS: NOAA Office for Coastal Management và Bureau of Ocean Energy Management, AIS Vessel Traffic Data 2025, MarineCadastre.gov. Dữ liệu thời tiết: NOAA NCEP, Real-Time Mesoscale Analysis (RTMA), NOAA Open Data Dissemination. Dữ liệu đã được nhóm xử lý; NOAA không bảo trợ và không chịu trách nhiệm về sản phẩm này. Không sử dụng cho mục đích hàng hải.*
