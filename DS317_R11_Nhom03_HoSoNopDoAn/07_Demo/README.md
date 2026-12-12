# 07 - Chương Trình Demo & Video Minh Họa Dự Phòng (`07_Demo/`)

Thư mục này quản lý các sản phẩm phục vụ phần trình diễn trực tiếp (Live Demonstration) ứng dụng khai phá dữ liệu của **Nhóm 03 (Lớp DS317.R11)** cho đề tài **Dự báo Thời điểm Cập Cảng của Tàu Biển Thay Thế ETA Tự Khai Báo**.

---

## 1. Mục Tiêu và Tỷ Trọng Điểm của Phần Demo

> [!IMPORTANT]
> **Vai trò trong cơ cấu điểm A4:**
> - Chương trình Demo chiếm **50% điểm sản phẩm cuối kỳ (A4)** theo quy định của học phần DS317.
> - Yêu cầu bắt buộc: Phải kết nối trực tiếp với trọng số mô hình thật đã huấn luyện, tích hợp BI Dashboard tương tác giám sát CLDL DAMA 6 chiều, hỗ trợ người dùng nhập liệu/chọn tàu để suy luận thời gian thực và đưa ra khuyến nghị điều độ luồng lạch.

---

## 2. Cấu Trúc Các Sản Phẩm Bàn Giao

```text
07_Demo/
├── HDSD_Demo_Streamlit.md                 <- Hướng dẫn cài đặt và vận hành Web Demo 3-Seed
├── Kich_Ban_Demo_3_Phut.md                <- Kịch bản trình diễn 4 bước (<= 3 phút)
├── DS317_R11_Nhom03_Demo_Video.mp4        <- Video quay màn hình dự phòng (bổ sung trước bảo vệ)
└── README.md
```

---

## 3. Kiến Trúc Ứng Dụng Web Demo Streamlit (`03_SourceCode/demo_app/app.py`)

Mã nguồn đóng gói đồng bộ tại [`../03_SourceCode/demo_app/app.py`](../03_SourceCode/demo_app/) (gốc phát triển tại [`06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/`](../../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py)), chạy trên **10 mô hình trọng số thật** (`9` mô hình 3-Seed `C3/C2/M5/M4/M7/M6/B0` kèm calibrator thật **`M7+ E4_Asym_Norm`** + `Ridge` cơ sở):
1. **Tab 1 - Điều độ Cầu Bến (Chính):** Nạp dữ liệu AIS Quý 4 (`04_Data/demo_sample_3000.parquet`), chọn tàu (ẩn danh `Vessel_Hash_ID`), hiển thị ETA dự báo, khung giờ an toàn Conformal 90%, cảnh báo trễ cầu, biểu đồ Gantt & chi phí ILWU/Demurrage.
2. **Tab 2 - Mô phỏng Kịch bản & Hành trình (What-if):** Điều chỉnh `sog`, cự ly, gió biển RTMA -> chạy lại pipeline tiền xử lý và dự báo thời gian thực trên bản đồ tuyến tàu.
3. **Tab 3 - Giám sát CLDL & Trôi phân phối (PSI / JSD):** 5 cảnh báo sức khỏe luồng AIS, Radar 6 chiều DAMA-DMBOK (`RAW18 -> PREP27`), xu hướng 4 Quý, **giám sát `PSI` (> 0.25) / `JSD`**, 4 chế độ lỗi (`F1–F4`) và chiến lược tái huấn luyện Champion–Challenger.
4. **Tab 4 - Thống kê Đội tàu & Đối soát Báo cáo (`tech_mode`):** Yếu tố tương quan ETA, phân bổ thời gian, bản đồ tàu hàng/dầu và bảng đối soát `06_Results/experiment_log.csv` (303 dòng 3-seed).

---

## 4. Hướng Dẫn Khởi Chạy Ứng Dụng Demo

### Bước 1: Chuẩn bị môi trường
Đảm bảo đã cài đặt các thư viện cần thiết từ `03_SourceCode/requirements.txt`:

```bash
pip install streamlit plotly pandas numpy joblib catboost
```

### Bước 2: Chạy ứng dụng Streamlit
Từ thư mục gốc dự án, thực thi lệnh:

```bash
python -m streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py
```

Ứng dụng sẽ tự động mở trên trình duyệt tại địa chỉ: `http://localhost:8501`. Thời gian nạp dữ liệu mẫu và mô hình được tối ưu hóa tải trong vòng dưới 2.0 giây.

---

## 5. Phân Công Trách Nhiệm

- **Đỗ Văn Lộc (Thư ký):** Lập trình toàn bộ ứng dụng `app.py`, thiết kế giao diện UI/UX tương tác, chuẩn bị kịch bản thuyết trình và quay video demo màn hình dự phòng ($\le 3$ phút).
- **Quách Tuấn Kiệt:** Cung cấp bộ dữ liệu mẫu nhẹ (`demo_sample_3000.*`) và số liệu DAMA tích hợp vào Tab 1.
- **Võ Đình Kiên:** Cung cấp mã nạp trọng số mô hình CatBoost và kiểm thử hiệu năng suy luận.
