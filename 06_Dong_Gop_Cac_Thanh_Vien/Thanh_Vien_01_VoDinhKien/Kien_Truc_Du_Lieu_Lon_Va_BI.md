# KIẾN TRÚC DỮ LIỆU LỚN VÀ BUSINESS INTELLIGENCE (BƯỚC 2 - CHƯƠNG 2 & CHƯƠNG 5)

- **Thành viên phụ trách:** Võ Đình Kiên (MSSV: `24520893`, Nhóm trưởng `DS317.R11` - Nhóm 03)
- **Mục đích tài liệu:** Chuẩn hóa trọn vẹn **Bước 2: Kiến trúc dữ liệu lớn và BI** theo [DS317_Yeu_cau_noi_dung_do_an.pdf](../../DS317_Yeu_cau_noi_dung_do_an.pdf) và giáo trình DS317 (Chương 2, Chương 5), sẵn sàng tích hợp trực tiếp vào **Chương 2** (Kiến trúc Dữ liệu Lớn), **Chương 5** (Kho dữ liệu chiều, KPI & BI Dashboard theo cấu trúc học phần; liên kết sang Chương 6 Web Demo) và **Slide Phần 4 / Phần 9**.
- **Nguồn đối chiếu chính thống trong kho lưu trữ:**
  - Tiền xử lý Big Data: [`DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb)
  - Lõi thực nghiệm Engine v2.1 (3 Seeds): [`03_Notebook_Tach_Le_Tung_Module/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/README.md) & [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md)
  - Kết quả Gold & DAMA: [`experiment_log.csv`](../../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/experiment_log.csv), [`dama_comparison_raw_vs_prep27.csv`](../../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/DAMA_26_Dac_Trung/DAMA/dama_comparison_raw_vs_prep27.csv), [`bang_chi_so_troi_du_lieu_psi.csv`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/Ket_Qua_Thuc_Nghiem/bang_chi_so_troi_du_lieu_psi.csv)
  - Quy đổi ROI & Đề xuất BT1: [`Huong_Dan_Doc_Mo_Hinh_ROI.md`](../Thanh_Vien_06_LeSyLiem/roi_model/Huong_Dan_Doc_Mo_Hinh_ROI.md), [`DS317.R11_Nhom03_DeXuat.docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/DS317.R11_Nhom03_DeXuat.docx)
  - Web Demo Streamlit: [`app.py`](../Thanh_Vien_02_DoVanLoc/app.py) & [`demo_sample_3000.parquet`](../../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.parquet)

---

## 1. Sơ Đồ Kiến Trúc Dữ Liệu Lớn 7 Thành Phần & Bảng Công Nghệ (Chương 2)

Theo bài giảng Chương 2 môn DS317 (*Kiến trúc dữ liệu lớn*), hệ thống xử lý dữ liệu lớn chuẩn hóa theo luồng **7 thành phần** nối tiếp (`Data Sources -> Ingest -> Store -> Process -> Enrich -> Serve -> Business Users`), bao trùm bởi hai trục xuyên suốt là **Điều phối (`Orchestration`)** và **Quản trị & Giám sát Chất lượng Dữ liệu (`Data Governance & DAMA DQ Monitoring`)**.

```mermaid
flowchart LR
    S["1. Data Sources\n- NOAA AIS 2025 (365 .csv.zst, 320.78M dong)\n- NOAA RTMA 2025 GRIB2 (Thoi tiet bien)"] --> I["2. Ingest\n- Tai cuon chieu theo ngay (chunk 1.5M)\n- Giai nen zstandard & ghep RTMA sidecar"]
    I --> ST["3. Store (Lakehouse Medallion Parquet)\n- Bronze: RAW_18 (208.62M) + RTMA sidecar\n- Silver: Base_22 / PREP_27 (97.00M)\n- Gold: Engine_v2_1_3Seeds, DAMA_26, ROI, Model Registry"]
    ST --> P["4. Process (2-Pass Rolling Stream)\n- Pass 1: Loc buoc ben (status=5.0, sog<0.5 kn)\n- Pass 2: merge_asof gan Target_Hours\n- Tach Q1..Q4_PURE, Fit dien khuyet chi tren Q1"]
    P --> E["5. Enrich & Analyze (Engine v2)\n- M1-M7 + 7 mo hinh (LGBM, XGB, CatBoost, Bi-LSTM, PatchTST, TFT, ST-GNN)\n- Tree SHAP, Wilcoxon/DM/Bootstrap, ROI Excel"]
    E --> SV["6. Serve (Semantic & App)\n- Star Schema Gold Layer (Fact + 5 Dim)\n- Streamlit 4-Tab App (app.py) + Plotly\n- Trong so Fold 3 (.cbm, .json, .txt)"]
    SV --> BU["7. Business Users\n- Dieu do vien Cau ben (Chot lich -48h)\n- Hoa tieu / Tau lai (-3h)\n- Quan ly Khai thac Cang (Ca ILWU 12 nguoi)"]

    G["Data Governance & Quality Monitoring\n(DAMA 6 chieu, assert zero-leakage, PSI, But danh hoa MMSI)"] -.-> I
    G -.-> ST
    G -.-> P
    G -.-> E
    G -.-> SV
    O["Orchestration\n(Kaggle Pipelines DS317_01 -> Engine v2.1 (49 Exports) -> SHAP/Wilcoxon/ROI)"] -.-> P
    O -.-> E
```

### Bảng Công Nghệ Theo Từng Tầng Kiến Trúc

| Tầng kiến trúc (7 thành phần) | Công nghệ triển khai thực tế trong Đồ án (`DS317.R11 Nhóm 03`) | Lớp Medallion / Artifact tương ứng | Giải pháp Công nghiệp tương đương *(Tham chiếu Slide Chương 2)* | Vai trò trong bài toán ETA Cảng biển |
| :--- | :--- | :--- | :--- | :--- |
| **1. Data Sources** *(Nguồn dữ liệu)* | Cổng MarineCadastre (`NOAA / USCG`), `NOAA RTMA 2025` | Nguồn ngoài tổ chức (`CSV.zst`, `GRIB2`) | Cảm biến IoT hàng hải, Kafka telemetry, API khí tượng | Cung cấp `320,776,922` bản tin AIS 365 ngày (`Structured`) và lưới thời tiết biển 12 biến |
| **2. Ingest** *(Thu thập)* | Python streaming download (`requests`, `zstandard`), đọc cuốn chiếu theo `CHUNK_SIZE = 1,500,000` dòng/ngày | Nạp theo lô từng ngày vào tầng `Bronze` | Apache NiFi, Airbyte, Azure Data Factory / Event Hubs | Tránh tràn RAM/ổ đĩa (OOM) trên Kaggle khi giải nén `81.5 GB` / `320.78M` dòng |
| **3. Store** *(Lưu trữ)* | **Apache Parquet** (nén Snappy) phân vùng theo 4 quý (`Q1..Q4`), Manifest JSON & Model Registry (`.cbm`, `.json`, `.txt`, `.joblib`) | `Bronze` (`RAW_18`) -> `Silver` (`PREP_27`) -> `Gold` (`Engine v2.1 3-Seed`, `DAMA_26`) | Object Storage (`ADLS Gen2` / `S3` / `MinIO`) + **Delta Lake** / Apache Iceberg | Lưu trữ dạng cột nén cao, chỉ đọc đúng cột cần thiết (`column pruning`), tách biệt compute và storage |
| **4. Process** *(Xử lý)* | `Pandas`, `PyArrow`, `NumPy` (`DS317_01` 2-Pass Rolling Stream, `distance_wgs84_np`, `merge_asof`) | `Bronze` -> `Silver` (`Q1..Q4_PURE`, Zero Leakage) | **Apache Spark**, Databricks, AWS Glue / EMR | Khử nhiễu cảm biến, tách chuyến `trip_id`/`ata_time` (ATB), loại bỏ chuyến vượt biên quý |
| **5. Enrich** *(Làm giàu & AI)* | `Engine v2.1 3-Seed` (`LightGBM`, `XGBoost`, `CatBoost`, `PyTorch` Bi-LSTM/PatchTST/TFT/ST-GNN), `SHAP`, `SciPy`/`Statsmodels`, `openpyxl` | `Silver` -> `Gold` (`303` dòng `experiment_log`, `21,924` kiểm định Wilcoxon, `M7+`, `ROI 3-Seed`) | Databricks ML / SageMaker, **MLflow**, Feature Store | Thực thi `M1-M8` + `C0-C3` 3 Seeds, hiệu chuẩn Conformal `M7+`, kiểm định thống kê & quy đổi USD |
| **6. Serve** *(Phục vụ)* | `Streamlit` (`app.py`), `Plotly`, lớp nạp `data_loader.py` & suy luận `model_inference.py` | Lớp ngữ nghĩa / `Gold` (`06_Results/`, `04_Data/`) | Power BI, Apache Superset, FastAPI REST Endpoint | Phục vụ bảng điều độ JIT, mô phỏng kịch bản và giám sát 6 chiều DAMA |
| **7. Business Users** *(Người dùng)* | Giao diện điều độ 4 tab cho Điều độ viên Cầu bến, Hoa tiêu, Quản lý khai thác cảng | Đầu ra hỗ trợ ra quyết định (`A4 Demo`) | Cổng vận hành cảng TOS (Terminal Operating System) | Quyết định chốt bến (`-48h`), điều phối hoa tiêu/tàu lai (`-3h`), sắp ca tổ 12 người ILWU (`56.85 USD/h`) |

---

## 2. So Sánh & Lập Luận Lựa Chọn Kiến Trúc (`Lambda` vs `Kappa` vs `Delta`) (Chương 2)

Theo giáo trình Chương 2, việc lựa chọn giữa **Lambda**, **Kappa** và **Delta (Delta Lake)** căn cứ trên 4 tiêu chí: **Độ trễ nghiệp vụ chấp nhận**, **Độ chính xác & Chống rò rỉ**, **Khả năng tái xử lý lịch sử (`Reprocess`)**, và **Chi phí/độ phức tạp bảo trì**.

| Tiêu chí so sánh | Kiến trúc **Lambda** *(Batch + Speed)* | Kiến trúc **Kappa** *(Single Stream)* | Kiến trúc **Delta / Lakehouse** *(Unified Batch & Stream)* | Yêu cầu thực tế của đề tài Vessel ETA |
| :--- | :--- | :--- | :--- | :--- |
| **Cơ chế xử lý cốt lõi** | Tách đôi: Batch Layer (xử lý lô chính xác) + Speed Layer (thời gian thực) + Serving Layer | Loại bỏ Batch Layer, dùng 1 luồng Stream duy nhất (Kafka + Flink/Spark) | Hợp nhất Batch & Stream trên cùng một lớp bảng mở có ACID và quản lý phiên bản | Cần gán nhãn xuôi lịch sử (`merge_asof` tới `ata_time`) và suy luận theo bản tin AIS mới |
| **Khả năng tái xử lý lịch sử (`Reprocess`)** | Tốt trên Batch Layer | **Khó & tốn kém** khi phải phát lại `320.78M` dòng qua nhiều Fold | **Tốt nhất:** tái xử lý trực tiếp theo phân vùng quý & đối chiếu phiên bản | **Bắt buộc cao:** dự án phải lặp `Expanding Window 3 Folds` và chạy lại `M1-M7` |
| **Nguy cơ lệch logic (`Code Drift`)** | **Cao:** phải duy trì 2 codebase tiền xử lý song song cho Batch và Speed | Thấp (1 luồng) | **Thấp:** dùng chung 1 bộ quy tắc biến đổi `M1-M4` cho cả Batch và Inference | Bảo đảm đặc trưng đầu vào trên `app.py` khớp tuyệt đối với lúc huấn luyện |
| **Độ trễ nghiệp vụ & Chi phí** | Phút - Giờ (Batch) / Giây (Speed), tốn tài nguyên chạy song song | Mili-giây - Giây, hạ tầng stream phức tạp | Cân bằng hiệu quả và chi phí trên kiến trúc Lakehouse | Điều độ cảng chốt lịch tại `-48h` & `-3h` -> độ trễ vài giây trên lượt nạp là đạt, không cần `< 1s` |

### Lập Luận Lựa Chọn: Kiến Trúc **Delta / Lakehouse** (Mô Phỏng Quy Mô Đồ Án Bằng Apache Parquet Medallion `Bronze -> Silver -> Gold`)

Nhóm lựa chọn định hướng **Kiến trúc Delta / Lakehouse** thay cho Lambda và Kappa dựa trên 3 căn cứ kỹ thuật:
1. **Không thể dùng thuần Kappa:** Nhãn mục tiêu `Target_Hours` chỉ xác định được sau khi tàu hoàn tất buộc bến (`status == 5.0` và `sog < 0.5` kn), đòi hỏi thuật toán `merge_asof(..., direction='forward')` quét trục thời gian (`Pass 1 -> Pass 2`) và loại các chuyến vượt biên quý (`TRAIN_CROSSING_EXCLUDED`). Kiến trúc một luồng stream thuần túy không phù hợp để tái lập thực nghiệm `3` Fold trên `320.78M` dòng.
2. **Ưu thế của Delta / Lakehouse so với Lambda:** Giữ trọn độ chính xác của xử lý lô lịch sử (`RAW_18 -> Base_22 -> PREP_27`), đồng thời dùng **chung một định nghĩa lược đồ và logic tiền xử lý** từ vùng `Silver` sang suy luận trên `app.py` (tránh duy trì hai luồng mã nguồn tách rời dễ sai lệch đặc trưng như Lambda). Phù hợp chuẩn DAMA/Kiểm toán qua phân tầng **Medallion (`Bronze -> Silver -> Gold`)**.
3. **Tính trung thực về quy mô triển khai thực tế trong đồ án:** Theo ghi chú bài giảng Chương 2 (*"đồ án có thể mô phỏng quy mô nhỏ"*), hiện tại trên Kaggle và kho cục bộ nhóm triển khai **mô phỏng kiến trúc Lakehouse** bằng hệ tệp cột **Apache Parquet phân tầng Medallion** (`01_ban_tho_18` -> `02_ban_nen_tang_22` -> `03_ban_tien_xu_ly_27` -> `06_Results/Engine_v2_1_3Seeds` & `DAMA_26_Dac_Trung`) kèm tệp `manifest`/`metadata JSON` quản lý phiên bản thí nghiệm (`546` file JSON cấu hình). Khi đưa vào hệ thống vận hành doanh nghiệp cảng biển thực tế, chỉ cần bọc lớp giao dịch mở **`Delta Lake` (`_delta_log`)** lên cùng cấu trúc thư mục Parquet này để kích hoạt đầy đủ tính năng ACID, *Time Travel* và *Structured Streaming*.

---

## 3. Lược Đồ Hình Sao (`Star Schema`) Cho Kho Dữ Liệu BI (Chương 5)

Áp dụng quy trình thiết kế mô hình chiều **4 bước của Kimball & Ross (2013)** trong bài giảng DS317 Chương 5:
1. **Chọn quy trình nghiệp vụ (`Business Process`):** Giám sát hành trình AIS, dự báo giờ cập bến (`ETA`), đánh giá độ lệch lịch và chi phí rủi ro điều độ cầu bến.
2. **Khai báo hạt (`Declare the Grain`):** **1 dòng trong bảng Fact = 1 bản tin quan trắc hành hải của một chuyến tàu tại một thời điểm (`(Vessel_Hash_ID, trip_id, base_date_time)`) ứng với 1 cấu hình mô hình đánh giá.**
3. **Xác định các bảng chiều (`5 bảng Dimension >= 3`):** Toàn bộ tên thuộc tính được ánh xạ trực tiếp từ schema `39` cột của [`demo_sample_3000.parquet`](../../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.parquet) và bảng kết quả [`Engine_v2_1_3Seeds/`](../../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/experiment_log.csv).
4. **Xác định độ đo (`Facts`) & Quy chuẩn Non-additive:** Tách rõ độ đo cộng được (`obs_count`, `Est_Idle_Cost_USD`, `Asym_Cost_w2_5`), độ đo bán cộng (`Abs_Error_h`, `MPIW_hours`), và **các cờ đếm nhị phân (`is_early_pred_flag`, `is_within_3h_flag`, `is_covered_90_flag`, `is_le_168h_flag`)** để tính các KPI tỷ lệ `%` từ tổng (`SUM(flag) / SUM(obs_count)`), tuyệt đối không lấy trung bình cộng của các tỷ lệ `%`.

```mermaid
erDiagram
    Fact_Voyage_ETA_Dispatch {
        bigint fact_id PK
        int time_key FK
        int vessel_key FK
        int berth_voyage_key FK
        int weather_key FK
        int model_key FK
        float sog
        float Dist_To_Berth_NM
        float Target_Hours
        float Pred_Hours
        float Conformal_Lower_h
        float Conformal_Upper_h
        float MPIW_hours
        float Abs_Error_h
        float Signed_Error_h
        float Self_Reported_Offset_h
        float Est_Idle_Cost_USD
        float Asym_Cost_w2_5
        tinyint is_early_pred_flag
        tinyint is_within_3h_flag
        tinyint is_covered_90_flag
        tinyint is_le_168h_flag
        tinyint obs_count
    }
    Dim_Time {
        int time_key PK
        datetime base_date_time
        string quarter
        int month
        int day_of_week
        int hour_of_day
        boolean is_winter_q4
    }
    Dim_Vessel {
        int vessel_key PK
        string Vessel_Hash_ID
        int vessel_type
        string Vessel_Group
        tinyint Is_Tanker
        float length
        float width
        float draft
        float cargo
        float Area_Proxy
        float Volume_Proxy
    }
    Dim_Berth_Voyage {
        int berth_voyage_key PK
        string trip_id
        datetime ata_time
        float berth_lon
        float berth_lat
        string Berth_Assigned
        string berth_profile
        string Horizon_Group
    }
    Dim_Weather_RTMA {
        int weather_key PK
        tinyint rtma_domain
        tinyint weather_missing_flag
        float rtma_TMP_C
        float rtma_DPT_C
        float rtma_PRES_hpa
        float rtma_VIS_nm
        float rtma_WIND_knots
        float rtma_GUST_knots
        float rtma_headwind_knots
        float rtma_crosswind_knots
    }
    Dim_Model_Experiment {
        int model_key PK
        string Experiment
        string Variant
        string Model
        string Fold
        int Num_Features
    }

    Dim_Time ||--o{ Fact_Voyage_ETA_Dispatch : "time_key"
    Dim_Vessel ||--o{ Fact_Voyage_ETA_Dispatch : "vessel_key"
    Dim_Berth_Voyage ||--o{ Fact_Voyage_ETA_Dispatch : "berth_voyage_key"
    Dim_Weather_RTMA ||--o{ Fact_Voyage_ETA_Dispatch : "weather_key"
    Dim_Model_Experiment ||--o{ Fact_Voyage_ETA_Dispatch : "model_key"
```

---

## 4. Bảng 4 KPI Cốt Lõi (Bám Sát BT1) & Thiết Kế Dashboard BI 1 Trang Chữ Z (Chương 5)

### 4.1. Bảng 4 KPI Cốt Lõi (Bám sát 4 KPI gốc trong `BT1/DS317.R11_Nhom03_DeXuat.docx`)

*(Lưu ý minh bạch: Tên và mục tiêu nghiệp vụ của 4 KPI dưới đây giữ sát 4 chỉ số trong [`DS317.R11_Nhom03_DeXuat.docx`](../../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/DS317.R11_Nhom03_DeXuat.docx); công thức SQL/DAX trên Star Schema, chỉ số thay thế từ `Engine v2.1 3-Seed` / `Maritime_Logistics_ROI_Model.xlsx` và ngưỡng cảnh báo kỹ thuật được chuẩn hóa để đo được trên dữ liệu thật, riêng khối DAMA 6 chiều & PSI đặt tại vùng đáy Dashboard chữ Z theo đúng chuẩn bài giảng Chương 5.)*

| STT | Tên KPI (theo `BT1/DeXuat.docx`) | Biến đo thực tế & Công thức chuẩn (`SQL / DAX` trên Fact & Dim) | Mục tiêu (`Target`) | Ngưỡng cảnh báo (`Threshold`) | Tần suất cập nhật |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Số giờ & Chi phí công nhân cẩu bãi chờ việc không tải** *(ILWU Idle Labor)* | - **Tỷ lệ ca báo sớm (`Underprediction_pct`, *Non-additive*):** `SUM(is_early_pred_flag) * 100.0 / NULLIF(SUM(obs_count), 0)`<br>- **Chi phí chờ quy đổi (USD):** `SUM(CASE WHEN is_early_pred_flag=1 THEN ABS(Signed_Error_h) * 56.85 * 12 ELSE 0 END)` *(đơn giá `56.85 USD/giờ/người`, tối thiểu `4h` = `227.40 USD/người/lượt`, tổ `12` người; trên Demo là `Est_Idle_Cost_USD`)* | Giảm tỷ lệ báo sớm từ `B0` (`M6 V3_a2.5 CatBoost` trong `ROI 3-Seed` giảm `9.18 điểm %`: `49.91% -> 40.73%`, đóng góp `$198,344.88/năm`) và tối ưu ca ILWU chặng `24-72h` (`$294,819.18/năm`) | `Underprediction_pct > 45.0%` ở tầng `LE_168h` *(tham chiếu `B0 LE_168h = 46.16%` tại Fold 3)* | Theo ca điều độ (`Tab 1`) & Theo năm/quý (`ROI`) |
| **2** | **Thời gian cầu bến bị bỏ trống / Đệm giữ bến** *(Idle Berth / Safety Buffer Hours)* | - **Độ rộng khoảng đệm 90% (`MPIW_hours`):** `SUM(MPIW_hours) / NULLIF(SUM(obs_count), 0)`<br>- **Độ phủ tin cậy 90% (`PICP_90`, *Non-additive*):** `SUM(is_covered_90_flag) * 100.0 / NULLIF(SUM(obs_count), 0)` | Duy trì `PICP_90 >= 90.0%` đồng thời thu hẹp tối đa đệm giữ cầu bến (`M7_Adaptive CatBoost` thu hẹp trung bình `80.47 giờ` `MPIW All` so với `M7_Global`, quy đổi `$930,155.39/năm` trong ROI; `M7+ E4_Asym_Norm` thu hẹp tiếp còn `134.17h` tại `H1_LT_24h` và `307.42h` tại `LE_168h`) | `PICP_90 < 85.0%` *(dấu hiệu Concept Drift)* hoặc phát sinh `Berth_Conflict = True` *(trùng lịch `< 4.0h`)* | Hằng ngày / Theo phiên phân bổ cầu bến (`Tab 1`) |
| **3** | **Tỷ lệ tuân thủ kế hoạch cầu bến đúng giờ** *(JIT Berth Compliance Rate)* | - **Trên dữ liệu thật (không có cột `STA` gốc) - Độ khớp mốc `-3h` (`Within_3h_pct`, *Non-additive*):** `SUM(is_within_3h_flag) * 100.0 / NULLIF(SUM(obs_count), 0)`<br>- **Sai số điều độ 7 ngày (`LE_168h MAE`):** `SUM(CASE WHEN is_le_168h_flag=1 THEN Abs_Error_h ELSE 0 END) / NULLIF(SUM(is_le_168h_flag), 0)`<br>*(Lưu ý: Trên Demo `tab1_dispatch.py`, cảnh báo Xanh/Vàng/Đỏ dùng thêm `Self_Reported_Offset_h` giả lập `rng(42)` để minh họa `STA`)* | Nâng `Within_3h_pct` vượt `B0` (`M5` đạt `21.49% - 23.33%` toàn tập; `C3_Full_Log1p XGBoost` nâng lên `23.83%` toàn tập & `29.57%` ở `LE_168h` tại Fold 3) và giữ `LE_168h MAE <= 22.0h` *(3-Seed: `C3 XGBoost = 20.89h`, `CatBoost = 20.95h`; `M5 ST1 CatBoost = 21.69h`)* | `LE_168h MAE > 25.0h` hoặc trên Demo có tàu lệch lịch `> 2.0h` (`VÀNG`), `> 6.0h` (`ĐỎ` theo `config.yaml`) | Theo chuyến / Hằng ngày & Theo Fold kiểm định |
| **4** | **Thời gian tàu neo chờ phao số 0 & Phí lưu tàu** *(Anchorage Wait & Demurrage Cost)* | - **Tỷ trọng tàu chờ/dài ngày `> 168h` (*Non-additive*):** `SUM(CASE WHEN is_le_168h_flag=0 THEN obs_count ELSE 0 END) * 100.0 / NULLIF(SUM(obs_count), 0)`<br>- **Giá trị giảm phí lưu tàu chặng ngoài khơi `72-168h`:** `SUM(CASE WHEN Horizon_Group='72-168h' THEN Delta_MAE_h * (blended_charter_usd_per_day / 24.0) * charter_capture ELSE 0 END)` *(dải `15,800 - 90,500 USD/ngày`; trung tâm `22,500` tàu hàng / `55,000` tàu dầu)* | Giảm sai số chặng `72-168h` (`C3_Full_Log1p XGBoost -3.13h` tại Fold 3; `M4 RTMA` & `C2_Plus_M4_M8` thắng `p < 0.001`) để điều phối *slow-steaming*, đóng góp `$194,444.87/năm` trực tiếp từ chặng `72-168h` (`$925,112.05/năm` cho cả `H1..H3`, tổng **lãi ròng `$1,903,612.32/năm`**, hoàn vốn **`0.88 tháng`** ở kịch bản `Base`) | Tỷ trọng tàu `> 168h` vượt `25.0%` trên luồng đang nạp *(ngưỡng cảnh báo sẵn có trong `tab3_monitoring.py`)* | Theo phiên (`Tab 3`) & Theo tháng/năm (`ROI Model`) |

### 4.2. Thiết Kế Dashboard BI 1 Trang Theo Bố Cục Chữ Z (`Z-layout`) & Ánh Xạ Sang `app.py`

Theo quy chuẩn bài giảng Chương 5 (Few 2006 & Tufte), Dashboard BI kết nối trực tiếp vào **vùng Gold / Lớp ngữ nghĩa**, hiển thị trong 1 màn hình với `5-9` thành phần trực quan theo luồng đọc chữ **Z**:

```text
+---------------------------------------------------------------------------------------+
| [Slicers - Le trai / Sidebar app.py]                                                  |
| Nguon AIS | Chon tau (Vessel_Hash_ID) | Khu ben (2/4 ben) | Che do mo hinh (M3-M7) |
+---------------------------------------------------------------------------------------+
| [Top - Hang 4 The KPI BT1 co ngu canh (quy tac 5 giay)]                               |
|  1. Gio cho ILWU      2. Dem giu ben MPIW   3. Tuan thu JIT (-3h)  4. Neo cho & Phí   |
|  (40.7% vs 49.9% M6)  (-80.47h | M7+ E4 134h)(Within3h: 23.8% | 20.9h)($194.4K | Net $1.90M) |
+-------------------------------------------+-------------------------------------------+
| [Middle-Left: XU HUONG & LICH CAU BEN]    | [Middle-Right: SO SANH & PHAN TANG]       |
| - Gantt lich cap ben + Bien an toan 90%   | - So sanh 7 mo hinh Engine v2 (Engine_v2_1_3Seeds) |
| - Duong moc 24h / 72h & xung dot ben      | - Phan bo 3 nhom (<24h, 24-72h, 72-168h)  |
+-------------------------------------------+-------------------------------------------+
| [Bottom: CHI TIET & KIEM SOAT CLDL (Gold / Semantic Layer)]                           |
| - Bang khuyen nghi dieu do JIT tung tau (xuat .csv)                                   |
| - Khoi kiem soat CLDL: DAMA 6 chieu (Consistency 99.99%, Validity 97.39%) & PSI 0.018 |
+---------------------------------------------------------------------------------------+
```

**Ánh xạ 1-1 với Web Demo Streamlit hiện có ([`Thanh_Vien_02_DoVanLoc/app.py`](../Thanh_Vien_02_DoVanLoc/app.py)):**
- **Bộ lọc tương tác (`Sidebar`):** Chọn nguồn AIS (`demo_sample_3000.parquet` hoặc tệp tải lên), chọn tàu theo `Vessel_Hash_ID` (bút danh hóa SHA-256), chọn cấu hình cụm bến (`2` bến / `4` bến) và mô hình (`M3`, `M4`, `M5`, `M6`, `M7`, `Ridge`).
- **Hàng Top & Middle-Left (`tab1_dispatch.py`):** 4 thẻ KPI phiên tàu đang chọn, biểu đồ Gantt khung an toàn 90% với đường mốc `24h` / `72h`, và ước lượng chi phí rủi ro USD.
- **Middle-Right (`tab4_eda_results.py`):** Biểu đồ phân bổ đội tàu theo chân trời, bản đồ vị trí tàu hàng/tàu dầu, và bảng đối sánh `Engine v2.1 3-Seed` khi bật chế độ kỹ thuật.
- **Bottom (`tab3_monitoring.py` & `tab1_dispatch.py`):** Khối kiểm soát sức khỏe luồng dữ liệu thời gian thực (độ phủ thời tiết RTMA `<= 20%`, tọa độ bến `<= 5%`, tỷ trọng `> 168h <= 25%`, tính hợp lệ động học & trùng lặp), biểu đồ Radar 6 chiều DAMA (`Consistency 99.99%`, `Validity 97.39%`, `PSI = 0.01752`), và bảng khuyến nghị điều độ JIT xuất `.csv`.
