# Kịch Bản Trình Diễn Chương Trình Demo (`<= 3 Phút` - Engine v2.1 3 Seeds)

- **Phụ trách Demo:** Đỗ Văn Lộc (MSSV: 24520977)
- **Thời lượng mục tiêu:** `2 phút 30 giây – 3 phút 00 giây` (chiếm **50% điểm A4**)
- **Nguồn chạy:** `python -m streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py`

---

## Lộ Trình Trình Diễn 4 Bước (`<= 3 Phút`)

1. **0:00 – 0:40 | Khởi động & Tab 1 (Điều độ Cầu Bến Chính):**
   - Nạp mặc định `3,000` bản tin AIS quý 4 (`2025-10-01` đến `2025-11-03`, `04_Data/demo_sample_3000.parquet`, `0` rò rỉ dữ liệu Train `Q1–Q3`).
   - Giới thiệu mô hình mặc định **3-Seed `Combined C3_Full_Log1p XGBoost`** (`57` đặc trưng, `LE_168h MAE = 20.89h`, trọng số thật tải trực tiếp tại chỗ, biên tin cậy từ **`m7_plus_demo_calibrator_seed42_fold3.joblib`**).
   - Chọn 1 tàu hàng/tàu dầu -> hiển thị **ETA dự báo**, **biên an toàn Conformal 90%**, cảnh báo lệch lịch (`XANH/VÀNG/ĐỎ`), biểu đồ Gantt cầu bến và quy đổi chi phí lưu tàu/nhân công ILWU.
2. **0:40 – 1:25 | Tab 2 (Mô phỏng Kịch bản & Hành trình What-if):**
   - Điều chỉnh thanh trượt vận tốc (`sog`), cự ly còn lại (`Dist_To_Berth_NM`), tốc độ gió RTMA -> hệ thống chạy lại pipeline tiền xử lý góc `sin/cos` & suy luận thời gian thực, cập nhật ngay ETA mới và độ dịch chuyển lịch cầu bến.
3. **1:25 – 2:10 | Tab 3 (Giám sát CLDL & Trôi phân phối PSI / JSD):**
   - Chỉ ra `5` cảnh báo sức khỏe luồng AIS đang nạp, biểu đồ **Radar 6 chiều DAMA-DMBOK** (`RAW18 -> PREP27`) và xu hướng 4 quý.
   - Giới thiệu bảng **Giám sát Trôi phân phối `PSI` (> 0.25) & `JSD`** (`sog` ổn định `0.0249`, `Dist_To_Berth_NM` & `Target_Hours` vượt `0.25` kích hoạt cảnh báo drift), cùng `4` chế độ lỗi (`F1–F4`) và cơ chế tái huấn luyện **Champion–Challenger**.
4. **2:10 – 2:55 | Tab 4 & Chế độ Kỹ thuật (Đối soát Báo cáo 3-Seed):**
   - Xem phân tích tương quan, phân bổ thời gian cập bến và bản đồ đội tàu hàng/dầu.
   - Bật công tắc **"Chế độ Kỹ thuật / Đối soát Báo cáo"** ở sidebar để hiển thị bảng **`06_Results/experiment_log.csv` (`303` dòng 3-seed)** chứng minh số liệu trên Demo khớp **100%** với Báo cáo cuối kỳ.

---

> **Ghi chú video dự phòng (`07_Demo/`):** Quay màn hình trọn vẹn 4 bước trên ở độ phân giải `1080p` (`<= 3 phút`, có thuyết minh) và lưu vào thư mục `07_Demo/` trên Google Drive nhóm trước ngày bảo vệ.
