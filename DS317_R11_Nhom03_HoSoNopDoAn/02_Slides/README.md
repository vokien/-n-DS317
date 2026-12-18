# 02 - Slide Báo Cáo Bảo Vệ Đồ Án Cuối Kỳ (`02_Slides/`)

Thư mục này lưu trữ bộ Slide trình chiếu phục vụ buổi báo cáo và bảo vệ đồ án môn học **DS317 - Khai phá dữ liệu trong doanh nghiệp** của **Nhóm 03 (Lớp DS317.R11)**.

---

## 1. Quy Cách Bộ Slide Bảo Vệ

- **Thời lượng thuyết trình quy chuẩn:** 15 - 20 phút (kèm 5 - 10 phút trả lời câu hỏi phản biện của hội đồng giảng viên).
- **Định dạng bàn giao:**
  - `DS317_R11_Nhom03_Slides.pptx`: Bản trình chiếu gốc PowerPoint phục vụ hiệu ứng và trình bày.
  - `DS317_R11_Nhom03_Slides.pdf`: Bản xuất PDF cố định layout để nộp và lưu trữ.
- **Tiêu chuẩn thiết kế:** Tỷ lệ khung hình 16:9, màu sắc nhận diện thương hiệu hàng hải chuyên nghiệp, tích hợp biểu đồ chất lượng cao ($DPI \ge 300$) và ảnh chụp màn hình ứng dụng Demo thực tế.

---

## 2. Cấu Trúc 10 Phần Trình Bày Chuẩn Môn Học

| Phần | Nội dung trình bày trên Slide | Thời lượng dự kiến | Thành viên trình bày chính |
| :---: | :--- | :---: | :--- |
| **Phần 1** | **Giới thiệu Đề tài & Bối cảnh Nghiệp vụ:** Nỗi đau doanh nghiệp cảng biển (sai lệch ETA tự khai báo, chi phí thuê tàu 15,800 - 90,500 USD/ngày, nhân công ILWU 56.85 USD/giờ/người tối thiểu 4 giờ = 227.40 USD/lượt, tổ 12 người), mục tiêu giải pháp AI khách quan. | 1.5 phút | **Võ Đình Kiên** |
| **Phần 2** | **Khảo sát SOTA & Cơ sở Lý thuyết:** Đối chuẩn 6 bài báo quốc tế, lựa chọn 7 mô hình Engine v2.1 (3 seeds) (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`), chuẩn DAMA/ISO 8000, lý thuyết Conformal Prediction và Asymmetric Loss. | 1.5 phút | **Nguyễn Hữu Bảo Lộc** |
| **Phần 3** | **Tài sản Dữ liệu & Kiểm toán 6 Chiều DAMA:** Minh chứng kiểm toán DAMA trên `208,622,888` dòng `RAW_18` vs `96,998,859` dòng `PREP_27`, Pearson $r = +0.35068$ (full) và Spearman $\rho = +0.62287$ (mẫu), kiểm soát Data Drift 4 Quý (`fig7_dama_quarterly_before_after_6dims`). | 2.0 phút | **Quách Tuấn Kiệt** |
| **Phần 4** | **Kiến trúc Pipeline Tiền Xử Lý 2-Pass:** Quy trình xử lý dữ liệu lớn streaming PyArrow, khử trùng lặp 7 ngày, cơ chế Time-based Split ngăn chặn rò rỉ tương lai (`80/10/10 Fit/Val_ES/Val_Cal`). | 1.5 phút | **Võ Đình Kiên** |
| **Phần 5** | **Thiết Kế Chuỗi Thực Nghiệm Ablation 8 Module (`M1-M8` + `C0-C3`):** Thiết kế bài bản chuỗi nghiên cứu thành phần từ lọc ngoại lai, điền khuyết đến tích hợp thời tiết RTMA, làm giàu cụm/chuỗi M8 và kết hợp đa module. | 2.0 phút | **Huỳnh Chí Kiên & Trần Hồng Lĩnh** |
| **Phần 6** | **Kết Quả Thực Nghiệm & Kiểm Định Thống Kê (3 Seeds `42, 100, 999`, sau RTMA `q1..q4`):** Kỷ lục toàn cục `C2_Plus_M4_M8 XGBoost = 106.5993 ± 3.3704h` (`CatBoost = 106.6108 ± 3.4548h`, `R2 = 0.0565`), kỷ lục điều phối `LE_168h C3_Full_Log1p XGBoost = 20.9445 ± 0.3513h` (`R2 = 0.2211`); kiểm định Wilcoxon 35 cặp × 7 mô hình × 9 lượt (`21,924` dòng, Holm-Bonferroni, bản `10/12`). | 2.5 phút | **Lê Sỹ Liêm** |
| **Phần 7** | **Giải Thích Mô Hình (SHAP ~3.48M dòng) & Phân Tích Lỗi Case Study:** TreeSHAP toàn tập Eval Fold 3 (12 cấu hình × 2 mô hình = `24` lượt) và 20 Case Studies ẩn danh `Vessel_Hash_ID`. | 1.5 phút | **Huỳnh Chí Kiên & Trần Hồng Lĩnh** |
| **Phần 8** | **Tối Ưu Nghiệp Vụ Cảng Biển & Business ROI:** Hiệu quả cắt giảm dự báo sớm `Underpred` xuống `40.73%` (`M6 V3`); thu hẹp `MPIW` `-77.6h..-87.0h` giữ `PICP >= 90.90%` (`M7_Adaptive`); quy đổi **ROI 3-Seed = `1,269.07%`** (`\$2,053,612.32/năm` Gross, `\$1,903,612.32/năm` Net). | 1.5 phút | **Trần Hồng Lĩnh & Lê Sỹ Liêm** |
| **Phần 9** | **Trực Quan Hóa Demo Web Streamlit & BI Dashboard:** Trình diễn trực tiếp luồng tác nghiệp trên ứng dụng Web: theo dõi CLDL DAMA, phân tích phân phối, suy luận ETA thời gian thực từ trọng số thật. | 2.0 phút | **Đỗ Văn Lộc** |
| **Phần 10** | **Kết Luận, Pháp Lý, Đạo Đức AI & Hướng Mở Rộng:** Tuân thủ Luật BV dữ liệu cá nhân 91/2025/QH15, khai báo sử dụng AI minh bạch, tóm tắt đóng góp đồ án. | 1.0 phút | **Nguyễn Hữu Bảo Lộc** |

---

## 3. Phân Công Trách Nhiệm

- **Trần Hồng Lĩnh:** Chủ trì và thực hiện TOÀN BỘ việc thiết kế, dựng bộ Slide 10 phần (`.pptx` và `.pdf`), đồng bộ định dạng đồ họa.
- **Các thành viên còn lại:** Chỉ cung cấp nội dung, biểu đồ, số liệu đầu vào của phần mình cho Trần Hồng Lĩnh (không tự làm slide) và tham gia luyện tập thuyết trình khớp mốc 15-20 phút. Đỗ Văn Lộc cung cấp ảnh/video màn hình Demo dự phòng cho Phần 9. Võ Đình Kiên duyệt học thuật.
