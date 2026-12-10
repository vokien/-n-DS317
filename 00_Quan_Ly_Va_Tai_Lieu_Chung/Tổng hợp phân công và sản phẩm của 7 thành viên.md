# TỔNG HỢP PHÂN CÔNG VÀ SẢN PHẨM THỰC TẾ CỦA 7 THÀNH VIÊN

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (UIT)
- **Nhóm thực hiện:** Nhóm 03 (Lớp DS317.P11 / DS317.R11) - Tỷ lệ đóng góp cam kết: **14.28% / thành viên**
- **Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)
- **Phạm vi tổng hợp:** Toàn bộ tài liệu phân công trong [`00_Quan_Ly_Va_Tai_Lieu_Chung/`](README.md) (Plan tổng thể Excel, Lab 3 Thuyết minh, Hướng dẫn điều chỉnh dữ liệu thô, Kịch bản 7 Module, Nghiên cứu Conformal Prediction, Kế hoạch hoàn thiện cuối kỳ), hướng dẫn từng phân hệ mã nguồn và kiểm kê sản phẩm thực tế trên ổ đĩa (cập nhật theo trạng thái mới nhất sau khi đã cập nhật `M8`, `Engine v2.1 (3 seeds)` `70.69 MB`, đồng bộ `DS317_R11_Nhom03_HoSoNopDoAn/`).

---

## 1. Hệ thống văn bản phân công qua các giai đoạn

| Giai đoạn | Tài liệu phân công nguồn | Phạm vi điều chỉnh & điểm chuyển đổi phân công quan trọng |
| :--- | :--- | :--- |
| **GĐ1 - Khảo sát tổng quan & Xác định bài toán** | [`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`](Plan_Ke_Hoach_Tong_The_Do_An.xlsx) (6 sheet)<br>Phụ lục [`Phan_Cong_Thuyet_Minh_De_Tai.md`](Phan_Cong_Thuyet_Minh_De_Tai.md) (Mục 3, 4) | Phân bổ 6 sheet từ khảo sát 6-7 bài báo (Nguyễn Hữu Bảo Lộc), phân tích dữ liệu & DAMA (Quách Tuấn Kiệt, Huỳnh Chí Kiên), bối cảnh & Streamlit mockup (Đỗ Văn Lộc), phát biểu bài toán & Asymmetric Loss/thực nghiệm (Lê Sỹ Liêm), Baseline/ML/DL (Trần Hồng Lĩnh), Big Data stream & điều phối (Võ Đình Kiên). |
| **GĐ2 - Thuyết minh đề tài (Lab 3)** | [`Phan_Cong_Thuyet_Minh_De_Tai.md`](Phan_Cong_Thuyet_Minh_De_Tai.md) (MT 1.1 - MT 7.3) | Giao 13 mục tài liệu Word + `DataInventory.xlsx` + 4 biểu đồ EDA + `Code.ipynb` + `Slides` + `PhanCong.pdf` cho 7 thành viên (mỗi người 2-3 Mini-task). |
| **GĐ3 - Chuẩn hóa theo dữ liệu thô (`RAW_18`)** | [`HuongDan_DieuChinh_Dataset_Tho.md`](HuongDan_DieuChinh_Dataset_Tho.md) (TASK-RAW-01 - 07) | Đồng bộ số liệu theo `320,776,922` dòng pre-split / `208,622,888` dòng `RAW_18` -> `96,998,859` dòng `PREP_27`; giao 7 task chỉnh sửa trực tiếp vào từng mục của Thuyết minh, DataInventory, Code và Slides. |
| **GĐ4 - Thực nghiệm Ablation 7/8 Module (Engine v2.1 (3 seeds))** | [`Phan_cong_kich_ban_thuc_nghiem_7_module.md`](Phan_cong_kich_ban_thuc_nghiem_7_module.md)<br>[`03_Notebook_Tach_Le_Tung_Module/README.md`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/README.md)<br>[`03_Notebook_Tach_Le_Tung_Module/, 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/, 05_Notebook_Xuat_Model_3Seeds/, 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/README.md`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/, 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/, 05_Notebook_Xuat_Model_3Seeds/, 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/README.md) | Phân công 7 Module nghiên cứu: **M1** Huỳnh Chí Kiên, **M2** Đỗ Văn Lộc *(giai đoạn notebook tách lẻ)*, **M3** Quách Tuấn Kiệt, **M4** Võ Đình Kiên, **M5** Nguyễn Hữu Bảo Lộc, **M6** Trần Hồng Lĩnh, **M7** Lê Sỹ Liêm. Riêng **B0** giao Võ Đình Kiên & Trần Hồng Lĩnh; 2 Engine v2.1 (3 seeds).1 3-Seed do Võ Đình Kiên chủ trì lập trình và chạy trên Kaggle; **M8** (bổ sung từ BT5) chưa gắn cố định thành viên trong README nhưng đã được chạy hoàn tất `105` lượt trên Kaggle. |
| **GĐ5 - Nâng cấp Conformal Prediction (Hướng 2.2)** | [`Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`](Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md) | **Lê Sỹ Liêm** chủ trì thuật toán CQR & 5 độ đo (`PICP`, `MPIW`, Winkler...); **Quách Tuấn Kiệt** chuẩn bị `demo_sample_3000.parquet`; **Đỗ Văn Lộc** dựng Web Demo Streamlit; **Huỳnh Chí Kiên** vẽ biểu đồ bao phủ; **Trần Hồng Lĩnh** đưa vào Slide; **Võ Đình Kiên** đối soát khí tượng RTMA và tổng hợp. |
| **GĐ6 - Hoàn thiện & nộp đồ án cuối kỳ (Chính thức hiện hành)** | [`Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md`](K%E1%BA%BF%20ho%E1%BA%A1ch%20ho%C3%A0n%20thi%E1%BB%87n%20v%C3%A0%20ph%C3%A2n%20c%C3%B4ng%20c%C3%B4ng%20vi%E1%BB%87c%20cu%E1%BB%91i%20k%E1%BB%B3.md)<br>`README.md` của 7 thành viên trong `06_Dong_Gop_Cac_Thanh_Vien/` | **Nguyên tắc chỉ giao phần còn thiếu & giảm tải cho Trần Hồng Lĩnh** (để Lĩnh tập trung toàn bộ Slide 10 phần + Case Study lỗi):<br>- Chuyển **Chủ trì Chương 5** & **Module M4** từ Lĩnh sang **Võ Đình Kiên**.<br>- Chuyển **Module M3** (Chương 5) & **Rà soát tái lập code** từ Lĩnh sang **Quách Tuấn Kiệt**.<br>- Chuyển **Module M2** trong Chương 5 sang **Huỳnh Chí Kiên** (kèm M1).<br>- Chuyển **Đồng phụ trách ROI** sang **Lê Sỹ Liêm** làm trọn gói.<br>- Phân chia Báo cáo 7 Chương: **C1** (Đỗ Văn Lộc + Bảo Lộc mục 1.4), **C2** (Lê Sỹ Liêm), **C3** (Quách Tuấn Kiệt phần Dữ liệu/DAMA & Huỳnh Chí Kiên phần Tiền xử lý - chú ý đánh số file cá nhân), **C4** (Lê Sỹ Liêm), **C5** (Võ Đình Kiên chủ trì ghép từ 7 thành viên), **C6** (Đỗ Văn Lộc), **C7** (Võ Đình Kiên & Nguyễn Hữu Bảo Lộc). |

> [!NOTE]
> Lưu ý quy ước đánh số chương ở GĐ6: Trong `Kế hoạch hoàn thiện...md` (Phần D), báo cáo cuối kỳ có 7 chương với **Chương 2 = Dữ liệu & DAMA** (Quách Tuấn Kiệt), **Chương 3 = Tiền xử lý** (Huỳnh Chí Kiên), **Chương 4 = Kịch bản thực nghiệm & độ đo** (Lê Sỹ Liêm). Khi nộp file vào thư mục cá nhân, Quách Tuấn Kiệt đặt tên tệp là `Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.*`, còn Lê Sỹ Liêm viết thêm bản thảo `Chuong_02_Co_So_Toan_Hoc_M6_M7.md` và `Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md`. Cần đối chiếu lại số thứ tự chương khi Võ Đình Kiên tổng biên tập Báo cáo 7 Chương.

