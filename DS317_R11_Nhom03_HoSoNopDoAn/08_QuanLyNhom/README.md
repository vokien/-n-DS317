# 08 - Quản Lý Nhóm, Biên Bản Họp & Đạo Đức AI (`08_QuanLyNhom/`)

Thư mục này quản lý toàn bộ hồ sơ hành chính, nhật ký thực nghiệm kỹ thuật, biên bản họp nhóm, bảng đánh giá mức độ đóng góp của từng thành viên và tài liệu tuân thủ pháp lý, liêm chính học thuật của **Nhóm 03 (Lớp DS317.R11)** trong học phần **DS317 - Khai phá dữ liệu trong doanh nghiệp**.

---

## 1. Cấu Trúc Các Văn Bản Quản Lý

```text
08_QuanLyNhom/
├── Lab3_DS317.R11_Nhom03_ThuyetMinh.docx         <- Thuyết minh đề tài Lab 3 đã duyệt
├── Lab3_DS317.R11_Nhom03_PhanCong.docx            <- Phân công giai đoạn đầu từ Lab 3
├── Lab3_DS317.R11_Nhom03_DataInventory.xlsx       <- Hồ sơ kiểm kê dữ liệu 7 tiêu chí
├── Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.docx   <- Tuân thủ Luật 91/2025/QH15 & Luật 60/2024/QH15
├── Ban_Khai_Bao_Su_Dung_AI.docx                   <- Bản khai báo sử dụng công cụ AI minh bạch
├── Bang_Danh_Gia_Dong_Gop_Cuoi_Ky.md              <- Bảng đánh giá đóng góp % cuối kỳ 7/7 thành viên (tổng 100.00%, chờ ký xác nhận)
├── Bien_Ban_Hop_Nhom_Sau_Lab3.md                  <- Biên bản họp nhóm giai đoạn sau Lab 3 (mốc ngày/giờ theo tiến trình Git, chờ Nhóm trưởng xác nhận)
├── Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md          <- Nhật ký đối chiếu Lab 3 -> Engine v2.1 -> Đợt 26 & Thực nghiệm 27
├── Nhat_Ky_Thuc_Nghiem_Tong_Hop.md                <- Nhật ký thực nghiệm tổng hợp (đủ tới Đợt 26 & Thực nghiệm 27)
├── Mau_Bang_Danh_Gia_Dong_Gop_Cuoi_Ky.md          <- Khung mẫu bảng % đóng góp
├── Mau_Bien_Ban_Hop_Nhom.md                       <- Khung mẫu biên bản họp nhóm
└── README.md
```

---

## 2. Danh Sách 7 Thành Viên và Tỷ Lệ Đóng Góp Dự Kiến

Nhóm 03 hoạt động theo cơ chế phối hợp đa tác tử, phân quyền rõ ràng theo thế mạnh chuyên môn:

| STT | Họ và Tên | MSSV | Vai trò trong nhóm | Trách nhiệm chính trong đồ án (Engine v2.1 - 3 Seeds) | Đóng góp |
| :-: | :--- | :---: | :--- | :--- | :---: |
| 1 | **Võ Đình Kiên** | `24520893` | **Nhóm trưởng** | Kiến trúc Pipeline dữ liệu lớn 2-Pass, quản trị repo, điều phối **Engine v2.1 3-Seed** (`49` notebook, M4 RTMA, C0-C3, SHAP 3.48M & Wilcoxon 35 cặp), tích hợp Báo cáo cuối kỳ. | `14.29%` *(Xem `Bang_Danh_Gia...md`)* |
| 2 | **Đỗ Văn Lộc** | `24520977` | **Thư ký** | Phát triển ứng dụng Web Demo Streamlit (`app.py`), xuất model C2/C3 (`GPU03`), kịch bản & video Demo, tập hợp biên bản họp nhóm. | `14.28%` *(Xem `Bang_Danh_Gia...md`)* |
| 3 | **Quách Tuấn Kiệt** | `24520911` | Thành viên | Data Inventory 7 tiêu chí, kiểm toán 6 chiều DAMA, từ điển 27 thuộc tính, trích xuất bộ dữ liệu mẫu demo, Module M3 Feature Engineering. | `14.29%` *(Xem `Bang_Danh_Gia...md`)* |
| 4 | **Huỳnh Chí Kiên** | `24520880` | Thành viên | Biểu đồ chất lượng cao ($DPI \ge 300$), Module M1 Outlier, tổng hợp SHAP toàn tập `~3.48M` dòng (`shap_3m/`). | `14.29%` *(Xem `Bang_Danh_Gia...md`)* |
| 5 | **Nguyễn Hữu Bảo Lộc** | `24520983` | Thành viên | Khảo sát SOTA 6 bài báo quốc tế, danh mục IEEE `references.bib`, Module M5 (MI & `log1p`), soạn thảo tài liệu Pháp lý & Đạo đức AI. | `14.29%` *(Xem `Bang_Danh_Gia...md`)* |
| 6 | **Lê Sỹ Liêm** | `24520951` | Thành viên | Kiểm định Wilcoxon 35 cặp × 9 lượt, giám sát độ trôi PSI/JSD, Module M7 Adaptive Conformal Prediction, mô hình ROI 3-seed. | `14.28%` *(Xem `Bang_Danh_Gia...md`)* |
| 7 | **Trần Hồng Lĩnh** | `24520970` | Thành viên | Huấn luyện Baseline Ridge, Module M6 (Asymmetric Loss 7 mô hình), phân tích 20 Case Study lỗi ẩn danh, chủ trì toàn bộ bộ Slide Bảo vệ 10 phần. | `14.28%` *(Xem `Bang_Danh_Gia...md`)* |

