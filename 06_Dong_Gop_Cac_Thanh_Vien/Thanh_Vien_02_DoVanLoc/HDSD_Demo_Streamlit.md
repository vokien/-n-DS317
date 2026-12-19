# Hướng Dẫn Cài Đặt và Sử Dụng Web Demo Streamlit (`app.py`)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Nhóm 03 - DS317.R11)
- **Tác giả:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Vị trí mã nguồn:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py` (phiên bản 3 tab tác nghiệp doanh nghiệp mới nhất, hỗ trợ `demo_sample_3000` dùng `Trip_Hash_ID` và `5` khung thời gian rời)

---

## 1. Yêu Cầu Môi Trường

Cài đặt thư viện chuẩn của nhóm (hỗ trợ Python `3.10 - 3.14`) từ thư mục gốc kho lưu trữ `-n-DS317`:

```bash
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

Hoặc dùng nhanh tệp `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/requirements.txt`.

---

## 2. Dữ Liệu Mẫu & Trọng Số Mô Hình Thật (Chuẩn 3 Seeds - Engine v2.1)

1. **Dữ liệu mẫu mặc định (`data/demo_sample_3000.parquet` & `.csv`):**
   - Quy mô `3,000` dòng x `39` cột (`1,691` tàu `Vessel_Hash_ID`, `2,476` chuyến `Trip_Hash_ID`, không chứa `mmsi` hay `trip_id` thô).
   - Phân bổ cân bằng `600` dòng cho mỗi khung trong **5 khoảng thời gian rời đóng bên phải**: `[0, 24]` giờ (`<= 24h`), `(24, 48]` giờ, `(48, 72]` giờ, `(72, 168]` giờ (`3 - 7 ngày`), và `> 168` giờ (`> 7 ngày`).
2. **Tổ hợp pipeline + mô hình khóa cứng duy nhất (Nguyên tắc số 5):**
   - Mã nguồn `config.yaml` và `components/model_inference.py` khóa duy nhất tổ hợp 1-checkpoint tối ưu cho khung gọi ca `0-24h` và điều độ `<= 168h` là **`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Conformal`** (`Thực nghiệm 27 - EXP27_SUMMARY.md`: trung bình 3-Seed Fold 3 đạt `0-24h MAE = 3.295h`, `LE_168h MAE = 20.272h`; trọng số triển khai Seed 42 Fold 3 đạt `H1_LE_24h MAE = 3.264h`, `MedAE = 1.397h`, `Within_3h = 66.63%`, `LE_168h MAE = 20.209h`, `R2 = 0.2534`).
   - Trọng số Fold 3 Seed 42 (`combined_modules_c3_quantile_log_Fold_3_CatBoost.cbm`), metadata (`combined_modules_c3_quantile_log_Fold_3_CatBoost_meta.json`), bộ tiền xử lý `M8` (`combined_modules_c3_quantile_log_Fold_3_preprocessors.joblib`) và bộ hiệu chuẩn `M7+` riêng cho phần dư Quantile (`m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib`) được nạp tự động từ `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/` hoặc `saved_models/`.

---

## 3. Khởi Chạy Ứng Dụng

Từ thư mục gốc `-n-DS317`, chạy lệnh:

```bash
python -m streamlit run 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py
```

Hoặc bấm đúp tệp `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/Mo_Web_Demo.bat`. Ứng dụng mở tại `http://localhost:8501`.

---

## 4. Cấu Trúc Giao Diện 3 Tab Mới Nhất

### Thanh bên (`Sidebar` - Bộ lọc & Cấu hình chung)
- **Nguồn dữ liệu AIS:** Dùng sẵn `demo_sample_3000.parquet` hoặc tải lên tệp `.csv`/`.parquet` mới của cảng.
- **Chọn tàu đang theo dõi (`Vessel_Hash_ID`)** & **Chọn cấu hình khu bến** (`Cảng 2 Bến` hoặc `Tổ hợp 4 Bến chuyên dụng`).
- **Biên an toàn thực tế (`operational_mode`, mặc định BẬT):** Dùng biên tác nghiệp gọn cho lập lịch 7 ngày; tắt để xem khoảng dự báo Conformal (`E0 M7 Adaptive` hoặc `M7+ E4 Asym Norm` khi bật `Chế độ Kỹ thuật`).
- **Chế độ Kỹ thuật (`tech_mode`, mặc định TẮT):** Công tắc ở cuối thanh bên dành cho bộ phận kỹ thuật/giám sát để xem tổ hợp khóa cứng, đường dẫn trọng số, phương pháp tính biên và các bảng kết quả thực nghiệm chính thức `3-Seed`.