---

## 2. Ma trận tổng quan phân công và hiện trạng sản phẩm

| TV | Họ tên & MSSV | Vai trò chính | Module phụ trách | Chương báo cáo | Slide được giao (input / dựng) | Số tệp thực tế tại `06_Dong_Gop_...` | Hiện trạng hoàn thành tổng thể |
| :-: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **TV01** | **Võ Đình Kiên** (`24520893`) | Nhóm trưởng, Big Data Pipeline, Engine v2.1 (3 seeds).1 3-Seed, Tổng biên tập | **B0** (cùng Lĩnh), **M4 (RTMA)**, Chủ trì **Engine v2.1 (3 seeds) & 2** | **Chủ trì Ch. 5** (M4), **Ch. 7** (cùng Bảo Lộc), Báo cáo Rủi ro Big Data | Duyệt học thuật Slide (không dựng Slide) | **4** *(+ hạ tầng repo, Runner, BT4/BT5)* | **Đã xong phần lớn kỹ thuật & thiết kế Kiến trúc BI / 5 tiêu chí**; **còn thiếu** bản thảo Ch. 5 (M4 + tổng hợp), Ch. 7, Báo cáo rủi ro Big Data, kiểm thử môi trường & đóng gói ZIP cuối. |
| **TV02** | **Đỗ Văn Lộc** (`24520977`) | Thư ký, Kỹ sư Web Demo Streamlit & Hồ sơ quản lý | **M2** *(giai đoạn notebook tách lẻ)* | **Ch. 1** (trừ 1.4), **Ch. 6** (Demo & triển khai) | Cung cấp ảnh/video Demo cho **Phần 9** | **21** *(gồm `app.py`, `6` components, `6` weights, `demo_sample_3000`)* | **Đã xong Web Demo chạy được** (`app.py`, trọng số Engine v2.1 (3 seeds) mới); **còn thiếu toàn bộ** hồ sơ `08_QuanLyNhom/`, bản thảo Ch. 1 & Ch. 6, ảnh/video Demo cho Slide, đồng bộ sang `07_Demo/`, sửa thuật ngữ bút danh hóa & ghi chú giả lập `Self_Reported_Offset_h`. |
| **TV03** | **Quách Tuấn Kiệt** (`24520911`) | Kỹ sư Dữ liệu, DAMA 6 chiều, M3 & Tái lập code | **M3 (Feature Creation)** | **Ch. 2** (Dữ liệu & DAMA), **Ch. 5 (M3)**, Kiểm tra tái lập code | **Phần 3** (Tài sản dữ liệu & DAMA) | **9** | **Cơ bản hoàn thành 100% đầu việc GĐ6** (đã sửa theo Bộ B và xuất `.docx`); **chỉ còn 1 lỗi nhỏ** ở dòng 151 `Chuong_05_Phan_Module_M3_Feature_Engineering.md` (ghi nhầm tên phụ trách M4 thành `"Mã Gia Kiệt"`). |
| **TV04** | **Huỳnh Chí Kiên** (`24520880`) | Biểu đồ Engine v2.1 (3 seeds), EDA, SHAP (XAI), Tiền xử lý | **M1** (và **M2** trong Ch. 5) | **Ch. 3** (Tiền xử lý), **Ch. 5 (M1, M2, SHAP)** | **Phần 5** & **Phần 7** (biểu đồ/hình SHAP) | **42** *(gồm `6` chart PNG/PDF & `16` output SHAP)* | **Cơ bản hoàn thành** (6 biểu đồ Engine v2.1 (3 seeds), Tree SHAP `24/24` lượt trên toàn tập `~3.48M` dòng Eval Fold 3, rà soát Bước 1-4, Ch. 5 M1/M2/SHAP); đã đồng bộ bộ SHAP 3.48M tại `buoc5_shap_outputs/`. |
| **TV05** | **Nguyễn Hữu Bảo Lộc** (`24520983`) | SOTA IEEE, `references.bib`, Pháp lý & Đạo đức AI | **M5 (Selection & log1p)** | **Ch. 1 (1.4)**, **Ch. 5 (M5)**, **Ch. 7** (cùng Kiên), Pháp lý & AI | **Phần 2** & **Phần 10** | **19** | **Đã xong các tệp cá nhân**, nhưng **còn dở dang nội bộ nhóm**: `Ban_Khai_Bao_Su_Dung_AI.md` mới có 1/7 thành viên (trống 6 người); cảnh báo lộ `mmsi`/`trip_id` & thuật ngữ "ẩn danh hóa" chưa xử lý xong trên repo. |
| **TV06** | **Lê Sỹ Liêm** (`24520951`) | Toán học, 3 nhóm thời gian, Kiểm định thống kê, M7 & ROI | **M7 (Adaptive Conformal)** | **Ch. 4** (Độ đo & 3 nhóm), **Ch. 5 (M7, 3 nhóm, Kiểm định, ROI)** *(+ nháp Ch. 2)* | **Phần 6** & **Phần 8** (text/biểu đồ đầu vào) | **21** | **Đã xong 3 nhóm, 2,268 kiểm định, ROI Excel & nháp 3 chương**; **còn thiếu** input text Slide **Phần 6 & Phần 8** *(chưa bàn giao theo README)* và **cần chạy lại** Bước 1-2 + ROI trên output `Engine v2.1 (3 seeds)` mới (`detailed_predictions` mới). |
| **TV07** | **Trần Hồng Lĩnh** (`24520970`) | **Chủ trì toàn bộ Slide 10 phần**, ML/DL Baseline, M6 & Case Study lỗi | **B0** (cùng Kiên), **M6 (Asymmetric Loss)** | **Ch. 5 (B0, M6)** | **Dựng trọn bộ 10 phần Slide** (`DS317_R11_Nhom03_Slides.pptx/.pdf`) | **3** *(chỉ có M6 cũ & README)* | **Đang thiếu trọng yếu nhất (rủi ro P1):** **chưa có** toàn bộ bộ Slide bảo vệ (`0` tệp `.pptx/.pdf`), **chưa có** trích xuất & báo cáo **Case Study lỗi** trên `detailed_predictions`, **chưa có** bản thảo **Ch. 5 (B0, M6)** theo Engine v2.1 (3 seeds) (`M6_bao_cao.docx` đang dùng 12 biến thể riêng/cũ). |

---

## 3. Chi tiết Yêu cầu và Output thực tế của từng thành viên

