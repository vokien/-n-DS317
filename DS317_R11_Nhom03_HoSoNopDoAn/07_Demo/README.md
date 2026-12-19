# 07 - Chương Trình Demo & Video Minh Họa Dự Phòng (`07_Demo/`)

Thư mục này quản lý các sản phẩm phục vụ phần trình diễn trực tiếp (Live Demonstration) ứng dụng khai phá dữ liệu của **Nhóm 03 (Lớp DS317.R11)** cho đề tài **Dự báo Thời điểm Cập Cảng của Tàu Biển Thay Thế ETA Tự Khai Báo**.

---

## 1. Mục Tiêu và Tỷ Trọng Điểm của Phần Demo

> [!IMPORTANT]
> **Vai trò trong cơ cấu điểm A4:**
> - Chương trình Demo chiếm **50% điểm sản phẩm cuối kỳ (A4)** theo quy định của học phần DS317.
> - Yêu cầu bắt buộc: Kết nối trực tiếp với trọng số mô hình thật tốt nhất theo kết quả thực nghiệm (Nguyên tắc số 5), chạy đúng sơ đồ Use Case trên bộ dữ liệu mẫu đủ **5 khoảng rời đóng bên phải** (`[0, 24]h`, `(24, 48]h`, `(48, 72]h`, `(72, 168]h`, `> 168h`), hỗ trợ suy luận và đưa ra khuyến nghị điều độ cầu bến.

---

## 2. Cấu Trúc Các Sản Phẩm Bàn Giao

```text
07_Demo/
├── Demo_User_Flow.drawio                  <- Sơ đồ UML Use Case & Luồng người dùng (3 tab)
├── Dac_Ta_Use_Case_Web_Demo.md/.docx      <- Đặc tả 5 Use Case (UC-1.1 .. UC-2.1)
├── HDSD_Demo_Streamlit.md                 <- Hướng dẫn cài đặt và vận hành Web Demo 3 tab
├── Kich_Ban_Demo_3_Phut.md                <- Kịch bản trình diễn 3 phần (<= 3 phút)
├── Demo_Video_Nhom03.mp4                  <- Video quay màn hình dự phòng (bổ sung trước bảo vệ)
├── demo1.png, demo2.png, demo3.png        <- Ảnh chụp màn hình 3 tab Web Demo
└── README.md
```

---

## 3. Kiến Trúc Ứng Dụng Web Demo Streamlit (`03_SourceCode/demo_app/app.py`)

Mã nguồn đóng gói đồng bộ tại [`../03_SourceCode/demo_app/app.py`](../03_SourceCode/demo_app/) (phát triển tại [`06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/`](../../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py)), khóa duy nhất tổ hợp 1-checkpoint tối ưu cho khung gọi ca `0-24h` và điều độ `<= 168h`: **`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Safe Conformal`** (`Thực nghiệm 27 - EXP27_SUMMARY.md`: 3-Seed Fold 3 `0-24h MAE = 3.295h`, `LE_168h MAE = 20.272h`; trọng số triển khai Seed 42 Fold 3 `H1_LE_24h MAE = 3.264h`, `Within_3h = 66.63%`, `LE_168h MAE = 20.209h`, `R2 = 0.2534`).

1. **Tab 1 - `1. Điều độ & Lịch cầu bến`:**
   - Nạp dữ liệu AIS Quý 4 (`demo_sample_3000.parquet`: `3,000` dòng x `39` cột, `1,691` `Vessel_Hash_ID`, `2,476` `Trip_Hash_ID`, cân bằng `600` dòng mỗi khoảng trong `5` khoảng rời, `0` cột `mmsi`/`trip_id` thô).
   - Chọn tàu (ẩn danh `Vessel_Hash_ID`) và cụm bến (`2` bến / `4` bến) -> hiển thị 4 thẻ KPI ETA dự báo (`Pred_Hours` từ mô hình AI thật), biên an toàn hoặc khoảng Conformal `E0`/`E4`, cảnh báo lệch lịch (ghi chú rõ `Self_Reported_Offset_h` là tham số mô phỏng `rng(42)`), hồ sơ thông số đối chiếu trung vị đội tàu, diễn biến hành trình và bản đồ quỹ đạo hướng về cảng đích.
