# Hướng Dẫn Cài Đặt và Sử dụng Web Demo Streamlit (`app.py`)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Nhóm 03 - DS317.R11)
- **Tác giả:** Đỗ Văn Lộc (MSSV: 24520977)
- **Vị trí mã nguồn:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py` (được đóng gói đồng bộ sang `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py`)

---

## 1. Yêu Cầu Môi Trường

Cài đặt thư viện chuẩn của nhóm (hỗ trợ Python 3.10 - 3.14):

```bash
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

---

## 2. Trọng Số Mô Hình Thật (Chuẩn 3 Seeds - Engine v2.1)

- Toàn bộ `10` cấu hình mô hình trong `config.yaml` đều đã có sẵn trọng số thật tại chỗ (nằm dưới ngưỡng 100 MB của GitHub, không cần tải thêm file ZIP):
  - **9 mô hình 3-Seed (`Seed 42, Fold 3`)** trong `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/09_Modules/` và `10_Combined_Enrichment/` (kèm bản sao dự phòng trong `saved_models/`): `Combined C3_Full_Log1p` (XGBoost - mặc định, 57 đặc trưng), `Combined C2_Plus_M4_M8` (CatBoost, 57 đặc trưng), `M5 T1_all20_log1p` (CatBoost), `M5 ST2_mi12_log1p` (CatBoost), `M4 RTMA_32` (CatBoost), `M7_Adaptive Conformal` (CatBoost), `M6 V3_a2.5` (CatBoost & LightGBM), `00_Baseline B0` (XGBoost), dùng bộ hiệu chuẩn Conformal thật `m7_plus_demo_calibrator_seed42_fold3.joblib`.
  - **Baseline Ridge tối thiểu:** `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/04_Baseline_Ridge/saved_models/ridge_raw_cc_model.joblib`.

---

## 3. Khởi Chạy Ứng Dụng

Từ thư mục gốc `DS317_DoAn_Nhom03_TongHop`, chạy một trong hai lệnh sau:

```bash
python -m streamlit run 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py
# Hoặc chạy từ bản đóng gói hồ sơ nộp:
python -m streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py
```

Ứng dụng mở tại `http://localhost:8501` (hoặc bấm đúp `Mo_Web_Demo.bat`) với 4 tab phục vụ Trung tâm Điều độ Cầu bến:
1. **Điều độ Cầu Bến (Chính):** Giao diện tác nghiệp chính hiển thị giờ cập bến dự kiến, khung giờ an toàn 90%, cảnh báo lệch lịch (`XANH`/`VÀNG`/`ĐỎ`), biểu đồ Gantt phát hiện trùng giờ bến, lọc theo khung thời gian đến (`Dưới 24 giờ`, `24 - 72 giờ`, `3 - 7 ngày`), tính phí lưu tàu/bốc xếp và xuất file `.csv`.
2. **Mô phỏng Kịch bản & Hành trình:** Thử nghiệm thay đổi vận tốc, cự ly, mớn nước, gió biển (What-if Simulation), bản đồ tuyến tàu -> bến đích và bảng độ chính xác thực tế.
3. **Giám sát Dữ liệu & Cảnh báo:** Cảnh báo sức khỏe dữ liệu đo trực tiếp trên luồng AIS, Radar 6 chiều DAMA, **giám sát trôi phân phối `PSI` (> 0.25) / `JSD`**, 4 chế độ lỗi (`F1–F4`) và chiến lược tái huấn luyện Champion–Challenger.
4. **Thống kê Đội tàu & Lưu lượng:** Yếu tố ảnh hưởng ETA, phân bổ thời gian cập bến, bản đồ tàu hàng/tàu dầu.

> **Chế độ Kỹ thuật / Đối soát Báo cáo:** Công tắc ở cuối sidebar (mặc định TẮT) cho phép mở khóa các bảng đối soát kỹ thuật (chuỗi biến đổi đặc trưng `X`, đường dẫn trọng số 3-seed, bảng 6 chiều DAMA chi tiết và nhật ký thực nghiệm 3-seed `06_Results/experiment_log.csv`).