### 3.1. Thành viên 01: Võ Đình Kiên (MSSV: 24520893 - Nhóm trưởng)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Chủ trì đề tài tổng thể; kiến trúc Big Data Stream & PyArrow Parquet; lọc Anti-Skipped Port Call (cùng Huỳnh Chí Kiên); phối hợp Bi-LSTM + Attention, Stacking Ensemble, kế hoạch MLOps PSI & Experiment Log (cùng Liêm, Lĩnh).
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - Hoàn tất Master Pipeline toàn năm `NOAA_AIS_Pipeline_FullYear_2025.ipynb`.
  - `[MT 7.1]` Phân tích 3 rủi ro Big Data và soạn **Mục 12** Thuyết minh.
  - `[MT 7.2]` Thiết kế bộ **Slides Buổi 6** (`Lab3_DS317_Nhom03_Slides.pptx/.pdf`, 10-12 slides).
  - `[MT 7.3]` Tổng duyệt định dạng 5-8 trang A4 (`ThuyetMinh.docx/.pdf`), đối chuẩn 100% số liệu, đóng gói `Lab3_DS317_Nhom03.zip`.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-07`):** Cập nhật rủi ro `320.78M` dòng thô (`13.15 GB`), cập nhật Slides Buổi 6 luồng 4 tầng và kiểm chuẩn dấu `-` (ASCII 45).
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M4 (Thời tiết RTMA 32 biến)** và đồng phụ trách **Baseline B0** (cùng Lĩnh).
  - Lập trình cấu trúc chung và trực tiếp chạy **Engine v2.1 (3 seeds).1 3-Seed (`49` notebook xuất model, `24` lượt SHAP `~3.48M` dòng, `5` shard Wilcoxon `35` cặp × `9` lượt)** trên Kaggle (`03_Notebook_Tach_Le_Tung_Module/, 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/, 05_Notebook_Xuat_Model_3Seeds/, 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/`), cũng như `DS317_01` & `DS317_05` (`01_Pipeline_Tien_Xu_Ly_Va_BTVN/`).
  - Đối soát tác động thời tiết RTMA 2025 lên khoảng dự báo Conformal Prediction.
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_01_VoDinhKien/README.md`):**
  - Quản trị dự án, rà soát PR, kiểm tra 0 broken link, chuẩn ASCII `-`, đồng bộ sang `DS317_R11_Nhom03_HoSoNopDoAn/`.
  - **Chủ trì và tổng hợp Chương 5** *(tiếp nhận từ Trần Hồng Lĩnh)* + tự viết phần **Module M4 (RTMA)**.
  - Viết **Chương 7: Kết luận và Hướng phát triển** *(phối hợp cùng Nguyễn Hữu Bảo Lộc)*.
  - Viết **Báo cáo Rủi ro Big Data** khi xử lý `320.78M` dòng thô NOAA AIS 2025.
  - **Tổng biên tập Báo cáo 7 chương** (`BaoCao_CuoiKy_DS317_Nhom03.docx/.pdf`), **duyệt học thuật Slide** *(không trực tiếp làm Slide)*, kiểm thử môi trường (`requirements.txt`, `environment.yml`) và **đóng gói ZIP** nộp cuối kỳ `DS317_R11_Nhom03.zip`.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_01_VoDinhKien/` (`4` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_01_VoDinhKien/README.md)
  - [`Kien_Truc_Du_Lieu_Lon_Va_BI.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_01_VoDinhKien/Kien_Truc_Du_Lieu_Lon_Va_BI.md) *(đáp ứng Bước 2 Rubric PDF: sơ đồ 7 thành phần, Delta/Lakehouse Medallion, Star Schema Fact + 5 Dim, 4 KPI & Dashboard chữ Z)*
  - [`Khung 5 tiêu chí chuẩn 7 mô hình Engine v2.1 (3 seeds).md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_01_VoDinhKien/Khung%205%20ti%C3%AAu%20ch%C3%AD%20chu%E1%BA%A9n%944%20m%C3%B4%20h%C3%ACnh%20Engine%20v2.md) và bản Word [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_01_VoDinhKien/Khung%205%20ti%C3%AAu%20ch%C3%AD%20chu%E1%BA%A9n%944%20m%C3%B4%20h%C3%ACnh%20Engine%20v2.docx) *(đáp ứng Bước 6 Rubric PDF)*
- **Sản phẩm dùng chung & hạ tầng đã thực hiện:**
  - Bộ BTVN Lab 3 trong [`BT3_Thuyet_Minh_De_Tai/`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/README.md) (`Lab3_DS317.R11_Nhom03_ThuyetMinh.docx/.pdf`, `Slides.pdf`) và cập nhật [`BT4/.../Phân loại phương thức học của các thuật toán dự kiến.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/Ph%C3%A2n%20lo%E1%BA%A1i%20ph%C6%B0%C6%A1ng%20th%E1%BB%A9c%20h%E1%BB%8Dc%20c%E1%BB%A7a%20c%C3%A1c%20thu%E1%BA%ADt%20to%C3%A1n%20d%E1%BB%B1%20ki%E1%BA%BFn.docx).
  - Các notebook chính: [`DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb), [`DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb), [`DS317_Thuc_Nghiem_00_Baseline_3Seeds.ipynb..M8`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/, 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/, 05_Notebook_Xuat_Model_3Seeds/, 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/DS317_Thuc_Nghiem_00_Baseline_3Seeds.ipynb..M8), [`ds317-ket-hop-cac-module-3seeds.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/, 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/, 05_Notebook_Xuat_Model_3Seeds/, 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/ds317-ket-hop-cac-module-3seeds.ipynb), [`DS317_Thuc_Nghiem_00_Baseline.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_00_Baseline.ipynb), [`DS317_Thuc_Nghiem_M4_Thoi_Tiet_RTMA.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M4_Thoi_Tiet_RTMA.ipynb).
  - Toàn bộ output Engine v2.1 (3 seeds).1 3-Seed: [`09_Notebook_Tach_Le_Tung_Module/`](../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/README.md) (`42` CSV, `274` file tham số, `runner1_saved_models.zip`), [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../05_Output_Cac_Notebook/10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) (`42` CSV, `274` file tham số, `13` flag, `runner2_saved_models.zip` `70.69 MB`), [`Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md), [`dong_bo_ho_so_nop.py`](../05_Output_Cac_Notebook/dong_bo_ho_so_nop.py), [`requirements.txt`](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt), [`environment.yml`](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/environment.yml), [`dong_bo_ma_nguon.py`](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py).
  - Ngoài ra ở working tree đã hoàn thành thực nghiệm `M8` (`105` lượt chạy -> `m8_v2_results.zip`, `17` CSV + `5` flag) và cập nhật số liệu vào `BT5/.../Đề xuất ý tưởng làm giàu dữ liệu Chương 8 và Chương 10.docx`.

#### c. Phần còn thiếu / cần hoàn thiện
- Chưa có tệp bản thảo **Chương 5 (phần Module M4 và bản ghép chung toàn Chương 5)**.
- Chưa có bản thảo **Chương 7 (`Chuong_07_Ket_Luan_Huong_Phat_Trien.docx/.md`)**.
- Chưa có **Báo cáo rủi ro Big Data (`Bao_Cao_Rui_Ro_BigData.md`)**.
- Chưa tổng biên tập **`BaoCao_CuoiKy_DS317_Nhom03.docx/.pdf`** trong [`01_BaoCao/`](../DS317_R11_Nhom03_HoSoNopDoAn/01_BaoCao/README.md), chưa kiểm thử sạch môi trường `requirements.txt`/`environment.yml`, chưa có biên bản duyệt Slide và chưa nén **`DS317_R11_Nhom03.zip`** cuối kỳ (đang chờ phần của TV02, TV06, TV07).
- Cần sửa bất đẳng thức Jensen ở dòng 380 của `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` (`E[exp(Z)] >= exp(E[Z])`) và commit/push các tệp đã sửa ở working tree.

---