2. **Tab 2 - `2. Hiệu quả điều phối & Rủi ro` (Bố cục song song trái-phải + Bảng chi tiết):**
   - **Tổng hợp rủi ro & Cảnh báo trùng bến:** Lọc theo khung thời gian đến, chỉnh đơn giá lưu tàu / nhân công ILWU (`56.85 USD/giờ/người`, tổ `12` người = `682.20 USD/giờ`) / Demurrage (`15,800 - 90,500 USD/ngày`), hiển thị cảnh báo trùng cầu bến (`< 4.0` giờ), biểu đồ tỷ trọng rủi ro và dải phân bổ bến.
   - **Đánh giá hiệu quả điều phối thực tế & Danh sách hành động:** Đối chiếu 4 chỉ số vận hành cảng (*Cảng chờ tàu*, *Cập bến đúng lịch %*, *Đúng giờ đón hoa tiêu %*, *Tàu neo chờ bến*) khi có `Target_Hours`, kèm bảng danh sách hành động và nút tải `.csv`.
3. **Tab 3 - `3. Thống kê Đội tàu & Lưu lượng` (Tổng quan + Bản đồ + `tech_mode`):**
   - Thống kê theo tàu duy nhất (`Vessel_Hash_ID`, bản tin mới nhất) qua đủ **5 khoảng rời đóng bên phải**, cho phép chuyển nhanh giữa **`Dự báo cập bến`** và **`Thực tế hành trình`**, kèm biểu đồ lưu lượng và cơ cấu Tàu hàng/Tàu dầu.
   - Bản đồ cụm cảng đích kích thước lớn (`height = 500px`) tự động zoom vào khu vực cảng đích (Tàu hàng `70-79` / Tàu dầu `80-89`), kèm xếp hạng yếu tố ảnh hưởng ETA và bảng đối chứng `3-Seed` (`experiment_log.csv`, `benchmark_5horizons`, `wilcoxon_summary`, `shap_3m`, `m7_plus`, `AccTEMPO`, `WAPE/MASE`) khi bật `Chế độ Kỹ thuật`.

---

## 4. Hướng Dẫn Khởi Chạy Ứng Dụng Demo

### Bước 1: Chuẩn bị môi trường
Cài đặt đầy đủ thư viện chuẩn của nhóm từ `03_SourceCode/requirements.txt`:

```bash
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

### Bước 2: Chạy ứng dụng Streamlit
Từ thư mục gốc dự án, thực thi lệnh:

```bash
python -m streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py
```

Ứng dụng sẽ tự động mở trên trình duyệt tại địa chỉ `http://localhost:8501`.

---

## 5. Phân Công Trách Nhiệm

- **Đỗ Văn Lộc (`TV02` - Thư ký):** Thiết kế sơ đồ Use Case (`Demo_User_Flow.drawio`) & đặc tả Use Case, lập trình và nâng cấp ứng dụng 3 tab `app.py`, đồng bộ `demo_app/` & `07_Demo/`, chuẩn bị kịch bản thuyết trình, chụp ảnh màn hình 3 tab (`demo1.png`, `demo2.png`, `demo3.png`) và quay video demo màn hình dự phòng (`Demo_Video_Nhom03.mp4`).
- **Quách Tuấn Kiệt (`TV03`):** Cung cấp bộ dữ liệu mẫu `demo_sample_3000.*` đủ 5 khoảng rời dùng `Trip_Hash_ID` và kiểm thử tái lập môi trường.
- **Võ Đình Kiên (`TV01`):** Cung cấp trọng số 3-Seed `C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5)` / `m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib` (`Thực nghiệm 27`) và kiểm duyệt nghiệm thu.