---

## 3. Nhật Ký Kỹ Thuật và Lịch sử Phiên bản Engine

- **Nâng cấp từ Engine v1/v2 sang Engine v2.1 (Chuẩn 3 Seeds `[42, 100, 999]`):** Minh bạch hóa quá trình khắc phục rò rỉ dữ liệu, chuẩn hóa tách `80/10/10` (`Fit / Val_ES / Val_Cal`) theo `trip_id`, khôi phục NaN gốc Q1, cô lập từng module M1-M8 và xác minh parity `2,268` lượt qua `49/49` notebook xuất model ([`parity_audit_cpu_vs_gpu_3seeds.csv`](../06_Results/Engine_v2_1_3Seeds/parity_audit_cpu_vs_gpu_3seeds.csv)).

---

## 4. Tuân Thủ Pháp Lý và Đạo Đức AI

- **Tuân thủ pháp luật Việt Nam:**
  - **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15:** Toàn bộ định danh định vị tàu biển thật (`MMSI`) đều được ẩn danh hóa một chiều thành mã định danh giả lập ngẫu nhiên (`Vessel_Hash_ID`) trước khi công bố và tích hợp lên Web Demo.
  - **Luật Dữ liệu 60/2024/QH15:** Dữ liệu NOAA AIS và NOAA RTMA được khai thác hợp pháp theo chính sách truy cập mở (Public Domain) của Chính phủ Hoa Kỳ phục vụ mục đích nghiên cứu học thuật phi thương mại.
- **Liêm chính học thuật & Khai báo sử dụng AI:**
  - Nhóm công khai minh bạch việc sử dụng các công cụ AI tạo sinh và trợ lý lập trình (Google Antigravity / Gemini, ChatGPT / Codex, Claude Code) ở mức hỗ trợ soạn thảo tài liệu, tái cấu trúc mã nguồn, vẽ biểu đồ và viết script kiểm chứng; toàn bộ chi tiết công cụ, phạm vi, mức độ và cách kiểm chứng của 7/7 thành viên được kê khai đầy đủ tại `Ban_Khai_Bao_Su_Dung_AI.docx`. Mọi số liệu thực nghiệm đều chạy trực tiếp trên Kaggle từ dữ liệu thật.
  - Toàn bộ kết quả thực nghiệm, số liệu đo lường và nhận định khoa học đều được chạy thực chứng 100% trên dữ liệu thật, không có hiện tượng bịa đặt số liệu hay gian lận học thuật.

---

## 5. Phân Công Quản Trị Thư Mục

- **Võ Đình Kiên & Đỗ Văn Lộc:** Chủ trì quản lý và cập nhật tiến độ biên bản họp nhóm, bảng đánh giá thành viên.
- **Nguyễn Hữu Bảo Lộc:** Hoàn thiện tài liệu Pháp lý và Đạo đức AI.