### 3.2. Thành viên 02: Đỗ Văn Lộc (MSSV: 24520977 - Thư ký)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Thiết kế ứng dụng Web Demo Berth Planning Dashboard (Streamlit); phối hợp hệ thống độ đo giá trị nghiệp vụ cảng biển (cùng Lê Sỹ Liêm).
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 4.1]` Soạn **Mục 1 (Bối cảnh)** và **Mục 2 (Mục tiêu đề tài Nâng cao SMART)** trên Docs chung.
  - `[MT 4.2]` Thiết kế **Mockup giao diện Web Demo Output Berth Planning (Streamlit)** + sơ đồ triển khai và soạn **Mục 9**.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-05`):** Đồng bộ quy mô dữ liệu thô (`320,776,922` pre-split / `208.62M` `RAW_18` -> `96,998,859` `PREP_27`) vào Mục 1 và Bảng 2.1.
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `03_Notebook_Tach_Le_Tung_Module/README.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M2 (Điền khuyết dữ liệu - Imputation)** ở giai đoạn nghiên cứu module tách lẻ (`DS317_Thuc_Nghiem_M2_Dien_Khuyet.ipynb`) và tham gia thẩm định M1/M2 trong Engine v2.1 (3 seeds).
  - Lập trình hoàn chỉnh giao diện **Web Demo Streamlit (`app.py`)** tích hợp Conformal Prediction, Filter & Highlight, thanh trượt điều độ JIT.
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_02_DoVanLoc/README.md`):**
  - **Phát triển hoàn chỉnh Web Demo (`app.py`)** (`50%` điểm A4): nạp trọng số thật từ `runner*_saved_models.zip` và đọc `demo_sample_3000.*`; hiển thị Predicted ATA, khoảng an toàn 90%, bảng rủi ro, gợi ý cầu bến JIT và tích hợp BI Dashboard DAMA 6 chiều.
  - Viết **Chương 1** *(trừ tiểu mục 1.4 của Bảo Lộc)* và **Chương 6 (Kiến trúc ứng dụng & Triển khai)**.
  - Lập toàn bộ **Hồ sơ Quản lý Nhóm (`08_QuanLyNhom/`)**: Biên bản họp sau Lab 3, Nhật ký thực nghiệm, Scope Changelog Engine v1 -> v2, Bảng tự đánh giá đóng góp 7 thành viên.
  - Xuất **Hướng dẫn cài đặt/sử dụng (`HDSD_Demo_Streamlit.md`)** + **ảnh/video Demo** gửi Trần Hồng Lĩnh cho **Phần 9 Slide** *(không làm Slide)*.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/` (`21` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/README.md), [`app.py`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/app.py), [`config.yaml`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/config.yaml), [`HDSD_Demo_Streamlit.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/HDSD_Demo_Streamlit.md), [`Mo_Web_Demo.bat`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/Mo_Web_Demo.bat), [`requirements.txt`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/requirements.txt).
  - [`components/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/components/__init__.py): `data_loader.py`, `model_inference.py`, `tab1_dispatch.py`, `tab2_pipeline.py`, `tab3_monitoring.py`, `tab4_eda_results.py` (4 tab điều độ - pipeline/mô phỏng - giám sát - EDA & kết quả).
  - [`data/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/data/demo_sample_3000.csv): `demo_sample_3000.csv`, `demo_sample_3000.parquet`.
  - `saved_models/` (`6` trọng số Fold 3 đã được cập nhật theo bản `runner2_saved_models.zip` mới nhất): `m3_features_exp1_g1_CatBoost_fold3.cbm`, `m3_features_exp1_g1_XGBoost_fold3.json`, `m4_rtma_rtma_32_CatBoost_fold3.cbm`, `m5_selection_st2_mi12_log1p_CatBoost_fold3.cbm`, `m6_asymloss_v3_LightGBM_fold3.txt`, `m7_intervals_m7_adaptive_CatBoost_fold3.cbm`.
- **Sản phẩm liên quan giai đoạn trước:**
  - [`Bước 2 - Xác định bối cảnh và nhu cầu doanh nghiệp.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/B%C6%B0%E1%BB%9Bc%202%20-%20X%C3%A1c%20%C4%91%E1%BB%8Bnh%20b%E1%BB%91i%20c%E1%BA%A3nh%20v%C3%A0%20nhu%20c%E1%BA%A7u%20doanh%20nghi%E1%BB%87p.docx), [`Hinh_PL1_Mockup_Demo_Streamlit.png`](../04_So_Lieu_Kiem_Ke_Va_Bieu_Do/Hinh_Anh_Bieu_Do_Chung/Hinh_PL1_Mockup_Demo_Streamlit.png), [`DS317_Thuc_Nghiem_M2_Dien_Khuyet.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M2_Dien_Khuyet.ipynb).

#### c. Phần còn thiếu / cần hoàn thiện
- **Chưa có toàn bộ Hồ sơ Quản lý Nhóm (`08_QuanLyNhom/`):** thiếu Biên bản họp giai đoạn sau Lab 3 (`Bien_Ban_Hop_Nhom.docx`), Nhật ký thực nghiệm (`Nhat_Ky_Thuc_Nghiem.md`), `Scope_Changelog_Engine_v1_sang_v2.md`, Bảng tự đánh giá 7 thành viên (`Bang_Tu_Danh_Gia_7_Thanh_Vien.xlsx`). Thư mục [`DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/`](../DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md) hiện chỉ có `README.md`.
- **Chưa có bản thảo Chương 1 và Chương 6.**
- **Chưa có ảnh/video quay màn hình Demo** (<= 3 phút) gửi cho Trần Hồng Lĩnh (Phần 9 Slide) và đưa vào [`07_Demo/`](../DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/README.md).
- **Chưa đồng bộ mã nguồn Demo** sang `DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/` và `03_SourceCode/`.
- **Lưu ý minh bạch & pháp lý (theo rà soát `Bao_Cao_Ra_Soat_Van_De_Va_Thieu_Du_Lieu_Main.md`):**
  - Bổ sung ghi chú rõ trên UI Tab 1 rằng `Pred_Hours` & khoảng 90% là từ mô hình thật, còn cột `Self_Reported_Offset_h` trong `_assign_berths_and_conflicts` (`tab1_dispatch.py`) đang dùng `np.random.default_rng(42)` để giả lập độ lệch lịch tự khai báo minh họa.
  - Sửa thuật ngữ `"ẩn danh"` / `"ẩn danh hóa"` sang `"bút danh hóa"` trong `app.py`, `data_loader.py`, `tab2_pipeline.py`, `08_QuanLyNhom/README.md`, và sửa dòng 51 `08_QuanLyNhom/README.md` về trợ lý AI.

---

### 3.3. Thành viên 03: Quách Tuấn Kiệt (MSSV: 24520911)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Kiểm kê tài sản dữ liệu 7 tiêu chí, Từ điển dữ liệu và Khung đo lường chất lượng dữ liệu 6 chiều DAMA-DMBOK.
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 1.1]` Lập Bảng kiểm kê dữ liệu NOAA AIS 2025 theo 7 tiêu chí.
  - `[MT 1.2]` Xây dựng Từ điển dữ liệu + Đo lường 6 chiều -> xuất `Lab3_DS317_Nhom03_DataInventory.xlsx` (3 sheet).
  - `[MT 1.3]` Soạn **Mục 5 (Mô tả dữ liệu)** trên Docs chung, ghép 4 biểu đồ EDA từ Huỳnh Chí Kiên.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-01`):** Kiểm kê 18 cột thô `SCHEMA_RAW_LABELED` & đo 6 chiều DAMA-DMBOK giữa `RAW_18` (`208,622,888`) và `PREP_27` (`96,998,859`), cập nhật Mục 5.1, 5.2, 5.3 và tệp Excel.
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M3 (Feature Creation - 6 nhóm đặc trưng)**, chủ trì `DS317_02` (đo 6 chiều DAMA) và phối hợp `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`.
  - Trích xuất & tiền xử lý tập mẫu `3,000` dòng đại diện `demo_sample_3000.csv/.parquet` (39 cột) phục vụ Demo & Conformal Prediction.
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_03_QuachTuanKiet/README.md`):**
  - Viết **Chương 2 (Dữ liệu & DAMA)** *(lưu trong thư mục cá nhân là `Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.*`, tổng hợp theo Bộ B, bổ sung phân loại 3 nhóm, lý do không dùng `kappa`, cột *Time of Availability*)*.
  - Viết **Chương 5 phần Module M3** *(tiếp nhận từ Trần Hồng Lĩnh, cập nhật từ Engine v2.1 (3 seeds))*.
  - Thực hiện **Rà soát tính tái lập mã nguồn (`Kiem_Tra_Tai_Lap_Code.md`)** *(tiếp nhận từ Trần Hồng Lĩnh)*.
  - Cung cấp nội dung **Phần 3 Slide (Tài sản dữ liệu & DAMA)** gửi Trần Hồng Lĩnh *(không làm Slide)*.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/` (`9` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/README.md)
  - [`Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md) và [`Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.docx) *(đã đồng bộ Bộ B `208,622,888 -> 96,998,859`, phân loại 3 nhóm, `kappa`, *Time of Availability*)*
  - [`Chuong_05_Phan_Module_M3_Feature_Engineering.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_05_Phan_Module_M3_Feature_Engineering.md) và [`Chuong_05_Phan_Module_M3_Feature_Engineering.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_05_Phan_Module_M3_Feature_Engineering.docx)
  - [`Kiem_Tra_Tai_Lap_Code.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Kiem_Tra_Tai_Lap_Code.md)
  - [`Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md)
  - [`DS317_Trich_Xuat_Data_Demo_39_Cols.ipynb`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/DS317_Trich_Xuat_Data_Demo_39_Cols.ipynb) và [`results (6).zip`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/results%20%286%29.zip)
