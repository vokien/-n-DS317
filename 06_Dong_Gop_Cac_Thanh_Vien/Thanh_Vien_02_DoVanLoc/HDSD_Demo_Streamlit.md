# Hướng Dẫn Cài Đặt và Sử Dụng Web Demo Streamlit (`app.py`)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Nhóm 03 - DS317.R11)
- **Tác giả:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Vị trí mã nguồn:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py` (phiên bản 2 tab tinh gọn mới nhất, hỗ trợ `demo_sample_3000` dùng `Trip_Hash_ID` và `5` khung thời gian rời)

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
   - Mã nguồn `config.yaml` và `components/model_inference.py` khóa duy nhất tổ hợp tối ưu cho phân tầng điều độ `<= 168h` là **`C3_Full_Log1p (M1-M8 Log1p, 57 đặc trưng) + XGBoost + M7+ Conformal`** (`3-Seed LE_168h MAE = 20.92h / 20.89h`, `R2 = 0.2237`, `WAPE = 47.45%`, căn cứ `benchmark_5horizons_mean_std.csv`).
   - Trọng số Fold 3 Seed 42 (`combined_modules_c3_full_log1p_Fold_3_XGBoost.json`), bộ tiền xử lý `M8` (`combined_modules_c3_full_log1p_Fold_3_preprocessors.joblib`) và bộ hiệu chuẩn `M7+` (`m7_plus_demo_calibrator_seed42_fold3.joblib`) được nạp tự động từ `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/` hoặc `saved_models/`.

---

## 3. Khởi Chạy Ứng Dụng

Từ thư mục gốc `-n-DS317`, chạy lệnh:

```bash
python -m streamlit run 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py
```

Hoặc bấm đúp tệp `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/Mo_Web_Demo.bat`. Ứng dụng mở tại `http://localhost:8501`.

---

## 4. Cấu Trúc Giao Diện 2 Tab Mới Nhất

### Thanh bên (`Sidebar` - Bộ lọc & Cấu hình chung)
- **Nguồn dữ liệu AIS:** Dùng sẵn `demo_sample_3000.parquet` hoặc tải lên tệp `.csv`/`.parquet` mới của cảng.
- **Chọn tàu đang theo dõi (`Vessel_Hash_ID`)** & **Chọn cấu hình khu bến** (`Cảng 2 Bến` hoặc `Tổ hợp 4 Bến chuyên dụng`).
- **Biên an toàn thực tế (`operational_mode`, mặc định BẬT):** Dùng biên tác nghiệp gọn cho lập lịch 7 ngày; tắt để xem khoảng dự báo Conformal (`E0 M7 Adaptive` hoặc `M7+ E4 Asym Norm` khi bật `Chế độ Kỹ thuật`).
- **Chế độ Kỹ thuật (`tech_mode`, mặc định TẮT):** Công tắc ở cuối thanh bên dành cho bộ phận kỹ thuật/giám sát để xem tổ hợp khóa cứng, đường dẫn trọng số, phương pháp tính biên và các bảng kết quả thực nghiệm chính thức `3-Seed`.

### Tab 1: `1. Điều độ Cầu Bến` (Quy trình 4 bước)
1. **Bước 1 - Kiểm tra tàu đang chọn:** Hiển thị 4 thẻ KPI (*Dự kiến cập bến*, *Khung giờ an toàn 90%*, *Lịch tàu đã đăng ký*, *Trạng thái lịch `XANH`/`VÀNG`/`ĐỎ`*) và khuyến nghị hành động tức thời. Giao diện hiển thị rõ thông báo minh bạch: `Pred_Hours` và khung 90% lấy từ **mô hình AI thật**, riêng `Lịch tàu đã đăng ký` / `Self_Reported_Offset_h` (`rng(42)`) là **tham số mô phỏng minh họa**.
2. **Bước 2 - Xem lịch cầu bến & phát hiện trùng giờ:** Biểu đồ Gantt kèm đường mốc `0h`, `24h`, `48h`, `72h`, nhãn cảnh báo `⚠️` khi hai tàu cùng bến cách nhau `< 4.0` giờ, bộ lọc theo **5 khung thời gian rời** và hộp chỉnh đơn giá lưu tàu / nhân công bốc xếp ILWU (`56.85 USD/giờ/người`).
3. **Bước 3 - Tổng hợp thiệt hại & Danh sách hành động:** Biểu đồ tỷ lệ rủi ro `XANH`/`VÀNG`/`ĐỎ`, tổng ước lượng thiệt hại USD (`Est_Idle_Cost_USD`) và nút tải danh sách khuyến nghị `.csv`.
4. **Bước 4 - Đánh giá hiệu quả điều độ thực tế:** Khi dữ liệu có cột `Target_Hours`, hiển thị 4 chỉ số vận hành cảng (*Cảng chờ tàu*, *Cập bến đúng lịch %*, *Đúng giờ đón hoa tiêu %*, *Tàu neo chờ bến*).

### Tab 2: `2. Thống kê Đội tàu` (Quy trình 3 bước)
1. **Bước 1 - Tổng quan đội tàu & Số tàu theo 5 khung giờ:** Đếm theo từng tàu duy nhất (`Vessel_Hash_ID`, bản tin mới nhất) để tránh đếm trùng. Có 2 nút chuyển đổi nổi bật giữa **`Đội tàu hiện tại (Dự báo ETA)`** và **`Đội tàu hiện tại (Thực tế AIS)`**, hiển thị 5 thẻ và biểu đồ cột cho đủ 5 khung (`< 24 giờ`, `24 - 48 giờ`, `48 - 72 giờ`, `3 - 7 ngày`, `> 7 ngày`).
2. **Bước 2 - Bản đồ phân bố đội tàu & Cụm cảng đích:** Bản đồ toàn chiều ngang (`height = 560px`) **tự động đặt tâm và tự động zoom vào cụm cảng đích**, phân biệt Tàu hàng (`70-79`) và Tàu dầu (`80-89`), kèm tùy chọn mở rộng sang `Toàn tuyến ngoài khơi` hoặc xem `Toàn bộ tín hiệu`.
3. **Bước 3 - Yếu tố ảnh hưởng mạnh nhất đến giờ cập bến:** Xếp hạng các thông số ảnh hưởng đến ETA và biểu đồ tương quan Cự ly - Thời gian còn lại (với mốc `24h`, `48h`, `168h`). Khi bật `Chế độ Kỹ thuật`, hiển thị thêm các bảng đối chứng `3-Seed` (`benchmark_5horizons`, `wilcoxon_summary`, `shap_3m`, `m7_plus_bang_chung_cai_thien`).

> **Ghi chú tuân thủ nguồn dữ liệu:** Dữ liệu AIS/RTMA từ NOAA (Hoa Kỳ) đã được nhóm xử lý và bút danh hóa; sản phẩm chỉ phục vụ nghiên cứu học thuật và mô phỏng lập kế hoạch, **không sử dụng cho mục đích dẫn đường hàng hải**.
