# 01 - Báo Cáo Đồ Án Cuối Kỳ (`01_BaoCao/`)

Thư mục này lưu trữ văn bản Báo cáo Đồ án Cuối kỳ hoàn chỉnh dưới hai định dạng Microsoft Word (`.docx`) và Adobe PDF (`.pdf`) của **Nhóm 03 (Lớp DS317.R11)** cho đề tài **Dự báo Thời điểm Cập Cảng của Tàu Biển Thay Thế ETA Tự Khai Báo** (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*).

---

## 1. Quy Cách Báo Cáo theo Chuẩn Môn Học DS317

- **Dung lượng quy chuẩn:** 30 - 50 trang (không tính trang bìa, mục lục và phụ lục).
- **Định dạng nộp bài:**
  - `DS317_R11_Nhom03_BaoCao.docx`: Bản Word phục vụ chấm điểm và kiểm tra đạo văn.
  - `DS317_R11_Nhom03_BaoCao.pdf`: Bản xuất PDF chính thức lưu trữ thư viện.
- **Quy chuẩn ký hiệu & văn bản:** Sử dụng dấu chấm `.` làm dấu thập phân (ví dụ: `21.64`), 100% dấu gạch ngang tiêu chuẩn `-` (ASCII 0x2D), công thức toán học chuẩn LaTeX/OMML, trích dẫn tài liệu tham khảo chuẩn IEEE.

---

## 2. Bố Cục 7 Chương Cốt Lõi và Phân Công Biên Soạn

| Chương | Tên chương và Trọng tâm nghiên cứu | Thành viên chủ trì | Thành viên phối hợp | Tệp nguồn số liệu chính |
| :---: | :--- | :--- | :--- | :--- |
| **Chương 1** | **Tổng quan Đề tài & Bối cảnh Doanh nghiệp:** Bài toán sai lệch ETA tự khai báo, bối cảnh chuỗi cung ứng cảng biển, chi phí thuê/lưu tàu (15,800 - 90,500 USD/ngày), đơn giá bốc xếp ILWU (56.85 USD/giờ/người, tối thiểu 4 giờ = 227.40 USD/người/lượt, tổ 12 người), mục tiêu và phạm vi đề tài. | **Võ Đình Kiên** | **Đỗ Văn Lộc** | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/` |
| **Chương 2** | **Khảo sát Hiện trạng & Cơ sở Lý thuyết:** Khảo sát 6 công trình SOTA hàng hải quốc tế; cơ sở lý thuyết 7 mô hình Engine v2 (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) và baseline kiểm chứng (`Ridge`, `Dummy`); chuẩn chất lượng dữ liệu DAMA/ISO 8000; lý thuyết Conformal Prediction và Asymmetric Loss. | **Nguyễn Hữu Bảo Lộc** | **Lê Sỹ Liêm** | `00_Quan_Ly_Va_Tai_Lieu_Chung/TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`, `Dinh_nghia_ham_toan_hoc.docx` |
| **Chương 3** | **Khám phá Dữ liệu & Kiểm toán Chất lượng 6 Chiều DAMA:** Kiểm toán 6 chiều chất lượng DAMA trên `208,622,888` bản ghi `RAW_18` vs `96,998,859` bản ghi `PREP_27`; giám sát Data Drift qua 4 Quý (Q1-Q4); phân tích tương quan Pearson ($r = +0.35068$ full) và Spearman ($\rho = +0.62287$ mẫu) cùng từ điển 27 thuộc tính. | **Quách Tuấn Kiệt** | **Huỳnh Chí Kiên** | `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/` |
| **Chương 4** | **Đề xuất Kỹ thuật Khai phá Dữ liệu & Kiến trúc Engine v2.1 (3 Seeds):** Thiết kế pipeline 2-Pass; cơ chế Time-based Split `80/10/10` theo `trip_id` ngăn chặn rò rỉ dữ liệu; chi tiết 8 Module (`M1`–`M8`) và kết hợp `C0`–`C3`. | **Võ Đình Kiên** | **Trần Hồng Lĩnh** | `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/`, `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/` |
| **Chương 5** | **Kết quả Thực nghiệm 3-Seed, Kiểm định Thống kê & Thảo luận:** Kết quả 3 seeds `42, 100, 999` (`Mean ± Std`) qua 7 mô hình × 3 Fold (`M1`–`M8`, `C0`–`C3`); phân tầng (`All`, `LE_168h`, `GT_168h`, 4 nhóm `<=24h / 24-72h / 72-168h / >168h`); kiểm định Wilcoxon Holm-Bonferroni; SHAP; Error Analysis 20 chuyến Fold 3; ROI 3-seed (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`). | **Cả nhóm** (Võ Đình Kiên tổng hợp) | **Lê Sỹ Liêm & Huỳnh Chí Kiên** | `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`, `06_Results/` |
| **Chương 6** | **Triển khai Ứng dụng Demo Web BI Dashboard & Giám sát Trôi (PSI/JSD):** Kiến trúc ứng dụng Streamlit (`03_SourceCode/demo_app/app.py`), tab điều độ cầu bến 3-seed, What-if simulation, giám sát CLDL DAMA + `PSI (> 0.25) / JSD`, 4 chế độ lỗi & Champion–Challenger. | **Đỗ Văn Lộc** | **Quách Tuấn Kiệt** | `07_Demo/`, `03_SourceCode/demo_app/`, `04_Data/demo_sample_3000.*` |
| **Chương 7** | **Kết luận, Đạo đức AI, Tuân thủ Pháp lý & Hướng Phát triển:** Tổng kết đóng góp đề tài; tuân thủ Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Luật Dữ liệu 60/2024/QH15 (cơ chế ẩn danh `MMSI` -> `Vessel_Hash_ID`); khai báo sử dụng AI minh bạch; hạn chế và hướng mở rộng. | **Nguyễn Hữu Bảo Lộc** | **Võ Đình Kiên** | `08_QuanLyNhom/` |

---

## 3. Danh Mục Tệp Bàn Giao

- `DS317_R11_Nhom03_BaoCao.docx`: Báo cáo chính thức (Word).
- `DS317_R11_Nhom03_BaoCao.pdf`: Báo cáo chính thức (PDF).
- `Phu_Luc_Chuyen_De/` (nếu có): Tập hợp các tài liệu kỹ thuật phụ trợ.