- **Sản phẩm tại kho chung:**
  - [`Lab3_DS317.R11_Nhom03_DataInventory.xlsx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/Lab3_DS317.R11_Nhom03_DataInventory.xlsx)
  - [`DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb) và [`02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/`](../05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/README.md) (`29` tệp chuẩn hóa)
  - [`DS317_Thuc_Nghiem_M3_Tao_Dac_Trung.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M3_Tao_Dac_Trung.ipynb) và báo cáo Engine v1 [`Bao_cao_Thuc_nghiem_Module_M3_Ablation_Study.docx`](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Bao_cao_Modules/Bao_cao_Thuc_nghiem_Module_M3_Ablation_Study.docx)
  - [`demo_sample_3000.csv`](../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.csv) và [`demo_sample_3000.parquet`](../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/demo_sample_3000.parquet)

#### c. Phần còn thiếu / cần hoàn thiện
- **Đầu việc GĐ6 đã hoàn thành 100%** trong thư mục cá nhân; **cần sửa 1 lỗi chính tả/tên thành viên** tại dòng 151 của `Chuong_05_Phan_Module_M3_Feature_Engineering.md` (và đồng bộ sang `.docx`): sửa `"Mã Gia Kiệt"` thành **Võ Đình Kiên** (phụ trách M4).
- Cần phối hợp Nhóm trưởng khi ghép chương (chuyển tiêu đề tệp `Chuong_03_...` thành Chương 2 theo khung 7 chương cuối kỳ nếu giữ khung `Kế hoạch hoàn thiện...md`).

---

### 3.4. Thành viên 04: Huỳnh Chí Kiên (MSSV: 24520880)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Kỹ thuật tiền xử lý dữ liệu & đặc trưng thân vỏ tàu biển; bộ 4 biểu đồ EDA DPI >= 300; phối hợp phân tích sai số & SHAP (cùng Trần Hồng Lĩnh).
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 2.1]` Viết script Python xuất **4 biểu đồ EDA** sắc nét (Histogram/KDE `Target_Hours`, Scatter `Dist_To_Berth_NM` vs `Target_Hours`, Boxplot `sog` & `draft` Cargo vs Tanker, Geospatial Density).
  - `[MT 2.2]` Lập luận phương pháp cải thiện chất lượng dữ liệu & soạn **Mục 6 (Tiền xử lý dữ liệu)** trên Docs chung.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-02`):** Bổ sung EDA hiện trạng dữ liệu thô (`sog = 0`, outlier `> 40 kn`, cơ cấu loại tàu) và viết toàn diện Mục 6 (6.1 - 6.6) biến đổi `208,622,888 RAW_18 -> 96,998,859 PREP_27`.
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M1 (Lọc ngoại lai & nhiễu AIS)** và trích xuất biểu đồ cho `DS317_02` & `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`.
  - Vẽ biểu đồ phân tích độ bao phủ và độ rộng khoảng Conformal Prediction (DPI >= 300).
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_04_HuynhChiKien/README.md`):**
  - Bộ **biểu đồ Engine v2.1 (3 seeds) mới (`DPI >= 300`)** (`.png/.pdf`): kiến trúc Engine v2.1 (3 seeds), so sánh 7 mô hình phân tầng (`All`, `LE_168h`, `GT_168h`), Delta Ablation M1-M7, phân bố residual theo phân tầng 168h (chạy Kaggle).
  - **Tree SHAP (XAI):** viết notebook/script chạy trên Kaggle cho `B0`, `M3`, `M4` (Summary Bar, Beeswarm Plot, Additivity check).
  - Viết **Chương 3 (Phương pháp Tiền xử lý)** và **Chương 5 phần Module M1, M2, SHAP**.
  - Cung cấp biểu đồ/hình cho **Phần 5 & Phần 7 Slide** gửi Trần Hồng Lĩnh *(không làm Slide)*.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/` (`42` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/README.md), [`buoc1_b0_m1_m2.csv`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_b0_m1_m2.csv), [`buoc1_kiem_ke_nguon.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_kiem_ke_nguon.md), [`buoc2_chuong4.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc2_chuong4.md), [`buoc3_chuong5_m1_m2.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc3_chuong5_m1_m2.md), [`ra_soat_buoc1_den_buoc4.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/ra_soat_buoc1_den_buoc4.md), [`kaggle_infer_b0_catboost_3folds.ipynb`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/kaggle_infer_b0_catboost_3folds.ipynb).
  - [`buoc4_bieu_do/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/chu_thich_bieu_do.md) (`15` tệp): `generate_buoc4_charts.py`, `generate_buoc4_fig5_fig6.py`, `chu_thich_bieu_do.md`, và `fig1..fig6` đủ 2 định dạng `.png` & `.pdf` (`fig1..fig4` đã được cập nhật theo số liệu `Engine v2.1 (3 seeds)` mới nhất).
  - [`buoc5_shap/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc5_shap/buoc5_chuong5_shap.md): `kaggle_shap_b0_m3_m4_fold3.ipynb` *(đã sửa `ref_mae` theo `Engine v2.1 (3 seeds)` mới)*, `ke_hoach_va_huong_dan_shap.md`, `buoc5_chuong5_shap.md`, `noi_dung_slide_phan7_shap.md`, và `buoc5_shap_outputs/` (`16` tệp: `shap_additivity_check.csv`, `3` CSV ranking, `3` beeswarm `.png/.pdf`, `3` summary_bar `.png/.pdf` trên `3,000` mẫu cân bằng `LE_168h` Fold 3 Q4).
- **Sản phẩm liên quan ở kho chung:**
  - Bộ biểu đồ EDA trong [`04_So_Lieu_Kiem_Ke_Va_Bieu_Do/Hinh_Anh_Bieu_Do_Chung/`](../04_So_Lieu_Kiem_Ke_Va_Bieu_Do/Hinh_Anh_Bieu_Do_Chung/README.md) và [`DS317_Thuc_Nghiem_M1_Loc_Ngoai_Lai.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M1_Loc_Ngoai_Lai.ipynb).

#### c. Phần còn thiếu / cần hoàn thiện
- **Chưa có tệp bản thảo Chương 3 (Phương pháp Tiền xử lý) riêng** trong `Thanh_Vien_04_HuynhChiKien/` (mới có `buoc2_chuong4.md` chú thích biểu đồ và `buoc3_chuong5_m1_m2.md` + `buoc5_chuong5_shap.md` cho Chương 5; phần tiền xử lý mới nằm ở mức Mục 6 của `BT3_Thuyet_Minh_De_Tai`).
- **Phần kiểm tra tùy chọn trên Kaggle:** Có thể chạy lại nhánh SHAP cho **`M4 RTMA_32 CatBoost Fold 3`** trên Kaggle để đồng bộ tuyệt đối với file trọng số mới `109.2108h (B0 CatBoost 3-seed)` trong `runner2_saved_models.zip` (`70.69 MB`), vì ảnh/CSV SHAP M4 hiện tại sinh từ bản trọng số trước đó (hằng số `ref_mae` trong notebook đã được chỉnh sẵn).
- Lưu ý đối chiếu phần Phần 5 Slide nếu Trần Hồng Lĩnh cần thêm biểu đồ/tóm tắt riêng của M1-M2.

---

### 3.5. Thành viên 05: Nguyễn Hữu Bảo Lộc (MSSV: 24520983)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Nghiên cứu & tổng hợp toàn bộ 6-7 bài báo khoa học quốc tế SOTA (Q1/Q2) về dự báo ETA hàng hải.
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 3.1]` Tóm tắt chuyên sâu 5 công trình SOTA theo 5 tiêu chí.
  - `[MT 3.2]` Lập bảng đối sánh SOTA, xác lập Research Gap, soạn **Mục 4** & **Mục 13 (chuẩn IEEE)** trên Docs chung và xuất `references.bib`.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-06`):** Bổ sung luận điểm đối sánh SOTA trên dữ liệu thô lớn `208.62M` `RAW_18` (`97.00M` `PREP_27`) vào Mục 4.3 và giữ chuẩn `references.bib`.
