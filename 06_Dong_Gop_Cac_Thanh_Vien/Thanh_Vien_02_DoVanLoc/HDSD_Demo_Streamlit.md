# Hướng Dẫn Cài Đặt và Sử Dụng Web Demo Streamlit (`app.py`)

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Nhóm 03 - DS317.R11)
- **Tác giả:** Đỗ Văn Lộc (MSSV: 24520977)
- **Vị trí mã nguồn:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py`

---

## 1. Yêu Cầu Môi Trường

Cài đặt thư viện chuẩn của nhóm (hỗ trợ Python 3.10 - 3.14):

```bash
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

---

## 2. Trọng Số Mô Hình Thật

- Kho Git đã có sẵn trọng số thật của `04_Baseline_Ridge` (`ridge_raw_cc_model.joblib`).
- Để chạy trọng số thật của **CatBoost / LightGBM / XGBoost** (`M3`, `M4`, `M5`, `M6`, `M7`), tải 2 gói nén từ Kaggle Output hoặc Google Drive nhóm (`00_Quan_Ly_Va_Tai_Lieu_Chung/Nhom_03.txt`):
  - `runner1_saved_models.zip` (72.98 MB)
  - `runner2_saved_models.zip` (74.40 MB)
- Đặt 2 tệp `.zip` vào `05_Output_Cac_Notebook/` (ứng dụng sẽ tự động trích xuất và nạp trọng số `.cbm` / `.json` / `.txt` tương ứng).

---

## 3. Khởi Chạy Ứng Dụng

Từ thư mục gốc `-n-DS317`, chạy lệnh:

```bash
python -m streamlit run 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py
```

Ứng dụng mở tại `http://localhost:8501` (hoặc bấm đúp `Mo_Web_Demo.bat`) với 4 tab phục vụ Trung tâm Điều độ Cầu bến:
1. **Điều độ Cầu Bến (JIT):** Suy luận Predicted ATA, khoảng an toàn 90%, cảnh báo rủi ro (`XANH`/`VÀNG`/`ĐỎ`), biểu đồ Gantt phát hiện xung đột bến, hàng đợi 3 nhóm chân trời (`< 24h`, `24h - 72h`, `72h - 168h`), ước tính Demurrage/ILWU và xuất file `.csv`.
2. **Theo dõi Hành trình & Sai số:** Bản đồ vị trí tàu và đánh giá độ chính xác theo 3 nhóm chân trời.
3. **Giám sát Dữ liệu & Cảnh báo:** Cảnh báo sức khỏe dữ liệu đo trực tiếp trên luồng đang nạp (độ phủ RTMA, tọa độ bến, tỷ trọng `> 168h`, lỗi vận tốc/trùng lặp, biến động quý), Radar chất lượng dữ liệu và xu hướng 4 Quý.
4. **Phân tích Đội tàu & Lưu lượng:** Yếu tố ảnh hưởng ETA, phân bổ chân trời, bản đồ đội tàu Cargo/Tanker.

> **Chế độ Kỹ thuật / Đối soát Báo cáo:** Công tắc ở cuối sidebar (mặc định TẮT) cho phép mở khóa các bảng đối soát kỹ thuật (chuỗi biến đổi đặc trưng `X`, đường dẫn trọng số, bảng 6 chiều DAMA chi tiết và bảng thực nghiệm `Runner_v2/`).

