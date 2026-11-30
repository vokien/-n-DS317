# CHƯƠNG 4: THIẾT KẾ VÀ HUẤN LUYỆN MÔ HÌNH KHAI PHÁ DỮ LIỆU

- **Thành viên chủ trì bản thảo:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Phạm vi chương:** Trình bày bài toán dự báo ETA, kiến trúc Engine v2 (2-Pass Rolling Stream), giao thức chia dữ liệu Expanding Window 3 Folds và Dual InnerVal, thiết kế thí nghiệm 7 mô hình và 7 module Ablation (B0, M1-M7), cùng hệ thống độ đo và phân tầng đánh giá. Phần phân tích kết quả thực nghiệm chi tiết (bao gồm M1/M2) được trình bày ở Chương 5.
- **Tài liệu và mã nguồn đối chiếu trực tiếp:**
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/02_Runner_Song_Song_Chinh_Thuc_v2/DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/02_Runner_Song_Song_Chinh_Thuc_v2/DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`
  - `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`
  - `00_Quan_Ly_Va_Tai_Lieu_Chung/Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md`
  - `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_kiem_ke_nguon.md` và `buoc1_b0_m1_m2.csv`

---

## 4.1. Bài toán dự báo ETA

### 4.1.1. Đơn vị dự báo và biến mục tiêu
Bài toán dự báo thời điểm cập cảng của tàu biển (Vessel ETA Prediction) được phát biểu dưới dạng bài toán hồi quy giám sát theo thời gian trên tập bản tin quỹ đạo AIS thương mại (tàu hàng Cargo `vessel_type` 70-79 và tàu dầu Tanker `vessel_type` 80-89).

- **Đơn vị dự báo:** Mỗi bản ghi đầu vào là một bản tin AIS đang hành hải, được định danh duy nhất theo bộ ba `(mmsi, trip_id, base_date_time)` (sau khử trùng lặp), kèm vector đặc trưng trạng thái tàu tại thời điểm quan trắc $t_{\text{obs}} = \text{base\_date\_time}$ (chuẩn UTC). Trong Engine v2, các cột định danh và mốc nhãn (`mmsi`, `trip_id`, `base_date_time`, `ata_time`, `Target_Hours`) bị cấm đưa vào ma trận đặc trưng $X$ nhờ hàm kiểm tra `assert_no_leakage_in_features` (`DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`, Cell 2, danh sách `FORBIDDEN_LEAKAGE_COLS`).
- **Biến mục tiêu (`Target_Hours`):** Thời gian hành trình còn lại (đơn vị: giờ) tính từ thời điểm quan trắc `base_date_time` đến mốc cập bến thực tế `ata_time` của chuyến đi hiện tại `trip_id`.

### 4.1.2. Mốc sự kiện dùng làm nhãn (`ata_time`) và quy tắc tách chuyến (`trip_id`)
Trong mã nguồn tiền xử lý thực chạy (`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`, Cell 4, hàm `run_pass1_and_pass2_from_noaa_blob`), mốc sự kiện làm nhãn và quy tắc tách chuyến được xác định chặt chẽ như sau:

1. **Nhận diện bản tin buộc bến (Pass 1):** Lọc toàn bộ dữ liệu NOAA AIS 2025 theo 5 điều kiện đồng thời:
   - Loại tàu thương mại: `vessel_type` $\in [70, 89]$.
   - Phạm vi địa lý vùng biển Hoa Kỳ: `latitude` $\in [15.0, 75.0]$ và `longitude` $\in [-180.0, -65.0]$.
   - Trạng thái buộc bến: `status == 5.0` (*Moored*).
   - Tốc độ gần như đứng yên: `sog < 0.5` knots.
   - Lấy mẫu làm mịn theo khung `30min` (`base_date_time.dt.floor('30min')`) và khử trùng theo `(mmsi, dt_r)`.
2. **Quy tắc tách sự kiện buộc bến / tách chuyến (`call_id` -> `trip_id`):** Sắp xếp các bản tin buộc bến theo `['mmsi', 'base_date_time']`, tính khoảng cách thời gian `tgap` (giờ) và khoảng cách trắc địa elip WGS84 `dgap` (km, qua hàm `distance_wgs84_np`, Cell 2) giữa 2 bản tin buộc bến liên tiếp của cùng tàu. Một lần cập bến mới (`is_new = True`) được khởi tạo khi thỏa ít nhất một trong 4 điều kiện:
   - `tgap.isna()` (bản tin buộc bến đầu tiên của tàu), hoặc
   - `dgap >= 2.0` km, hoặc
   - `tgap >= 24.0` giờ, hoặc
   - `(tgap >= 8.0) & (dgap >= 0.5)` km.
3. **Tạo danh bạ cập bến (`ata_catalog.parquet`):** Gom nhóm theo `(mmsi, call_id)` để tính:
   - `ata_time = min(base_date_time)`: **mốc bắt đầu buộc bến** (dùng làm nhãn cập cảng thực tế).
   - `atd_time = max(base_date_time)`: mốc kết thúc buộc bến (rời bến).
   - `berth_lon = median(longitude)`, `berth_lat = median(latitude)`: tọa độ cầu bến đích.
   - Lọc nhiễu thoáng qua bằng điều kiện `moored_points >= 2` (ít nhất 2 khung 30 phút buộc bến).
   - Đặt mã chuyến `trip_id = "{mmsi}_{ata_time:%Y%m%d_%H%M}"` và tính mốc rời bến của chuyến liền trước `atd_prev = groupby('mmsi')['atd_time'].shift(1)`.

### 4.1.3. Cách tạo `Target_Hours` và công thức quy đổi sang ETA
- **Gán nhãn xuôi theo thời gian (Pass 2, `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`, Cell 4):** Với từng bản tin hành hải của các tàu có mặt trong `ata_catalog`, hệ thống ghép xuôi bằng `pd.merge_asof(..., by='mmsi', left_on='base_date_time', right_on='ata_time', direction='forward')` để gắn mỗi bản tin vào lần cập bến kế tiếp gần nhất cùng `mmsi`, sau đó tính:
  $$\text{Target\_Hours} = \frac{\text{ata\_time} - \text{base\_date\_time}}{3600}$$
  *(Trong Bước 1 và Bước 3, các bản tin có `base_date_time <= atd_prev` của chuyến liền trước được loại bỏ thông qua `apply_maritime_base_filters` để bảo đảm mỗi bản tin chỉ thuộc đúng hành trình sau khi tàu rời cảng trước đó.)*
- **Công thức quy đổi số giờ dự báo sang mốc thời gian cập cảng ($\widehat{\text{ETA}}$):** Khi mô hình dự báo thời gian còn lại là $\hat{y}$ (giờ) tại thời điểm quan trắc $t_{\text{obs}} = \text{base\_date\_time}$ (UTC), thời điểm cập cảng dự báo được tính theo công thức:
  $$\widehat{\text{ETA}} = t_{\text{obs}} + \hat{y} \text{ (giờ)}$$
  Khi áp dụng khoảng dự báo Conformal Prediction $[L, U]$ ở Module M7, khoảng thời điểm cập cảng tin cậy 90% tương ứng là:
  $$[\widehat{\text{ETA}}_{\text{lower}},\ \widehat{\text{ETA}}_{\text{upper}}] = [t_{\text{obs}} + L,\ t_{\text{obs}} + U]$$

> **[Mục cần nhóm xác nhận - Mốc cập cảng]:** Trong mã nguồn `DS317_01` (Cell 4), nhãn `ata_time` là **mốc tàu bắt đầu buộc bến (`status == 5.0` và `sog < 0.5` kn, tối thiểu 2 khung 30 phút)**, tức *Actual Time of Berthing (ATB)* tại cầu bến chứ không phải thời điểm tàu qua phao hoa tiêu (Pilot Station) hay thả neo chờ bến (`status == 1.0`). Các báo cáo và tài liệu cần thống nhất cách gọi này để tránh nhầm lẫn nghiệp vụ khi giải thích nhóm sai số đuôi dài `GT_168h` (tàu neo chờ bến ngoài khơi).

---

## 4.2. Kiến trúc Engine v2 (2-Pass Rolling Stream)

Hệ thống được thiết kế theo kiến trúc hai tầng tách biệt: **(1) Pipeline tiền xử lý Big Data 2-Pass Rolling Stream** trên toàn bộ dữ liệu NOAA AIS 2025 (365 ngày) nhằm tạo dữ liệu 4 quý thuần túy không rò rỉ, và **(2) Lõi thực nghiệm thống nhất Engine v2** chạy song song trên 2 Runner cho 7 mô hình và 7 module Ablation.

### 4.2.1. Đầu vào, xử lý và đầu ra của từng Pass trong 2-Pass Rolling Stream
*(Nguồn mã nguồn: `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`, Cell 4, Cell 6, Cell 8, Cell 10)*

| Thành phần | Đầu vào (Input) | Xử lý chính (Processing) | Đầu ra (Output) |
| :--- | :--- | :--- | :--- |
| **Pass 1** *(Quét sự kiện buộc bến 365 ngày - Cell 4)* | 365 tệp AIS nén `.zst` theo ngày từ NOAA Azure Blob (`CHUNK_SIZE = 1,500,000`). | Tải cuốn chiếu từng ngày, lọc `vessel_type` 70-89, vùng biển Mỹ, `status == 5.0`, `sog < 0.5` kn; làm mịn `30min`; lưu checkpoint ngày (`moored_YYYY-MM-DD.parquet`) và xóa ngay tệp thô sau khi xử lý; gom cụm `call_id` (`dgap >= 2 km` hoặc `tgap >= 24 h` hoặc `tgap >= 8 h & dgap >= 0.5 km`), giữ `moored_points >= 2`, tính `atd_prev`. | `ata_catalog.parquet` (danh bạ `mmsi`, `trip_id`, `ata_time`, `atd_time`, `atd_prev`, `berth_lon`, `berth_lat`). |
| **Pass 2** *(Gắn nhãn xuôi & Streaming 4 quý - Cell 4, 6, 8, 10)* | 365 tệp AIS nén `.zst` + `ata_catalog.parquet`. | **(a) Gắn nhãn (Cell 4):** Lọc `mmsi` có trong `ata_catalog`, ghép xuôi `pd.merge_asof(..., direction='forward')`, tính `Target_Hours`, lưu `part_raw_*.parquet` -> gộp `noaa_ais_2025_raw_labeled.parquet`.<br>**(b) Phân quý thuần túy (Cell 6):** Khôi phục `atd_prev`, phân loại `Q1_PURE..Q4_PURE`, loại triệt để chuyến vượt biên quý.<br>**(c) Fit tham số Q1 (Cell 8):** Chỉ fit trung vị 3 cấp (`mmsi -> vessel_type -> group -> global`) và `status_mode` trên `Q1_PURE`.<br>**(d) Streaming xuất 12 tệp (Cell 10):** `q1.parquet` điền khuyết sẵn; `q2..q4.parquet` giữ nguyên `NaN` (`imputation_flag` $\in \{0, -1\}$) và không lọc theo `Target_Hours`. | 12 tệp `q1..q4.parquet` cho 3 phiên bản (`01_ban_tho_18_thuoc_tinh`, `02_ban_nen_tang_22_thuoc_tinh`, `03_ban_tien_xu_ly_27_thuoc_tinh`), `noaa_ais_2025_trip_quarter_manifest.parquet`, `q1_imputation_artifacts.json`. |
| **Lõi thực nghiệm Engine v2** *(Runner 1 & Runner 2 - Cell 2, `run_expanding_window_experiment`)* | `03_ban_tien_xu_ly_27_thuoc_tinh/q1..q4.parquet` (`MAX_TRIPS_PER_QUARTER = 2,500`, `SEED = 42`) + `weather_rtma_2025_sidecar` (cho M4). | Tách `Dual InnerVal` theo `trip_id` (`Fit` 85%, `ValClean` + `ValCal` 15%); chạy tuần tự chuỗi `M1 -> M2 -> M3 -> M4 -> M5 -> M6 -> Train/Predict 7 mô hình -> M7 Conformal -> evaluate_horizon_stratified` (`All`, `LE_168h`, `GT_168h`). | Bảng CSV (`*_folds.csv`, `*_summary.csv`, `*_horizons.csv`, `m1_common_rows_comparison.csv`, `*_m7_clusters.csv`), `parameters/*_meta.json`, trọng số `saved_models/` và `detailed_predictions/*.parquet`. |

### 4.2.2. Sơ đồ kiến trúc Engine v2 và điểm kết nối dự kiến với BI Dashboard

```mermaid
flowchart TD
    A["NOAA AIS 2025 Raw 365 ngay (.csv.zst)"] --> B["Pass 1: Quet su kien buoc ben (status=5.0, sog<0.5 kn, 30min)"]
    B --> C["ata_catalog.parquet (trip_id, ata_time, atd_prev, berth_lon/lat)"]
    A --> D["Pass 2: merge_asof forward -> Target_Hours & Raw Labeled 18 cot"]
    C --> D
    D --> E["Pre-Split 4 quy thuan tuy (Q1..Q4_PURE, loai Crossing Trips)"]
    E --> F["Fit dien khuyet tinh chi tren Q1_PURE; Q2..Q4 giu NaN goc"]
    F --> G["03_ban_tien_xu_ly_27_thuoc_tinh/q1..q4.parquet"]
    W["NOAA RTMA 2025 Weather Sidecar (12 bien)"] --> K

    G --> H["Engine v2: Load QUARTER_CACHE (2,500 trips/quy, seed=42)"]
    H --> I["Expanding Window 3 Folds + Dual InnerVal (Fit 85% / ValClean & ValCal 15%)"]
    I --> J["M1 Loc ngoai lai -> M2 Dien khuyet (fit tren Fit) -> M3 Dac trung"]
    J --> K["M4 Ghep thoi tiet RTMA -> M5 Chon loc MI / log1p -> M6 AsymLoss"]
    K --> L["Huan luyen & du bao 7 mo hinh (LGBM, XGB, CatBoost, Bi-LSTM, PatchTST, TFT, ST-GNN)"]
    L --> M["M7 Conformal Prediction (hieu chuan tren ValCal tho)"]
    M --> N["Danh gia 3 tang All / LE_168h / GT_168h & Xuat CSV + Meta + Weights"]

    N -. "Diem ket noi du kien (chua xac minh tich hop)" .-> O["BI Dashboard & Web Demo Streamlit (app.py): Du bao ETA, canh bao rui ro, phan bo cau ben"]
```

> **[Mục cần nhóm xác nhận - Điểm kết nối BI Dashboard]:** Kiểm tra thực tế trong workspace (`DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/` và `07_Demo/`) cho thấy ứng dụng Web Demo/BI Dashboard (`app.py`) **chưa có mã nguồn trong kho lưu trữ hiện tại** (chỉ có `.gitkeep`, `README.md`, `requirements.txt`, `environment.yml`, `dong_bo_ma_nguon.py`, `kiem_dinh_thong_ke_wilcoxon_dm.py`) và hai gói trọng số `runner1_saved_models.zip`, `runner2_saved_models.zip` cũng chưa có trong workspace cục bộ (đã kiểm kê tại Bước 1). Vì vậy, mũi tên nét đứt từ Engine v2 sang BI Dashboard trong sơ đồ trên là **điểm kết nối dự kiến** (dự kiến nạp `parameters/*_meta.json`, trọng số đã lưu và `demo_sample_3000.parquet`), chưa được xác minh tích hợp thực tế.

---

## 4.3. Giao thức chia dữ liệu

### 4.3.1. Expanding Window 3 Folds theo thời gian
Để triệt tiêu rò rỉ thời gian (Temporal Data Leakage) và phản ánh đúng bối cảnh triển khai thực tế (dùng quá khứ dự báo tương lai), Engine v2 áp dụng giao thức **Out-of-Time Expanding Window 3 Folds** định nghĩa trong hằng số `EXPANDING_FOLDS` (`DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb` và `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, Cell 2), lấy mẫu tối đa `MAX_TRIPS_PER_QUARTER = 2,500` chuyến mỗi quý (`SEED = 42`):

| Fold | Tập huấn luyện (`Train_Q`) | Tập đánh giá (`Eval_Q`) | `Fit_Rows` (85% trips, đã lọc sạch) | `ValClean_Rows` (15% trips, Early Stopping) | `ValCal_Rows` (15% trips, hiệu chuẩn thô) | `Eval_Rows` (`B0`, giữ phân phối thô) | `Eval_Trips` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Fold_1** | `Q1` | `Q2` | `1,832,455` | `393,965` | `393,965` | `3,543,951` | `2,500` |
| **Fold_2** | `Q1+Q2` | `Q3` | `4,046,198` | `790,088` | `1,191,102` | `3,632,498` | `2,500` |
| **Fold_3** | `Q1+Q2+Q3` | `Q4` *(Blind Test)* | `6,282,714` | `1,139,475` | `1,738,135` | `3,482,238` | `2,500` |

*(Số liệu quy mô dòng xác minh trực tiếp từ `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/00_baseline_b0_folds.csv` và đối chiếu khớp với `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`, Phần 0.)*

### 4.3.2. Xử lý chuyến đi vượt ranh giới quý
Trong `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb` (Cell 6, Bước 1), trước khi fit bất kỳ tham số nào, hệ thống tính biên thời gian `[min_voyage_time, max_voyage_time]` và `ata_time` của từng `trip_id`. Một chuyến chỉ được gán vào quý thuần túy `Qk_PURE` ($k \in \{1, 2, 3, 4\}$) khi thỏa đồng thời:
- `num_raw_voyage_rows > 0`,
- `min_voyage_time >= Qk_START` và `max_voyage_time < Qk_END`,
- `ata_time >= Qk_START` và `ata_time < Qk_END`.

Toàn bộ các chuyến có hành trình hoặc mốc cập bến vắt ngang biên quý (`CROSSING_Q1_Q2_EXCLUDED`, `CROSSING_Q2_Q3_EXCLUDED`, `CROSSING_Q3_Q4_EXCLUDED`) và chuyến không có quan trắc hành hải (`DROPPED_NO_VOYAGE_OBS`) đều bị loại bỏ hoàn toàn. Quy tắc này khóa giao điểm `trip_id` giữa 4 quý bằng `0`.

> **[Mục cần nhóm xác nhận - Quy tắc tách chuyến và phạm vi trùng tàu (`mmsi`)]:** Việc loại chuyến vượt biên quý khóa giao điểm `trip_id` bằng `0` giữa các quý và giữa `Fit`/`Inner-Val` (`assert overlap == 0` theo `trip_id`). Tuy nhiên, một con tàu (`mmsi`) hoạt động nhiều chuyến trong năm vẫn có thể xuất hiện ở cả tập huấn luyện (quý trước) và tập đánh giá (quý sau) với các `trip_id` khác nhau. Trong `Kế hoạch hoàn thiện` (Phần B mục 1, dòng 78) có câu *"những con tàu hoàn toàn mới trong tương lai mà nó chưa từng gặp"* - nhóm cần diễn đạt chuẩn xác lại là **những chuyến hành trình tương lai hoàn toàn mới (`trip_id` không giao nhau, tách theo thời gian)** thay vì khẳng định 100% `mmsi` chưa từng gặp.

### 4.3.3. Cơ chế tách Validation / Calibration (`Dual InnerVal`)
Trong mỗi fold, hàm `split_train_inner_val_by_trip(df_train, val_trip_ratio=0.15)` (`DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`, Cell 2) thực hiện:
1. Sắp xếp các `trip_id` trong tập train theo `max(ata_time)` tăng dần; chọn `15%` chuyến muộn nhất làm tập `df_val_raw`, `85%` chuyến trước đó làm `df_fit_raw` (kiểm tra `assert len(set(df_fit['trip_id']) & set(df_val['trip_id'])) == 0`).
2. Từ cùng `df_val_raw`, Engine v2 tách thành **hai luồng xác thực song song (`Dual InnerVal`)** trong `run_expanding_window_experiment`:
   - **`df_val_clean = m1.fit_transform_train(df_val_raw)`:** Áp dụng đầy đủ bộ lọc huấn luyện (bao gồm lọc tốc độ ngầm định $v_{\text{implied}} \ge 1.62$ kn), dùng cho **Early Stopping** của GBDT và Deep Learning.
   - **`df_val_cal = m1.transform_eval(df_val_raw)`:** Chỉ áp dụng lọc cảm biến đầu vào (`sog`, `status`, `Dist_To_Berth_NM`, `Target_Hours > 0`), **không lọc theo `implied_speed`** để giữ nguyên phân phối đuôi dài giống tập `Eval`, dùng để **hiệu chuẩn độ rộng khoảng tin cậy Conformal Prediction (M7)**.

### 4.3.4. Dữ liệu dùng để fit tham số tiền xử lý (Zero Leakage)
- **Ở bước tạo dữ liệu 4 quý (`DS317_01`, Cell 8-10):** Các thống kê tĩnh (`q1_imputation_artifacts.json`, `q1_mmsi_medians.parquet`) chỉ được fit trên `Q1_PURE`; các tệp `q2.parquet`, `q3.parquet`, `q4.parquet` giữ nguyên `NaN` gốc.
- **Trong từng fold của Engine v2 (`run_expanding_window_experiment`, Cell 2):** Mọi bộ biến đổi có trạng thái gồm `m2 = m2_cls().fit(df_fit_1)`, `m3 = m3_cls().fit(df_fit_2)`, `m4 = m4_cls().fit(df_fit_3)` (median thời tiết RTMA) và `m5 = m5_cls().fit(df_fit_4)` (điểm Mutual Information) đều **chỉ được `fit` duy nhất trên `df_fit`**, sau đó mới `transform` sang `df_val_clean`, `df_val_cal` và `df_eval`. Riêng ở Runner 1 (Cell 5), cờ `RUN_M2_RECOVER_Q1_NANS = True` gọi `_restore_q1_original_nans` để khôi phục `NaN` gốc của Q1 từ bản thô 18 cột trước khi đánh giá các biến thể điền khuyết M2.

---

## 4.4. Thiết kế thí nghiệm

### 4.4.1. Danh sách 7 mô hình chính thức trong Engine v2
Theo cấu hình thực chạy `ACTIVE_MODELS` trong cả hai notebook Runner (`DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb` và `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, Cell 1), Engine v2 huấn luyện đồng nhất **7 mô hình** thuộc 2 họ thuật toán:

1. **Nhóm Gradient Boosted Decision Trees (3 mô hình, dữ liệu dạng bảng):**
   - `LightGBM`
   - `XGBoost`
   - `CatBoost`
2. **Nhóm Deep Learning chuỗi thời gian và đồ thị không-thời gian (4 mô hình, cửa sổ nhân quả theo chuyến `LazyCausalTripDataset`, `MAX_DL_WINDOWS_PER_SPLIT = 250,000`, `dl_epochs = 15`, `dl_batch_size = 512`):**
   - `Bi-LSTM`
   - `PatchTST`
   - `TFT` (*Temporal Fusion Transformer*)
   - `ST-GNN` (*Spatio-Temporal Graph Neural Network*, đã vá `LayerNorm + Residual` và hoán vị xác định ở Engine v2)

> **[Mục cần nhóm xác nhận - Danh sách 7 thuật toán giữa kế hoạch/README và code]:** Trong `Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md` (Phần D, bảng Chương 2, dòng 134) vẫn ghi 7 thuật toán cũ của giai đoạn BTVN là `(Ridge, RF, ET, LightGBM, XGBoost, CatBoost, MLP)`, và `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/README.md` (dòng 32) có liệt kê nhầm `Random Forest, Ridge`. Nhóm cần cập nhật đồng bộ toàn bộ báo cáo theo đúng 7 mô hình thực chạy `ACTIVE_MODELS` của Engine v2 nêu trên.

### 4.4.2. Ma trận thiết kế Ablation Study (B0 và M1-M7)
Tất cả 13 lượt chạy trên Runner 1 (`B0`, `M1`, `M2`, `M3`) và 13 lượt chạy trên Runner 2 (`M4`, `M5`, `M6`, `M7`) đều sử dụng chung lõi `run_expanding_window_experiment` với **20 đặc trưng chuẩn Baseline** (`BASELINE_20_FEATURES` trong Cell 2).

| Module / Mã | Mục tiêu | Thay đổi kỹ thuật & các biến thể thực chạy | Cấu hình đối chiếu | Độ đo chính | Tính độc lập / kế thừa |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **B0** (`00_Baseline`) | Thiết lập đường cơ sở sạch, không rò rỉ trên 7 mô hình. | 20 đặc trưng cơ sở (`BASELINE_20_FEATURES`), lọc `sog in [1, 40]`, `status not in {1, 5}`, `Dist <= 1800/2300 NM`, lọc `implied_speed >= 1.62 kn` chỉ trên `Train`; loss $L_2$ đối xứng; Conformal toàn cục. | Đường cơ sở chuẩn cho toàn bộ M1-M7. | `MAE_hours`, `RMSE_hours`, `R2`, `AsymCost_w2_5`, `PICP_90_pct`, `MPIW_hours` (`All`/`LE_168h`/`GT_168h`). | Nền gốc (tất cả `m1_cls..m7_cls` ở lớp mặc định). |
| **M1** (`M1_Outlier`) | Lọc nhiễu bước nhảy tọa độ/tốc độ AIS. | 2 biến thể (Runner 1, Cell 4): `m1_a` (`Module1SpeedCap`: loại bước nhảy suy ra $> 45$ kn trong $(0, 60]$ phút) và `m1_b` (`Module1SpeedConsistency`: loại thêm bước nhảy $> 30$ kn và vượt $\max(\text{SOG}_t, \text{SOG}_{t-1}) > 20$ kn). | So với `B0` qua 2 phép riêng: `Eval` (`*_folds.csv`) và `Common_Rows` (`m1_common_rows_comparison.csv`). | `MAE_hours` (`All`/`LE_168h`), `Delta_MAE_Common_hours`, `Eval_Row_Coverage_pct`, `Eval_Trip_Coverage_pct`. | **Độc lập** với M2-M7. Nội bộ: **`m1_b` kế thừa `m1_a`** (`class Module1SpeedConsistency(Module1SpeedCap)`). |
| **M2** (`M2_Impute`) | Cải thiện điền khuyết góc hướng, quỹ đạo và kích thước thân vỏ. | 4 biến thể (Runner 1, Cell 5, `RUN_M2_V0 = False`, `RUN_M2_RECOVER_Q1_NANS = True`): `V1_Solo_Goc` (`Module2_V1_CrossAngle`), `V2_Solo_NoiSuy` (`Module2_V2_TrajInterp`), `V3_Solo_HinhHoc` (`Module2_V3_HullGeometry`), `V4_Full_Combined` (`Module2_V4_FullCombined`). | So trực tiếp với `B0` trên cùng tập Eval (`Delta_N = 0`). | `MAE_hours`, `RMSE_hours`, `R2`, `LE168_MAE_hours`. | **Độc lập** với M1, M3-M7. Nội bộ: `V1`, `V2`, `V3` độc lập; **`V4_Full_Combined` tổ hợp `V1 + V2 + V3`**. |
| **M3** (`M3_Features`) | Tạo đặc trưng vật lý và động học hàng hải. | 6 biến thể (Runner 1, Cell 6): `EXP1_G1` (+7 Berth Kinematics -> 27 feats), `EXP2_G2` (+5 Hydrodynamics -> 25), `EXP3_G3` (+3 Nonlinear ETA -> 23), `EXP4_G4` (+3 Differentials -> 23), `EXP5_G5` (+2 Rolling Stats -> 22), `EXP6_ALL` (gộp 5 nhóm -> 40 feats). | So với `B0` (đóng vai trò `EXP0`, 20 đặc trưng). | `MAE_hours`, `RMSE_hours`, `R2`, `LE168_MAE_hours`, `AsymCost_w2_5`. | **Độc lập** với M1-M2, M4-M7. Nội bộ: `EXP1..EXP5` độc lập; **`EXP6_ALL` tổ hợp cả 5 nhóm**. |
| **M4** (`M4_RTMA`) | Tích hợp dữ liệu ngoại sinh thời tiết NOAA RTMA 2025. | 1 biến thể `RTMA_32` (Runner 2, Cell 3, `Module4RTMAWeatherEnricher`): ghép sidecar theo `(mmsi, trip_id, base_date_time UTC us)`, bổ sung 12 biến khí tượng (`32` đặc trưng), điền khuyết median chỉ trên `df_fit`. | So với `B0` (`20` đặc trưng không có thời tiết). | `MAE_hours`, `RMSE_hours`, `R2`, `AsymCost_w2_5`, `PICP_90_pct` (đặc biệt trên mùa bão Fold 2 Q3). | **Độc lập** trên nền `B0` (không kế thừa M1-M3). |
| **M5** (`M5_Selection`) | Giảm chiều bằng Mutual Information và nén đuôi dài bằng `log1p`. | 5 biến thể (Runner 2, Cell 4, `RUN_M5_B0 = False`): `T1_all20_log1p`, `S1_mi16_raw`, `S2_mi12_raw`, `ST1_mi16_log1p`, `ST2_mi12_log1p` (`make_m5_class`, fit MI trên `df_fit`). | So với `B0` (`20` đặc trưng, `Target_Hours` thô). | `LE168_MAE_hours`, `LE168_R2`, `Within_3h_pct`, `MAE_hours`, `RMSE_hours`. | **Độc lập** trên nền `B0`. Nội bộ: `S1`, `S2`, `T1` độc lập; **`ST1`/`ST2` tổ hợp `S + T`**. |
| **M6** (`M6_AsymLoss`) | Giảm tỷ lệ dự báo sớm (`Underprediction_pct`) và chi phí bất đối xứng. | 6 biến thể quét hệ số $\alpha$ với `loss_type='quad'` (Runner 2, Cell 5, `make_m6_class`): `V0c` ($\alpha=0.0$, `force_custom=True`), `A0.5` ($\alpha=0.5$), `V1` ($\alpha=1.0$), `V2` ($\alpha=1.5$), `A2.0` ($\alpha=2.0$), `V3` ($\alpha=2.5$). | Đối chiếu song song với **`V0c`** (đối chứng cùng nhánh custom objective) và **`B0`**. | `AsymCost_w2_5`, `Underprediction_pct`, `MBE_bias_hours`, `MAE_hours`, `LE168_MAE_hours`. | **Độc lập** trên nền `B0` (6 mức $\alpha$ chạy độc lập, không kế thừa nhau). |
| **M7** (`M7_Intervals`) | Xây dựng khoảng tin cậy thích ứng theo chặng cự ly và loại tàu. | 1 biến thể `M7_Adaptive` (Runner 2, Cell 6, `Module7AdaptiveClusteringIntervals`): giữ nguyên dự báo điểm `B0`, hiệu chuẩn Conformal trên 8 cụm (`4` chặng `Dist_To_Berth_NM`: `<=25`, `25-75`, `75-250`, `>250 NM` $\times$ `2` nhóm `Is_Tanker=0/1`) bằng `df_val_cal`. | So với `B0` (Conformal toàn cục 1 độ rộng chung). | `PICP_90_pct`, `MPIW_hours` (`All`, `LE_168h`, `GT_168h` và phân rã theo `Stage`/cụm trong `*_m7_clusters.csv`). | **Độc lập** trên nền `B0` (không thay đổi dự báo điểm của `B0`). |

**Kết luận về quan hệ kế thừa trong thiết kế thí nghiệm:** Ở cấp độ liên module, toàn bộ 7 module `M1..M7` được thiết kế **độc lập hoàn toàn trên cùng nền `B0`** (nguyên tắc *"cố định 6 module, chỉ bật 1 module"*) để đo đóng góp biên rạch ròi của từng kỹ thuật. Sự kế thừa/tổ hợp chỉ diễn ra **bên trong một số module đơn lẻ** (`m1_b` kế thừa `m1_a`; `V4` tổ hợp `V1+V2+V3`; `EXP6_ALL` tổ hợp `G1..G5`; `ST1/ST2` tổ hợp `S+T`).

---

## 4.5. Phương pháp đánh giá

### 4.5.1. Định nghĩa MAE, quy ước dấu residual và các chỉ số bổ trợ
Toàn bộ 13 chỉ số đánh giá cho từng tầng dữ liệu được cài đặt trong lớp `Module6LossAndAntiBias` (`DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, Cell 2, hằng số `STRATUM_METRIC_KEYS` và phương thức `evaluate_horizon_stratified`).

- **Quy ước dấu sai số (residual):**
  $$e_i = \hat{y}_i - y_i$$
  trong đó $y_i$ là `Target_Hours` thực tế và $\hat{y}_i$ là thời gian còn lại dự báo.
  - Khi $e_i < 0$ ($\hat{y}_i < y_i$): **Dự báo thiếu / Underprediction** - mô hình dự báo thời gian còn lại ngắn hơn thực tế (tức dự báo tàu cập cảng sớm hơn thực tế, hay tàu thực tế đến **muộn hơn** dự báo).
  - Khi $e_i > 0$ ($\hat{y}_i > y_i$): **Dự báo dư / Overprediction** - mô hình dự báo thời gian còn lại dài hơn thực tế (tàu thực tế đến **sớm hơn** dự báo).
- **Sai số tuyệt đối trung bình (MAE):**
  $$\text{MAE} = \frac{1}{N}\sum_{i=1}^{N} |e_i| = \frac{1}{N}\sum_{i=1}^{N} |\hat{y}_i - y_i|$$
- **Các chỉ số bổ trợ cốt lõi trong Engine v2:**
  - `RMSE_hours` $= \sqrt{\frac{1}{N}\sum e_i^2}$, `MedAE_hours` $= \text{median}(|e_i|)$, `R2` $= 1 - \frac{\sum e_i^2}{\sum (y_i - \bar{y})^2}$.
  - `MBE_bias_hours` $= \frac{1}{N}\sum e_i$ (độ chệch trung bình có dấu).
  - `Underprediction_pct` $= 100 \times \frac{1}{N}\sum \mathbb{I}(e_i < 0)$ và `Overprediction_pct` $= 100 \times \frac{1}{N}\sum \mathbb{I}(e_i > 0)$.
  - `Within_3h_pct` $= 100 \times \frac{1}{N}\sum \mathbb{I}(|e_i| \le 3.0)$.
  - `PICP_90_pct` $= 100 \times \frac{1}{N}\sum \mathbb{I}(L_i \le y_i \le U_i)$ và `MPIW_hours` $= \frac{1}{N}\sum (U_i - L_i)$ (cho khoảng dự báo Conformal 90%).

### 4.5.2. Hàm mất mát bất đối xứng M6 và phía sai số bị phạt theo mã nguồn
Trong `Module6LossAndAntiBias` (`DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, Cell 2, các phương thức `numpy_loss`, `torch_loss`, `make_lgb_xgb_objective`), cấu hình thực chạy của Runner 2 sử dụng `loss_type = 'quad'` với tham số phạt $\alpha \in \{0.0, 0.5, 1.0, 1.5, 2.0, 2.5\}$:

$$\mathcal{L}_{\text{M6}}(\hat{y}, y; \alpha) = \frac{1}{N}\sum_{i=1}^{N} w(e_i)\, e_i^2, \quad \text{với } e_i = \hat{y}_i - y_i \text{ và } w(e_i) = \begin{cases} 1 + \alpha & \text{nếu } e_i < 0 \\ 1 & \text{nếu } e_i \ge 0 \end{cases}$$

- **Đạo hàm bậc 1 và bậc 2 cho LightGBM / XGBoost (`make_lgb_xgb_objective`):**
  $$g_i = \frac{\partial \ell_i}{\partial \hat{y}_i} = 2\, w(e_i)\, e_i, \qquad h_i = \frac{\partial^2 \ell_i}{\partial \hat{y}_i^2} = 2\, w(e_i)$$
- **PyTorch (4 mô hình Deep Learning, `torch_loss`):** Dùng trực tiếp `w = torch.where(err < 0.0, 1.0 + alpha, 1.0)` và tối ưu `(w * err**2).mean()`.
- **Độ đo chi phí bất đối xứng chuẩn hóa (`AsymCost_w2_5`):** Được tính cố định với trọng số $w = 2.5$ (tương ứng $\alpha = 1.5$) trên mọi thí nghiệm B0 và M1-M7:
  $$\text{AsymCost}_{w=2.5} = \frac{1}{N}\sum_{i=1}^{N} w_{2.5}(e_i)\, e_i^2, \quad w_{2.5}(e_i) = \begin{cases} 2.5 & \text{nếu } e_i < 0 \\ 1.0 & \text{nếu } e_i \ge 0 \end{cases}$$
- **Phía sai số bị phạt theo mã nguồn:** Hệ thống phạt nặng phía **$e_i = \hat{y}_i - y_i < 0$ (`Underprediction`)**, tức trường hợp **mô hình dự báo thời gian còn lại ngắn hơn thực tế (dự báo tàu cập cảng sớm hơn thực tế / tàu thực tế đến muộn hơn dự báo)**. Về mặt điều độ cảng, sai số này khiến cảng bố trí sẵn cầu bến và đội bốc xếp nhưng tàu chưa tới kịp, gây lãng phí thời gian chờ nhàn rỗi của nhân công và thiết bị cẩu bãi.

> **[Mục cần nhóm xác nhận - Dấu phạt của M6 trong tài liệu kế hoạch và nhánh `CatBoost Expectile`]:**
> 1. **Khác biệt diễn đạt giữa code và `Kế hoạch hoàn thiện`:** Trong `Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md` (Phần B mục 4, dòng 93) viết *"phạt nặng trường hợp dự báo tàu đến sớm gấp w=2.5 lần so với tàu đến trễ, vì tàu đến sớm sẽ khiến cảng chưa kịp bố trí cầu bến, công nhân cẩu bãi nhàn rỗi..."*. Câu này đang ghép hai vế có chiều vật lý ngược nhau: theo code (`err = y_pred - y_true < 0`) và `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` (dòng 388), hệ thống phạt **dự báo sớm (`y_pred < y_true`, tàu thực tế đến muộn hơn dự báo)** gây nhàn rỗi cầu bến/nhân công; không phải "tàu thực tế đến sớm khiến chưa kịp bố trí cầu bến". Nhóm cần thống nhất đúng một cách diễn đạt khớp với công thức code ở Chương 4, Chương 5 và Slide.
- **Nhánh `CatBoost Expectile` trong `train_and_predict_model` (`Runner 2`, Cell 2):**
  - *Thiết kế hàm mục tiêu trong mã nguồn:* Khi chạy M6 (`loss_type == 'quad'`), CatBoost không dùng custom `(grad, hess)` mà quy đổi `tau = (1.0 + asym_alpha) / (2.0 + asym_alpha)` và truyền hàm mục tiêu dựng sẵn `loss_function = f'Expectile:alpha={tau:.6f}'`.
  - *Quan sát riêng từ CSV kết quả (cần tách khỏi định nghĩa hàm mục tiêu):* Trong `runner2_master_summary.csv` (và Bảng 2.6 của `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`), khi tăng $\alpha$ từ `0.0` lên `2.0`, riêng CatBoost lại có `MBE` âm hơn (`-96.51h -> -107.24h`), `Underprediction_pct` tăng (`53.47% -> 55.91%`) và `AsymCost_w2_5` tăng (`+7.68%`), trái ngược với 6 mô hình còn lại. Điều này gợi ý quy ước dấu của `Expectile:alpha` trong CatBoost có thể ngược chiều (`1 - tau` thay vì `tau`) - cần nhóm xác nhận trước khi luận giải sâu ở Chương 5.

### 4.5.3. Phân tầng đánh giá `All` / `LE_168h` / `GT_168h` và 3 nhóm nghiệp vụ trong `LE_168h`
1. **Phân tầng 3 lớp được cài đặt chính thức trong Engine v2 (`evaluate_horizon_stratified`, Cell 2):**
   - **`All` (Toàn cục):** Toàn bộ bản tin trên tập `Eval` (trung bình `3,552,895.7` dòng/fold ở `B0`, `100%`), giữ nguyên phân phối thô nhằm bảo đảm đánh giá không cắt cúp (Zero Truncation Bias).
   - **`LE_168h` ($y_{\text{true}} \le 168\text{h}$, tương đương $\le 7$ ngày):** Tầng tác nghiệp cốt lõi trong điều độ cảng biển, chiếm trung bình **`78.6101%`** tập `Eval` (trung bình `2,791,993.3` dòng/fold).
   - **`GT_168h` ($y_{\text{true}} > 168\text{h}$):** Nhóm hành trình đuôi dài (tàu neo đậu/chờ bến kéo dài ngoài khơi hoặc chạy nhiều chặng dài ngày), chiếm trung bình **`21.3899%`** tập `Eval` (trung bình `760,902.3` dòng/fold).

2. **Ba nhóm chân trời nghiệp vụ bên trong tầng `LE_168h` (quy ước đề xuất cho phân tích chuyên sâu):**
   Theo định hướng nghiệp vụ điều độ cảng biển trong `Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md` (Phần A mục 2.4), tầng `LE_168h` được phân rã tiếp thành 3 nhóm chân trời:
   - **Nhóm Siêu ngắn hạn / Cận cảng (`< 24h`):** Giai đoạn tàu tiếp cận phao số 0, luồng hoa tiêu và khu vực chờ bến; phục vụ điều phối hoa tiêu, tàu lai dắt (tugboat) và khóa lịch cầu bến tức thời.
   - **Nhóm Ngắn hạn / Duyên hải (`24h - 72h`):** Giai đoạn tàu chạy ven bờ tiến vào vùng nước cảng; phục vụ lập kế hoạch giải phóng bãi container, điều động ca kíp cẩu giàn STS và xe/sà lan trung chuyển.
   - **Nhóm Trung hạn / Ngoài khơi (`72h - 168h`):** Giai đoạn tàu hành trình ngoài biển mở, chịu tác động mạnh từ thời tiết/hải lưu (RTMA); phục vụ hoạch định khung giờ cập bến (*berth window*) tổng thể và kiểm soát rủi ro phạt lưu tàu (*demurrage*).

> **[Lưu ý xác minh mã nguồn - Ranh giới 24h và 72h]:** Kiểm tra trực tiếp mã nguồn `DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb` và `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb` xác nhận **Engine v2 hiện chưa cài đặt ranh giới phân tầng `24h` và `72h`** trong `evaluate_horizon_stratified` (code chỉ tách 3 tầng `All`, `LE_168h` và `GT_168h`; hằng số `24.0` duy nhất trong Runner chỉ là trần kẹp khoảng thời gian `dt_h` của Module M3, còn `72.0` không xuất hiện trong mã nguồn). Do đó, 3 nhóm `< 24h`, `24h - 72h`, `72h - 168h` trong mục này được ghi nhận là **quy ước phân rã nghiệp vụ đề xuất**, cần tính toán bổ sung từ dữ liệu dự báo cấp dòng (`detailed_predictions/*.parquet`) trên Kaggle ở các bước phân tích Chương 5 và kiểm định thống kê.