- **GĐ4 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`):** Phụ trách **Module M5 (Chọn lọc đặc trưng MI & biến đổi mục tiêu `log1p`)** và Notebook `DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb`.
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_05_NguyenHuuBaoLoc/README.md`):**
  - Xây dựng & kiểm chứng **`references.bib`** chuẩn IEEE (100% nguồn có thật).
  - Viết **Chương 1 (tiểu mục 1.4: Tổng quan SOTA & Research Gap)** từ bảng `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`.
  - Soạn **Tài liệu Tuân thủ Pháp lý & Đạo đức AI** và **Bản khai báo sử dụng AI** minh bạch (chủ trì mẫu cho cả nhóm điền).
  - Viết **Chương 5 phần Module M5** theo số liệu Engine v2.1 (3 seeds).
  - Phối hợp viết **Chương 7** cùng Võ Đình Kiên.
  - Cung cấp nội dung cho **Phần 2 & Phần 10 Slide** gửi Trần Hồng Lĩnh *(không làm Slide)*.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/` (`19` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/README.md), [`HUONG_DAN_BAN_GIAO.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/HUONG_DAN_BAN_GIAO.md) *(lưu ý: là ghi chú bàn giao lịch sử của Bảo Lộc tại thời điểm bàn giao)*
  - [`Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu.md) & [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu.docx)
  - [`Chuong5_Module_M5.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Chuong5_Module_M5.md) & [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Chuong5_Module_M5.docx) *(đã dùng bất đẳng thức Jensen đúng `E[exp(Z)] >= exp(E[Z])`)*
  - [`Noi_Dung_Slide_Phan_2_va_10.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Noi_Dung_Slide_Phan_2_va_10.md) & [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Noi_Dung_Slide_Phan_2_va_10.docx)
  - [`Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md) & [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.docx), [`nghien_cuu_phap_ly_nguon.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/nghien_cuu_phap_ly_nguon.md)
  - [`Ban_Khai_Bao_Su_Dung_AI.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Ban_Khai_Bao_Su_Dung_AI.md) & [`.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Ban_Khai_Bao_Su_Dung_AI.docx)
  - [`references.bib`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/references.bib), [`references_verification_log.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/references_verification_log.md)
  - [`hinh_anh/bieu_do_diem_do_sau_20_khia_canh.png`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/hinh_anh/bieu_do_diem_do_sau_20_khia_canh.png) và `scripts/` (`m5_tables.py`, `md_to_docx.py`, `ve_bieu_do_do_sau.py`)
- **Sản phẩm liên quan ở kho chung:**
  - [`TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`](TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx)
  - [`DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb), [`DS317_Thuc_Nghiem_M5_Chon_Loc_Dac_Trung.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M5_Chon_Loc_Dac_Trung.ipynb), và báo cáo Engine v1 [`BaoCao_M5.docx`](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Bao_cao_Modules/BaoCao_M5.docx)

#### c. Phần còn thiếu / cần hoàn thiện
- **`Ban_Khai_Bao_Su_Dung_AI.md/.docx` mới có mục 3.1 của Nguyễn Hữu Bảo Lộc**, đang bỏ trống **6/7 thành viên còn lại** (cần cả nhóm điền đủ và xuất lại `.docx`).
- Cần phối hợp Nhóm trưởng & Thư ký xử lý 2 cảnh báo do chính TV05 phát hiện theo Luật `91/2025/QH15` và Nghị định `356/2025/NĐ-CP`: (1) lộ cột `mmsi` & `trip_id` thật trong `demo_sample_3000.*` nếu phát hành công khai; (2) sửa thuật ngữ `"ẩn danh hóa"` -> `"bút danh hóa"` trên các tài liệu/code liên quan.
- Phần phối hợp viết **Chương 7** cùng Võ Đình Kiên sẽ thực hiện ở bước tổng biên tập báo cáo cuối kỳ.

---