### Tab 1: `1. Điều độ & Lịch cầu bến`
1. **Tình trạng tàu đang chọn & Quyết định điều độ:** Hiển thị 4 thẻ KPI (*Dự kiến cập bến*, *Biên an toàn*, *Lịch tàu đã đăng ký*, *Trạng thái lịch `XANH`/`VÀNG`/`ĐỎ`*) và khuyến nghị hành động tức thời. Giao diện hiển thị rõ thông báo minh bạch: `Pred_Hours` và biên an toàn lấy từ **mô hình AI thật**, riêng `Lịch tàu đã đăng ký` / `Self_Reported_Offset_h` (`rng(42)`) là **tham số mô phỏng minh họa**.
2. **Hồ sơ thông số & Hành trình tàu đang chọn:** 6 thẻ thông số thủy động lực/thời tiết quanh tàu, biểu đồ so sánh với trung vị đội tàu và diễn biến lịch sử theo `Trip_Hash_ID`.
3. **Vị trí tàu đang chọn & Hướng về cảng đích:** Bản đồ `Scattermap` định vị riêng vị trí hiện tại, vệt di chuyển và đường dẫn tới tọa độ cầu bến đích.

### Tab 2: `2. Hiệu quả điều phối & Rủi ro`
1. **Bộ lọc & Tham số tính phí:** Lọc hàng đợi theo **5 khung thời gian rời** (`<= 24h`, `24-48h`, `48-72h`, `3-7 ngày`, `> 7 ngày`) và điều chỉnh đơn giá lưu tàu / nhân công bốc xếp ILWU (`56.85 USD/giờ/người`, tổ `12` người).
2. **Tổng hợp rủi ro & Cảnh báo trùng bến (cột trái):** Hiển thị 3 thẻ KPI (*Hàng đợi*, *Chi phí rủi ro*, *Tiết kiệm*), cụm thẻ **Cảnh báo trùng cầu bến (`< 4.0` giờ)** khi hai tàu cùng bến có giờ dự kiến sát nhau, biểu đồ tỷ trọng cảnh báo và phân bổ khe giờ theo cầu bến.
3. **Đánh giá hiệu quả điều phối thực tế (cột phải):** Khi dữ liệu có cột `Target_Hours`, hiển thị 4 chỉ số vận hành cảng (*Cảng chờ tàu*, *Cập bến đúng lịch %*, *Đúng giờ đón hoa tiêu %*, *Tàu neo chờ bến*).
4. **Danh sách hành động điều độ chi tiết (phần dưới):** Bảng hành động chi tiết cho từng tàu và nút tải danh sách khuyến nghị `.csv`.

### Tab 3: `3. Thống kê Đội tàu & Lưu lượng`
1. **Tổng quan đội tàu & Lưu lượng 5 khung giờ:** Đếm theo từng tàu duy nhất (`Vessel_Hash_ID`, bản tin mới nhất) để tránh đếm trùng. Có 2 nút chuyển đổi giữa **`Dự báo cập bến`** và **`Thực tế hành trình`**, hiển thị 5 thẻ và biểu đồ cột cho đủ 5 khung (`<= 24 giờ`, `24 - 48 giờ`, `48 - 72 giờ`, `3 - 7 ngày`, `> 7 ngày`) kèm cơ cấu Hàng/Dầu.
2. **Bản đồ phân bố đội tàu & Cụm cảng đích:** Bản đồ toàn chiều ngang (`height = 500px`) **tự động đặt tâm và tự động zoom vào cụm cảng đích**, phân biệt Tàu hàng (`70-79`) và Tàu dầu (`80-89`), kèm tùy chọn mở rộng sang `Toàn tuyến ngoài khơi` hoặc xem `Toàn bộ tín hiệu`.
3. **Yếu tố ảnh hưởng mạnh nhất đến giờ cập bến:** Xếp hạng các thông số ảnh hưởng đến ETA và biểu đồ tương quan Cự ly - Thời gian còn lại (với mốc `24h`, `48h`, `168h`). Khi bật `Chế độ Kỹ thuật`, hiển thị thêm các bảng đối chứng `3-Seed` (`experiment_log.csv`, `benchmark_5horizons`, `wilcoxon_summary`, `shap_3m`, `m7_plus_bang_chung_cai_thien`, `AccTEMPO`, `WAPE/MASE`).

> **Ghi chú tuân thủ nguồn dữ liệu:** Dữ liệu AIS/RTMA từ NOAA (Hoa Kỳ) đã được nhóm xử lý và ẩn danh; sản phẩm chỉ phục vụ nghiên cứu học thuật và mô phỏng lập kế hoạch, **không sử dụng cho mục đích dẫn đường hàng hải**.