### 3.6. Thành viên 06: Lê Sỹ Liêm (MSSV: 24520951)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Phát biểu bài toán KPDL; thiết kế kịch bản Time-based split & hệ thống độ đo (cùng Đỗ Văn Lộc); thiết kế hàm chi phí Asymmetric Loss (cùng Trần Hồng Lĩnh); lập kế hoạch giám sát MLOps PSI (cùng Võ Đình Kiên).
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 5.1]` Soạn **Mục 3 (Phát biểu bài toán)** trên hệ 18/22/27 thuộc tính.
  - `[MT 5.2]` Thiết kế kịch bản Time-based split, hàm Asymmetric Loss, Khoảng an toàn 90%, Ngưỡng chấp nhận (`MAE <= 6.0h`, giảm >= 15%) và soạn **Mục 8**.
  - `[MT 5.3]` Soạn **Mục 10 (Kế hoạch 8 tuần)**, **Mục 11 (Phân công)** và xuất `Lab3_DS317_Nhom03_PhanCong.pdf`.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-03`):** Cập nhật Mục 3 & Mục 8.1 theo quy mô `320,776,922` / `208,622,888 RAW_18` (`161.30M` Q1-Q3 vs `47.32M` Q4) và `96,998,859 PREP_27` (`72.81M` Train vs `24.19M` Test).
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M7 (Gom cụm hành trình & Conformal Prediction thích ứng)** và chủ trì Hướng 2.2 (lập trình CQR, 5 độ đo `PICP`, `MPIW`, Winkler...).
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_06_LeSyLiem/README.md`):**
  - **Hạng mục bổ sung phân tích 3 nhóm thời gian (`<24h`, `24-72h`, `72-168h`):** chạy từ `detailed_predictions/*.parquet` trên Kaggle, đối khớp `N` với `LE_168h`, vẽ biểu đồ `DPI >= 300`, nhận xét theo Fold & Quý 4.
  - **Chạy kiểm định thống kê trên dữ liệu thật:** dùng `kiem_dinh_thong_ke_wilcoxon_dm.py` (+ Paired Bootstrap 2,000 lần) xuất bảng `p-value` trên Kaggle.
  - **Bảng quy đổi tài chính ROI** *(làm một mình sau khi giảm tải cho Lĩnh)*: theo đơn giá ILWU `56.85 USD/giờ`, chi phí thuê tàu `15,800 - 90,500 USD/ngày` và số liệu `Underprediction_pct` (M6), `PICP_90_pct` & `MPIW_hours` (M7) của Engine v2.1 (3 seeds).
  - Viết **Chương 4 (Độ đo & 3 nhóm thời gian)** *(+ Chương 2 trong khung kế hoạch, thực tế Liêm viết thêm `Chuong_02_Co_So_Toan_Hoc_M6_M7.md`)* và **Chương 5 phần M7, 3 nhóm thời gian, Kiểm định thống kê, ROI**.
  - Cung cấp nội dung cho **Phần 6 & Phần 8 Slide** gửi Trần Hồng Lĩnh *(không làm Slide)*.

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/` (`21` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/README.md)
  - [`report_drafts/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/report_drafts/Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md): `Chuong_02_Co_So_Toan_Hoc_M6_M7.md`, `Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md`, `Chuong_05_M7_3Nhom_KiemDinh_ROI.md`.
  - [`time_group_analysis/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/time_group_analysis/Nhan_Xet_3_Nhom_Thoi_Gian.md): `time_group_analysis.py`, `Kaggle_Step1_TimeGroup_Analysis.ipynb`, `time_group_metrics_by_fold.csv`, `time_group_metrics_summary.csv`, `Nhan_Xet_3_Nhom_Thoi_Gian.md`, `Phan_Tich_Quy4_Fold3_3_Nhom_Thoi_Gian.md`, `3` biểu đồ PNG (`fig_ablation_xgboost.png`, `fig_baseline_b0_7models.png`, `fig_m7_intervals.png`).
  - [`statistical_tests/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/statistical_tests/run_statistical_tests.py): `run_statistical_tests.py`, `Kaggle_Step2_Statistical_Testing.ipynb`, và `stat_test_results_bundle/` (`statistical_test_results.csv`, `statistical_test_results.xlsx`, `statistical_test_summary.csv` - `2,268` kiểm định trên `15` cặp).
  - [`roi_model/`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/roi_model/Maritime_Logistics_ROI_Model.xlsx): `build_roi_model.py`, `Huong_Dan_Doc_Mo_Hinh_ROI.md`, `Maritime_Logistics_ROI_Model.xlsx`.
- **Sản phẩm liên quan ở kho chung:**
  - [`Bước 3 - Chuyển bài toán nghiệp vụ thành bài toán KPDL.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/B%C6%B0%E1%BB%9Bc%203%20-%20Chuy%E1%BB%83n%20b%C3%A0i%20to%C3%A1n%20nghi%E1%BB%87p%20v%E1%BB%A5%20th%C3%A0nh%20b%C3%A0i%20to%C3%A1n%20KPDL.docx), [`Lab3_DS317.R11_Nhom03_PhanCong.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/Lab3_DS317.R11_Nhom03_PhanCong.docx) & `.pdf`, [`Kịch bản thực nghiệm.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/K%E1%BB%8Bch%20b%E1%BA%A3n%20th%E1%BB%B1c%20nghi%E1%BB%87m.docx), [`Liệt kê các độ đo đánh giá...docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/Li%E1%BB%87t%20k%C3%AA%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20v%C3%A0%20x%C3%A1c%20%C4%91%E1%BB%8Bnh%20c%C3%A1c%20%C4%91%E1%BB%99%20%C4%91o%20%C4%91%C3%A1nh%20gi%C3%A1%20d%E1%BB%B1%20ki%E1%BA%BFn%20s%E1%BB%AD%20d%E1%BB%A5ng.docx), [`Kế hoạch giám sát mô hình.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_Cong_Nghe_Khai_Pha_Du_Lieu/K%E1%BA%BF%20ho%E1%BA%A1ch%20gi%C3%A1m%20s%C3%A1t%20m%C3%B4%20h%C3%ACnh.docx) (cùng Kiên), [`DS317_Thuc_Nghiem_M7_Gom_Cum_Khoang_Sai_So.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M7_Gom_Cum_Khoang_Sai_So.ipynb), [`kiem_dinh_thong_ke_wilcoxon_dm.py`](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py).

#### c. Phần còn thiếu / cần hoàn thiện
- **Chưa bổ sung input text cho Slide Phần 6 & Phần 8** gửi Trần Hồng Lĩnh *(README TV06 tự đánh dấu `[ ]` chưa hoàn thành)*.
- **Cần chạy lại theo Engine v2.1 (3 seeds).1 chuẩn 3-Seed (`09_`, `10_`, `11_Phan_Tich_Bo_Sung_3Seeds/`):** toàn bộ bảng/số liệu trong `time_group_analysis/`, `statistical_tests/` và `Maritime_Logistics_ROI_Model.xlsx` hiện vẫn sinh từ `detailed_predictions/` cũ trước khi vá `CatBoost Expectile` trong `M6`. Cần chạy lại `Kaggle_Step1_TimeGroup_Analysis.ipynb` và `Kaggle_Step2_Statistical_Testing.ipynb` trên Output Kaggle mới rồi chạy lại `build_roi_model.py` và cập nhật lại `Chuong_05_M7_3Nhom_KiemDinh_ROI.md`.

---

### 3.7. Thành viên 07: Trần Hồng Lĩnh (MSSV: 24520970)

#### a. Yêu cầu được phân công (tổng hợp từ `00_Quan_Ly_Va_Tai_Lieu_Chung/`)
- **GĐ1 (`Plan_Ke_Hoach_Tong_The_Do_An.xlsx`):** Huấn luyện Baseline Dummy/Ridge, mô hình cây (LightGBM, XGBoost, CatBoost), Bi-LSTM + Attention & Stacking (cùng Kiên), Custom Asymmetric Loss (cùng Liêm), đối chuẩn horizon, Error Analysis & SHAP (cùng Huỳnh Chí Kiên), Experiment Log.
- **GĐ2 (`Phan_Cong_Thuyet_Minh_De_Tai.md`):**
  - `[MT 6.1]` Nghiên cứu đề xuất cải tiến ML/DL (Custom Asymmetric Loss) & soạn **Mục 7** trên Docs.
  - `[MT 6.2]` Huấn luyện Dummy & Ridge Baseline trên Kaggle, xuất bảng chỉ số.
  - `[MT 6.3]` Dọn dẹp, chuẩn hóa và đóng gói `Lab3_DS317_Nhom03_Code.ipynb`.
- **GĐ3 (`HuongDan_DieuChinh_Dataset_Tho.md` - `TASK-RAW-04`):** Bổ sung cell nạp dữ liệu thô `18` cột vào `Code.ipynb` và cập nhật kết quả Baseline Ridge (`Prep27`: MAE `134.22h` / RMSE `254.65h` / R2 `+0.1142`, `Base22`: MAE `135.45h` / RMSE `255.92h` / R2 `+0.1053`, `RAW_CC`: MAE `175.34h`) ở Mục 7.5.
- **GĐ4-GĐ5 (`Phan_cong_kich_ban_thuc_nghiem_7_module.md`, `Nghien_Cuu_Nang_Cap_Huong_2_Conformal_Prediction.md`):**
  - Phụ trách **Module M6 (Cải tiến hàm mất mát bất đối xứng Asymmetric Loss)** *(lưu ý tránh Circularity Bias)* và đồng phụ trách **Baseline B0** (cùng Kiên); phụ trách `DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb`.
  - Tích hợp lý thuyết Pinball Loss & Conformal Prediction lên Slide bảo vệ.
- **GĐ6 (`Kế hoạch hoàn thiện...md` & `Thanh_Vien_07_TranHongLinh/README.md` - sau khi đã giảm tải 5 đầu việc):**
  - **CHỦ TRÌ TOÀN BỘ SLIDE BẢO VỆ CUỐI KỲ (10 phần)** (`20%` điểm A4): nhận đầu vào từ các thành viên, dựng trọn bộ `DS317_R11_Nhom03_Slides.pptx` và `.pdf` (16:9, 15-20 phút) vào `02_Slides/`.
  - **Phân tích lỗi Case Study có kiểm chứng (Bước 7 bắt buộc):** viết `case_study_error_analysis.py` chạy trên Kaggle để trích xuất chuyến tàu thật (`MMSI`, loại tàu, `sog`, `Dist_To_Berth_NM`) có residual cực trị ở tầng `<= 168h` và `> 168h` từ `detailed_predictions/*.parquet`, xuất **Báo cáo Phân tích Lỗi Case Study và Bản chất Phân tầng 168h**.
  - **Chương 5:** viết phần **Baseline B0** và **Module M6** theo số liệu chính thức của Engine v2.1 (3 seeds) (`00_baseline_b0_*`, `m6_asymloss_*`).
  - *(Các việc đã chuyển đi cho thành viên khác: Chủ trì Ch. 5 & M4 -> Võ Đình Kiên; M3 & Rà soát code -> Quách Tuấn Kiệt; ROI -> Lê Sỹ Liêm).*

#### b. Output thực tế đã có
- **Trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh/` (`3` tệp):**
  - [`README.md`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh/README.md)
  - [`cai-tien-loss-m6-317.ipynb`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh/cai-tien-loss-m6-317.ipynb) *(nghiên cứu riêng 12 biến thể M6)*
  - [`M6_bao_cao.docx`](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh/M6_bao_cao.docx) *(bản báo cáo thực nghiệm 12 biến thể M6)*
- **Sản phẩm liên quan giai đoạn trước ở kho chung:**
  - [`Lab3_DS317.R11_Nhom03_Code.ipynb`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/Lab3_DS317.R11_Nhom03_Code.ipynb)
  - [`DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb) và [`04_DS317_04_Baseline_Ridge/`](../05_Output_Cac_Notebook/04_DS317_04_Baseline_Ridge/README.md) (`5` tệp)
  - [`DS317_Thuc_Nghiem_M6_Mat_Mat_Bat_Doi_Xung.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M6_Mat_Mat_Bat_Doi_Xung.ipynb) và báo cáo Engine v1 [`Bao_cao_Thuc_nghiem_Module_M6.docx`](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Bao_cao_Modules/Bao_cao_Thuc_nghiem_Module_M6.docx)

#### c. Phần còn thiếu / cần hoàn thiện *(Mức độ ưu tiên RẤT CAO)*
- **Chưa có toàn bộ Bộ Slide Bảo vệ cuối kỳ** (`DS317_R11_Nhom03_Slides.pptx` & `.pdf` trong `Thanh_Vien_07_TranHongLinh/` hoặc [`02_Slides/`](../DS317_R11_Nhom03_HoSoNopDoAn/02_Slides/README.md)).
- **Chưa có Script & Báo cáo Phân tích Lỗi Case Study trên mẫu dự đoán sai thật** (`case_study_error_analysis.py` và `Bao_Cao_Phan_Tich_Loi_Case_Study.md/.docx`) - đây là điểm thiếu trọng yếu nhất đối với **Bước 7** trong rubric chấm điểm.
- **Chưa có bản thảo Chương 5 (phần Baseline B0 & Module M6)** viết theo số liệu chính thức **Engine v2.1 (3 seeds) mới nhất** (`00_baseline_b0_summary.csv`, `m6_asymloss_*` trong `09_Notebook_Tach_Le_Tung_Module/` sau khi đã vá `CatBoost Expectile` ở `Engine v2.1 (3 seeds)`). Lưu ý tách bạch rõ ràng nếu trích dẫn thêm nghiên cứu 12 biến thể ở `M6_bao_cao.docx`.

---

## 4. Sản phẩm dùng chung & Hiện trạng Hồ sơ nộp cuối kỳ

### 4.1. Sản phẩm học thuật / thực nghiệm chung hoặc chưa gắn tên cá nhân đơn lẻ
- **BTVN (`01_Bai_Tap_Ve_Nha_Chinh_Thuc/`):**
  - `BT1` (`6` tệp): [`DS317.R11_Nhom03_DeXuat.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/DS317.R11_Nhom03_DeXuat.docx) và `Bước 1..4` (đã cập nhật đơn giá `56.85 USD/giờ/người`, tổ `12` người, `15,800 - 90,500 USD/ngày`).
  - `BT2` (`4` tệp chính): [`BT - Đo lường và giám sát độ đo chất lượng dữ liệu.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT2_Do_Luong_Chat_Luong_Du_Lieu/BT%20-%20%C4%90o%20l%C6%B0%E1%BB%9Dng%20v%C3%A0%20gi%C3%A1m%20s%C3%A1t%20%C4%91%E1%BB%99%20%C4%91o%20ch%E1%BA%A5t%20l%C6%B0%E1%BB%A3ng%20d%E1%BB%AF%20li%E1%BB%87u.docx), `.pdf`, `.ipynb`.
  - `BT3` (`10` tệp): đầy đủ 5 file nộp Lab 3 (`ThuyetMinh`, `DataInventory`, `Code`, `Slides`, `PhanCong`) + kịch bản thuyết trình 15 phút.
  - `BT4` (`6` tệp): các tài liệu phương thức học, độ đo, kịch bản thực nghiệm, kế hoạch giám sát mô hình.
  - `BT5` (`6` tệp + `20` tệp kết quả): `BT5 - Gom nhóm và xác định ngoại lai dữ liệu AIS.docx`, [`Đề xuất ý tưởng làm giàu dữ liệu Chương 8 và Chương 10.docx`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/%C4%90%E1%BB%81%20xu%E1%BA%A5t%20%C3%BD%20t%C6%B0%E1%BB%9Fng%20l%C3%A0m%20gi%C3%A0u%20d%E1%BB%AF%20li%E1%BB%87u%20Ch%C6%B0%C6%A1ng%208%20v%C3%A0%20Ch%C6%B0%C6%A1ng%2010.docx), script & notebook gom nhóm/iForest.
- **Module M8 bổ sung (sau BT5 - hiện ghi `*Chưa phân công*` trong [`03_Notebook_Tach_Le_Tung_Module/README.md`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/README.md)):**
  - Notebook [`DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian.ipynb) đã chạy xong `105` lượt (`5` biến thể x `7` mô hình x `3` Fold) trên Kaggle, lưu kết quả tại [`09_Notebook_Tach_Le_Tung_Module/M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/`](../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/README.md) (`17` CSV + `5` flag + `m8_v2_results.zip`) và đã được đưa vào tài liệu BT5 cùng `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`.

### 4.2. Hiện trạng 8 thư mục nộp bài chuẩn trong `DS317_R11_Nhom03_HoSoNopDoAn/`

| Thư mục | Người chịu trách nhiệm chính | Số tệp thực tế (không tính `.gitkeep`) | Hiện trạng đồng bộ |
| :--- | :--- | :---: | :--- |
| [`01_BaoCao/`](../DS317_R11_Nhom03_HoSoNopDoAn/01_BaoCao/README.md) | Cả nhóm (**Võ Đình Kiên** chủ trì) | **1** (`README.md`) | **Chưa ghép** Báo cáo 7 Chương hoàn chỉnh (`.docx`, `.pdf`). |
| [`02_Slides/`](../DS317_R11_Nhom03_HoSoNopDoAn/02_Slides/README.md) | **Trần Hồng Lĩnh** chủ trì toàn bộ | **1** (`README.md`) | **Trống sản phẩm** (chưa có `DS317_R11_Nhom03_Slides.pptx/.pdf`). |
| [`03_SourceCode/`](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/README.md) | **Võ Đình Kiên** | **5** (`dong_bo_ma_nguon.py`, `kiem_dinh_thong_ke_wilcoxon_dm.py`, `requirements.txt`, `environment.yml`, `README.md`) | Đã có nền tảng, **chưa đồng bộ** `app.py` và các notebook cuối qua `dong_bo_ma_nguon.py`. |
| [`04_Data/`](../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/README.md) | **Quách Tuấn Kiệt** | **3** (`demo_sample_3000.csv`, `demo_sample_3000.parquet`, `README.md`) | **Đã đủ** dữ liệu mẫu Demo (lưu ý cảnh báo `mmsi`/`trip_id` từ TV05). |
| [`05_Model/`](../DS317_R11_Nhom03_HoSoNopDoAn/05_Model/README.md) | **Võ Đình Kiên** & **Trần Hồng Lĩnh** | **2,424** | **Đã đồng bộ** đủ tham số `Engine v2.1 (3 seeds) & 2` mới nhất (`*_meta.json`, `parameters_summary.csv`, `Baseline_Ridge` `.joblib`; trọng số `.zip` quản lý ngoài Git theo `.gitignore`). |
| [`06_Results/`](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/README.md) | **Lê Sỹ Liêm** & **Huỳnh Chí Kiên** | **944** | **Đã đồng bộ** `Engine_v2_1_3Seeds/` (`84` CSV mới nhất sau cập nhật `Engine v2.1 (3 seeds)`), `DAMA_26_Dac_Trung/` (`29` tệp), `BTVN_TongHop/` (`71` tệp) và `Baseline_Ridge/` (`1` CSV). |
| [`07_Demo/`](../DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/README.md) | **Đỗ Văn Lộc** | **1** (`README.md`) | **Trống sản phẩm** (chưa đồng bộ mã nguồn Demo từ `Thanh_Vien_02_DoVanLoc/`, chưa có ảnh/video màn hình Demo). |
| [`08_QuanLyNhom/`](../DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md) | **Võ Đình Kiên** & **Đỗ Văn Lộc** | **1** (`README.md`) | **Trống sản phẩm** (chưa có biên bản họp sau Lab 3, nhật ký thực nghiệm, changelog, bảng tự đánh giá, bản khai báo AI đủ 7/7 thành viên). |
