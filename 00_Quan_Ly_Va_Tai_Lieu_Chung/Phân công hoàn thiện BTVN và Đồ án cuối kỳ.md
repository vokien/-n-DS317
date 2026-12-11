# PHÂN CÔNG HOÀN THIỆN BTVN VÀ ĐỒ ÁN CUỐI KỲ (NHÓM 03 - DS317.R11)

- **Căn cứ kiểm toán:** [Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md](B%C3%A1o%20c%C3%A1o%20ki%E1%BB%83m%20to%C3%A1n%20s%E1%BB%91%20li%E1%BB%87u%20thi%E1%BA%BFu%20v%C3%A0%20b%E1%BA%A5t%20%C4%91%E1%BB%93ng%20b%E1%BB%99.md) (lập ngày 11/12/2026).
- **Văn bản quy định đối chiếu:** [DS317_Yeu_cau_noi_dung_do_an.pdf](../DS317_Yeu_cau_noi_dung_do_an.pdf), [DS317_Huong_dan_THUC_HANH.pdf](../DS317_Huong_dan_THUC_HANH.pdf), [DS317_Huong_dan_DO_AN_MON_HOC.pdf](../DS317_Huong_dan_DO_AN_MON_HOC.pdf).
- **Nguyên tắc điều phối bắt buộc:**
  1. **Không giao đầu việc thực thi cho Võ Đình Kiên (`24520893` - TV01):** Toàn bộ công việc bổ sung số liệu, đồng bộ ngược BTVN, viết báo cáo, dựng slide, demo và hoàn thiện hồ sơ được phân bổ công bằng cho **6 thành viên (`TV02` - `TV07`)**. Võ Đình Kiên chỉ thực hiện **kiểm duyệt chất lượng và nghiệm thu cuối** ở 2 cổng bàn giao.
  2. **Đồng bộ ngược toàn diện BTVN (`BT1-BT5` & Lab 3):** Cập nhật toàn bộ `01_Bai_Tap_Ve_Nha_Chinh_Thuc/` lên chuẩn **Engine v2.1 (3 Seeds `[42, 100, 999]`)** để toàn bộ kho dùng chung một bộ số liệu duy nhất.
  3. **Hệ phân tầng thời gian thống nhất:** Sử dụng **5 khoảng rời** (`H1_LE_24h [0,24]h`, `H2a_24_48h (24,48]h`, `H2b_48_72h (48,72]h`, `H3_72_168h (72,168]h`, `H4_GT_168h >168h`) kèm 3 tầng tổng (`All`, `LE_168h`, `GT_168h`) cho **toàn bộ báo cáo, demo, slide, ROI, case study, biểu đồ và BTVN**.
  4. **Khung Báo cáo 7 Chương chuẩn PDF:** Chuẩn hóa 100% theo `DS317_Huong_dan_DO_AN_MON_HOC.pdf` (30-50 trang nội dung chính từ Chương 1 đến Chương 7, Times New Roman cỡ 13, giãn dòng 1.5, lề 3-2-2-2 cm, nộp cả `.docx` và `.pdf`).
  5. **Hai mốc Deadline cứng:**
     - **Mốc 1 (23:59 ngày 13/12/2026):** Hoàn thành toàn bộ bổ sung số liệu, đồng bộ ngược BTVN `BT1-BT5`, chuẩn hóa 5 khoảng rời, bút danh hóa dữ liệu, xuất biểu đồ 300 DPI và xử lý hết bất đồng bộ P0/P1/P2.
     - **Mốc 2 (23:59 ngày 15/12/2026):** Hoàn thành Báo cáo 7 Chương (`.docx` & `.pdf`), Bộ Slide 10 phần (`.pptx` & `.pdf`), Demo App 5 khoảng rời, Video Demo dự phòng (`<= 3` phút), Video thuyết trình đủ thành viên và Hồ sơ `08_QuanLyNhom/`.
  6. **Bắt buộc tự kiểm duyệt trước khi báo cáo:** Mỗi thành viên phải tự đọc lại toàn bộ văn bản/code mình phụ trách và tick đủ **Checklist Tự Rà Soát 10 Điểm** (Mục 4) trước khi báo cáo lên Võ Đình Kiên.

---

## 1. Sơ Đồ Phụ Thuộc Bàn Giao (11/12 - 15/12/2026)

```text
[NGÀY 11/12 - 13/12 (MỐC 1: BỔ SUNG SỐ LIỆU, ĐỒNG BỘ BTVN & CHUẨN HÓA 5 KHOẢNG RỜI)]
  ├─ TV03 (Quách Tuấn Kiệt): Bút danh hóa & xuất demo_sample_3000 (đủ 5 khoảng rời + Trip_Hash_ID)
  │    └─> Bàn giao cho TV02 cập nhật Demo App (Mốc 2)
  ├─ TV03 (Quách Tuấn Kiệt): Đồng bộ BT1/Bước 1, BT2 (RAW vs PREP + AccTEMPO), BT3/DataInventory
  ├─ TV06 (Lê Sỹ Liêm): Trích bảng 5 khoảng rời + M7+ 12 strata + ROI 5 khoảng rời + experiment_log (+49 M7+)
  │    └─> Bàn giao cho TV04 (vẽ chart), TV05 (ghép Ch.2, Ch.4, Ch.5), TV07 (làm Slide & Case Study)
  ├─ TV04 (Huỳnh Chí Kiên): EDA biểu đồ #5, Sơ đồ 7 thành phần & Star Schema (300 DPI), Bộ biểu đồ 5 khoảng rời + M7+
  │    └─> Bàn giao cho TV05 (chèn Báo cáo Ch.3, Ch.4, Ch.5) & TV07 (chèn Slide)
  ├─ TV04 (Huỳnh Chí Kiên): Đồng bộ ngược & sửa typo BT5 (2 file .docx)
  ├─ TV07 (Trần Hồng Lĩnh): Case Study lỗi 5 khoảng rời + Cập nhật M6 + Đồng bộ BT3/Lab 3 Slides & Kịch bản
  ├─ TV05 (Nguyễn Hữu Bảo Lộc): Đồng bộ BT1/Bước 4, BT1/DeXuat, BT3/ThuyetMinh & PhanCong, BT4/PhanLoai; gom 7/7 Khai báo AI
  └─ TV02 (Đỗ Văn Lộc): Đồng bộ BT1/Bước 2 + Sửa Demo App (5 khoảng rời, bút danh hóa, chú thích giả lập)
       │
       ▼  [CỔNG KIỂM DUYỆT 1 - VÕ ĐÌNH KIÊN NGHIỆM THU TỐI 13/12/2026]
       │
[NGÀY 14/12 - 15/12 (MỐC 2: HOÀN THIỆN BÁO CÁO, SLIDE, DEMO/VIDEO & HỒ SƠ CUỐI KỲ)]
  ├─ TV02: Viết Ch.1 & Ch.6 -> giao TV05; Quay Video Demo <= 3 phút + ảnh 4 Tab -> giao TV07; Hoàn thiện 08_QuanLyNhom/
  ├─ TV03: Viết Ch.3 (phần Dữ liệu + DAMA + AccTEMPO) -> giao TV05; Kiểm thử requirements.txt & chạy dong_bo_ho_so_nop.py
  ├─ TV04: Viết Ch.3 (Tiền xử lý + EDA >= 5 chart) & Ch.5 (M1, M2, M4, M8, SHAP) -> giao TV05
  ├─ TV06: Viết Ch.2 (Toán học), Ch.4 (Phương pháp), Ch.5 (M7/M7+, C0-C3, 5 khoảng rời, Wilcoxon, ROI, Ngưỡng) -> giao TV05
  ├─ TV07: Viết Ch.5 (B0, M6, Case Study 5 khoảng rời) -> giao TV05; Dựng trọn bộ Slide 10 phần (.pptx/.pdf) + Ghép Video thuyết trình 7 TV
  └─ TV05: Viết Ch.2 (SOTA) & Ch.7 -> Tổng biên tập & xuất bản Báo cáo 7 Chương (.docx/.pdf, 30-50 trang)
       │
       ▼  [CỔNG KIỂM DUYỆT 2 - VÕ ĐÌNH KIÊN NGHIỆM THU TỐI 15/12/2026]
```

---

## 2. Ma Trận Phân Công Tổng Quan (2 Mảng BTVN & Đồ Án)

### 2.1. Ma trận rà soát & đồng bộ ngược BTVN (`01_Bai_Tap_Ve_Nha_Chinh_Thuc/` - Deadline 13/12)

| Đợt BTVN | Tệp mục tiêu | Người chủ trì sửa & đồng bộ | Phối hợp cung cấp số liệu | Nội dung rà soát & cập nhật chính |
| :--- | :--- | :--- | :--- | :--- |
| **BT1** | `Bước 1 - Rà soát tài sản dữ liệu.xlsx` | **TV03 - Quách Tuấn Kiệt** | TV05 (check sheet Bảo Lộc) | Đồng bộ quy mô `320.78M -> 208.62M -> 96.99M`, 27 thuộc tính + RTMA, sửa dấu `-` ASCII. |
| **BT1** | `Bước 2 - Xác định bối cảnh và nhu cầu doanh nghiệp.docx` | **TV02 - Đỗ Văn Lộc** | TV06 (đơn giá ILWU) | Đổi đơn giá sang ILWU `56.85 USD/h/người` (tổ 12 người), lưu tàu `15,800-90,500 USD/ngày`, khung 5 khoảng rời. |
| **BT1** | `Bước 3 - Chuyển bài toán nghiệp vụ thành bài toán KPDL.docx` | **TV06 - Lê Sỹ Liêm** | TV03 | Cập nhật `96,998,859 PREP_27`, `102,050` chuyến, `11,632` tàu, 5 khoảng rời, phạm vi 7 mô hình + M7+. |
| **BT1** | `Bước 4 - Thẩm định tính khả thi.docx` & `DS317.R11_Nhom03_DeXuat.docx/.pdf` | **TV05 - Nguyễn Hữu Bảo Lộc** | TV02, TV03, TV06 | Xóa lỗi copy-paste PA1->PA2/PA3, sửa `Q1 0% missing`, thống nhất `alpha`, bỏ `DS317.P11`, dùng 5 khoảng rời, xuất `.pdf` cho `DeXuat`. |
| **BT2** | `BT - Đo lường và giám sát độ đo chất lượng dữ liệu.docx/.pdf` | **TV03 - Quách Tuấn Kiệt** | TV04 (gửi `fig7`, `fig8`) | Bổ sung bảng Trước/Sau `RAW_18 -> PREP_27`, **AccTEMPO (`V0..V3`)**, chẩn đoán `F1-F4`, biểu đồ `fig7` & `fig8`, xuất `.pdf`. |
| **BT3 (Lab 3)** | `Lab3_DS317.R11_Nhom03_ThuyetMinh.docx/.pdf` & `PhanCong.docx/.pdf` | **TV05 - Nguyễn Hữu Bảo Lộc** | TV03, TV04, TV06, TV07 | Đồng bộ `ThuyetMinh` lên Engine v2.1 3-Seed + 5 khoảng rời + `>= 5` EDA + `M8`/`M7+`/`AccTEMPO`; sửa `PhanCong` đúng Khoa `KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN`, mã `DS317.R11`, tổng `100.00%`. |
| **BT3 (Lab 3)** | `Lab3_DS317.R11_Nhom03_DataInventory.xlsx` & `Code.ipynb` | **TV03 - Quách Tuấn Kiệt** | TV04 | Đổi `80.78M` -> `208.62M / 96.99M`, 27 thuộc tính + RTMA, thêm cột *Time of Availability (as-of)*, cập nhật `Code.ipynb`. |
| **BT3 (Lab 3)** | `Lab3_DS317.R11_Nhom03_Slides.pdf` (+ `.pptx`) & `Kịch bản 15 phút` | **TV07 - Trần Hồng Lĩnh** | TV05, TV03 | Cập nhật số liệu trên Slide Lab 3 & Kịch bản 15 phút cho khớp `ThuyetMinh` mới; lưu cả `.pptx` & nén `Lab3_DS317.R11_Nhom03.zip`. |
| **BT4** | `Phân loại phương thức học của các thuật toán dự kiến.docx` | **TV05 - Nguyễn Hữu Bảo Lộc** | TV07 | Xóa 19 typo `Engine v2.1 (3 seeds).1`, bổ sung đủ 5 phương thức học (gồm Unsupervised K-Means/GMM/IF ở BT5/M8). |
| **BT4** | `Liệt kê độ đo...`, `Kịch bản thực nghiệm.docx`, `Kế hoạch giám sát...docx` | **TV06 - Lê Sỹ Liêm** | TV07 | Bổ sung `WAPE`, `MASE`, `AsymCost`, `Under_pct`, `Within_3h`, `PICP_90`, `MPIW`, `Winkler`, `ExpCost`, Ngưỡng chấp nhận; thay KB1-KB3 cũ bằng Engine v2.1 3-Seed + 5 khoảng rời; xóa typo & 5 link rác MathJax trong `Kế hoạch giám sát`; thêm bảng Chỉ số-Ngưỡng-Tần suất & 3 cơ chế retrain. |
| **BT5** | `BT5 - Gom nhóm...docx`, `Đề xuất ý tưởng làm giàu...docx`, `ais_sample...parquet` | **TV04 - Huỳnh Chí Kiên** *(2 file Word)* & **TV03 - Quách Tuấn Kiệt** *(parquet)* | TV06 (Wilcoxon M8) | Bút danh hóa parquet (bỏ `mmsi`, `vessel_name`, `imo`, `call_sign`); nối kết quả `Raw` vs `Raw + M8` + Wilcoxon `9/9` + 5 khoảng rời; xóa 11 typo `Engine v2.1 (3 seeds).1`. |

### 2.2. Ma trận hoàn thiện Báo cáo 7 Chương chuẩn `DS317_Huong_dan_DO_AN_MON_HOC.pdf` (Deadline 15/12)

| Chương chuẩn PDF | Nội dung bắt buộc theo PDF | Nguồn bản thảo hiện có (ánh xạ lại) | Thành viên viết & hoàn thiện |
| :--- | :--- | :--- | :--- |
| **Phần đầu** | Trang bìa, Mục lục, Danh mục bảng/hình/viết tắt, Bảng phân công & đánh giá nhóm | Từ `08_QuanLyNhom/` & mẫu trường | **TV05** *(ghép chuẩn Word)* + **TV02** *(bảng phân công & tự đánh giá)* |
| **Chương 1. Tổng quan** | Bối cảnh doanh nghiệp & vấn đề nghiệp vụ; Mục tiêu đề tài; Phát biểu bài toán 5 thành phần; Phạm vi & giới hạn; Đóng góp chính; Bố cục báo cáo | Chưa có bản thảo riêng (`BT1/Bước 2, 3`) | **TV02 - Đỗ Văn Lộc** |
| **Chương 2. Cơ sở lý thuyết và công trình liên quan** | Khái niệm nền tảng; Nguyên lý, ưu/nhược điểm, độ phức tạp của từng phương pháp ML/DL & CLDL (DAMA, AccTEMPO); Khảo sát `>= 5` công trình liên quan & điểm khác biệt | `TV05/Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu.md` *(chuyển sang Ch.2)* + `TV06/Chuong_02_Co_So_Toan_Hoc_M6_M7.md` | **TV05 - Nguyễn Hữu Bảo Lộc** *(SOTA, DAMA, AccTEMPO)* & **TV06 - Lê Sỹ Liêm** *(7 thuật toán, M6/M7/M7+, Wilcoxon)* |
| **Chương 3. Dữ liệu** | Nguồn gốc & cách thu thập; Từ điển dữ liệu đầy đủ; Kết quả đánh giá CLDL 6 chiều & AccTEMPO; Quy trình tiền xử lý & kỹ thuật đặc trưng (kèm lý do); EDA `>= 5` biểu đồ + nhận định nghiệp vụ | `TV03/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md` + phần Tiền xử lý/EDA còn thiếu của `TV04` | **TV03 - Quách Tuấn Kiệt** *(Dữ liệu, Từ điển, DAMA, AccTEMPO)* & **TV04 - Huỳnh Chí Kiên** *(Tiền xử lý, Đặc trưng, EDA `>= 5` biểu đồ)* |
| **Chương 4. Phương pháp đề xuất** | Kiến trúc tổng thể (7 thành phần, Medallion/Delta); Mô tả chi tiết từng mô hình (`>= 3`, thực tế 7 mô hình + Baseline, tham số, chiến lược tinh chỉnh); Kịch bản thực nghiệm (`80/10/10` 3-Seed, độ đo, 5 khoảng rời, công cụ & môi trường) | `TV01/Kien_Truc_Du_Lieu_Lon_Va_BI.md`, `Khung 5 tiêu chí...md`, `TV04/buoc2_chuong4.md`, `TV06/Chuong_04...md` | **TV06 - Lê Sỹ Liêm** *(chủ trì chỉnh lý & viết đầy đủ Ch.4)* + **TV04** *(cung cấp sơ đồ kiến trúc & hình ảnh)* |
| **Chương 5. Kết quả thực nghiệm và bàn luận** | Bảng so sánh mô hình theo toàn bộ độ đo (3 tầng tổng + 5 khoảng rời, WAPE/MASE, độ ổn định 9 lượt); Trực quan hóa; Phân tích lỗi Case Study 5 khoảng rời; Feature importance & SHAP 3.48M; Quy đổi giá trị nghiệp vụ (ROI + M7+); Đối chiếu ngưỡng chấp nhận | `TV03` (M3), `TV04` (M1, M2, SHAP), `TV05` (M5), `TV06` (M7, ROI), `TV07` (M6, Case Study) — **còn thiếu M4, M8, C0-C3, M7+, 5 khoảng rời, Độ ổn định** | **TV04** *(M1, M2, M4 RTMA, M8, SHAP, Bộ biểu đồ 5 khoảng rời)* + **TV05** *(M5 + ghép tổng Chương 5)* + **TV06** *(M7/M7+, C0-C3, 5 khoảng rời, Độ ổn định, Wilcoxon, ROI, Ngưỡng chấp nhận)* + **TV07** *(B0, M6, Case Study 5 khoảng rời)* + **TV03** *(sửa M3)* |
| **Chương 6. Ứng dụng và triển khai** | Mô tả chương trình Demo (`app.py`, giao diện, luồng sử dụng, khớp số liệu); Kiến trúc triển khai doanh nghiệp; Kế hoạch giám sát (`PSI/JSD`, `F1-F4`), bảo trì & retrain; Phân tích rủi ro vận hành, thiên lệch, quyền riêng tư (`Luật 91/2025/QH15`) | Chưa có bản thảo (`TV02`) + `TV05/Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md` | **TV02 - Đỗ Văn Lộc** *(chủ trì Ch.6)* + **TV05** *(cung cấp mục Rủi ro thiên lệch & Pháp lý)* |
| **Chương 7. Kết luận và hướng phát triển** | Tóm tắt kết quả đối chiếu từng mục tiêu đề tài; Hạn chế tồn tại; Hướng phát triển tiếp theo | Chưa có bản thảo | **TV05 - Nguyễn Hữu Bảo Lộc** |
| **Phần cuối** | Tài liệu tham khảo (`>= 10` nguồn IEEE); Phụ lục (Hướng dẫn cài đặt/chạy, Cấu trúc mã nguồn, Nhật ký thực nghiệm `experiment_log.csv`, Nhật ký thay đổi Lab 3 -> Final, Khai báo sử dụng AI 7/7 thành viên) | `TV05/references.bib`, `08_QuanLyNhom/` | **TV05** *(TLTK, Khai báo AI, Tổng biên tập DOCX/PDF)* + **TV02** *(Nhật ký thay đổi & thực nghiệm)* + **TV03** *(Hướng dẫn cài đặt & cấu trúc mã nguồn)* |

### 2.3. Ma trận hoàn thiện 8 Thư mục Hồ sơ Nộp Đồ án (`DS317_R11_Nhom03_HoSoNopDoAn/` - Deadline 15/12)

| Thư mục / Tệp | Yêu cầu chuẩn PDF | Người chủ trì hoàn thiện | Trạng thái đích đến 15/12 |
| :--- | :--- | :--- | :--- |
| `README.md` | Giới thiệu, hướng dẫn cài đặt & chạy, danh sách thành viên, link dữ liệu lớn | **TV03 - Quách Tuấn Kiệt** | Cập nhật đúng số đếm tệp (`86` notebook...), hướng dẫn tái lập đã kiểm thử sạch. |
| `01_BaoCao/` | Báo cáo đồ án ở **cả PDF và DOCX** (`30-50` trang nội dung chính) | **TV05 - Nguyễn Hữu Bảo Lộc** *(Tổng biên tập)* | Có `BaoCao_CuoiKy_DS317.R11_Nhom03.docx` và `.pdf` đạt chuẩn lề/font/đánh số/dấu `-`. |
| `02_Slides/` | Bộ slides thuyết trình 10 phần (**PDF và PPTX**) | **TV07 - Trần Hồng Lĩnh** *(Chủ trì)* | Có `DS317_R11_Nhom03_Slides.pptx` và `.pdf` đủ 10 phần, khớp 100% số liệu 5 khoảng rời. |
| `03_SourceCode/` | Toàn bộ mã nguồn + `demo_app/` + `requirements.txt` | **TV03** *(kiểm thử tái lập)* & **TV02** *(đồng bộ `demo_app/`)* | Đã cập nhật `demo_app/` 5 khoảng rời + `Trip_Hash_ID`; `requirements.txt` cài chạy thành công. |
| `04_Data/` | Dữ liệu mẫu đủ chạy demo (đại diện cả 5 khoảng rời, 0 PII) | **TV03 - Quách Tuấn Kiệt** | `demo_sample_3000.{csv,parquet,audit.json}` đủ 5 khoảng rời `H1..H4`, đã hash `trip_id` -> `Trip_Hash_ID`. |
| `05_Model/` | Các mô hình đã huấn luyện | **TV03 - Quách Tuấn Kiệt** | Chạy lại `dong_bo_ho_so_nop.py` nếu có cập nhật, đồng bộ `05_Model/README.md`. |
| `06_Results/` | Bảng kết quả, biểu đồ, nhật ký `experiment_log.csv` | **TV06** *(CSV/log)* & **TV04** *(biểu đồ)* | `experiment_log.csv` bổ sung đủ 49 dòng `M7+`; bổ sung biểu đồ 5 khoảng rời & EDA #5. |
| `07_Demo/` | **Video demo dự phòng (`<= 3` phút)**, kịch bản demo, **Video thuyết trình có đủ thành viên** | **TV02** *(Demo + Video Demo)* & **TV07** *(Video thuyết trình 7 TV)* | Có đủ kịch bản demo 5 khoảng rời, ảnh 4 tab, Video Demo `<= 3` phút và Video thuyết trình 7 TV. |
| `08_QuanLyNhom/` | Thuyết minh Lab 3 đã cập nhật, Khai báo AI 7/7, Biên bản họp sau Lab 3, Bảng đánh giá đóng góp % (tổng 100%) | **TV02 - Đỗ Văn Lộc** & **TV05** *(phần Khai báo AI)* | Đủ hồ sơ, sửa `08_QuanLyNhom/README.md` dòng 51, đồng bộ bản Lab 3 mới nhất từ `BT3/`. |

---

## 3. Phân Công Chi Tiết Từng Thành Viên (6 Thành Viên Thực Thi)

---

### 3.1. Thành viên 02: Đỗ Văn Lộc (MSSV: `24520977`) - Kỹ sư Demo App, Chương 1 & 6, Hồ sơ Quản lý

#### Đợt 1 - Bổ sung số liệu, đồng bộ BTVN & sửa Demo App (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV02-D1-01` | Đồng bộ ngược `BT1/Bước 2`: đổi đơn giá `480 USD/h`, phạt cẩu `1,200 USD/h`, lưu tàu `18,000-50,000` sang đơn giá chuẩn ILWU `56.85 USD/h/người` (tổ 12 người = `682.20 USD/h`), lưu tàu `15,800-90,500 USD/ngày` và tầm nhìn 5 khoảng rời; chuẩn hóa dấu `-` ASCII. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/Bước 2 - Xác định bối cảnh và nhu cầu doanh nghiệp.docx` | Khớp 100% đơn giá với `Maritime_Logistics_ROI_Model_3Seeds.xlsx`; 0 dấu `–`/`—`. |
| `TV02-D1-02` | Nâng cấp Demo App (`app.py`, `config.yaml`, `data_loader.py`, `model_inference.py`, `tab1..tab4`, `HDSD_Demo_Streamlit.md`) sang **5 khoảng rời (`H1..H4`)** + hiển thị số liệu kiểm thử khớp báo cáo Chương 5; nhận `demo_sample_3000` mới từ TV03 dùng `Trip_Hash_ID`. | `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/` -> đồng bộ sang `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/` & `07_Demo/` | Chạy app không lỗi trên `demo_sample_3000` mới; không còn cụm `24 - 72 giờ` cũ; hiển thị bảng so sánh khớp `benchmark_5horizons_mean_std.csv`. |
| `TV02-D1-03` | Xử lý cảnh báo minh bạch & pháp lý trên Demo App: (1) thêm banner/chú thích rõ trên UI Tab 1 rằng `Pred_Hours` & khoảng 90% là từ mô hình thật, còn `Self_Reported_Offset_h` là tham số mô phỏng độ lệch lịch tự khai báo (`rng(42)`); (2) sửa `"ẩn danh"` -> `"bút danh hóa"` trong `app.py` và các doc liên quan. | `demo_app/app.py`, `demo_app/components/tab1_dispatch.py`, `07_Demo/README.md`, `08_QuanLyNhom/README.md` | Không còn từ `"ẩn danh"` sai bản chất ở app & README; ghi chú giả lập `Self_Reported_Offset_h` rõ ràng ngay trên UI. |
| `TV02-D1-04` | Sửa dòng 51 trong `08_QuanLyNhom/README.md` (bỏ câu *"chỉ dùng AI mã nguồn mở để sửa chính tả"*); điền đầy đủ phần khai báo sử dụng AI cá nhân (`3.3`) gửi TV05. | `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md` & gửi nội dung cho TV05 | Khớp hoàn toàn với `Ban_Khai_Bao_Su_Dung_AI.docx`. |

#### Đợt 2 - Viết Báo cáo, Quay Video Demo & Hoàn thiện Hồ sơ Quản lý (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV02-D2-01` | Viết **Chương 1 (Tổng quan)** đúng chuẩn `DS317_Huong_dan_DO_AN_MON_HOC.pdf` (Bối cảnh, Mục tiêu đo lường được, Phát biểu 5 thành phần, Phạm vi, Đóng góp chính, Bố cục; **không đưa SOTA 1.4 vào Ch.1**). | `Thanh_Vien_02_DoVanLoc/Chuong_01_Tong_Quan.md` & `.docx` | Gửi **TV05** ghép Báo cáo; gửi input **Phần 1 Slide** cho **TV07**. |
| `TV02-D2-02` | Viết **Chương 6 (Ứng dụng và triển khai)** (mô tả Demo `app.py`, luồng dữ liệu, kiến trúc triển khai, giám sát `PSI/JSD`, `F1-F4`, cơ chế retrain; ghép mục Rủi ro thiên lệch & Pháp lý từ TV05). | `Thanh_Vien_02_DoVanLoc/Chuong_06_Ung_Dung_Va_Trien_Khai.md` & `.docx` | Gửi **TV05** ghép Báo cáo. |
| `TV02-D2-03` | Quay **Video quay màn hình Demo dự phòng (`<= 3` phút, rõ nét)** theo `Kich_Ban_Demo_3_Phut.md` (đã cập nhật 5 khoảng rời) + chụp ảnh sắc nét 4 Tab chức năng. | `DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/` (`Demo_Video_Nhom03.mp4`, ảnh 4 tab, `Kich_Ban_Demo_3_Phut.md`, `HDSD_Demo_Streamlit.md`) | Gửi ảnh & clip demo cho **TV07** chèn **Phần 8/9 Slide**. |
| `TV02-D2-04` | Hoàn thiện trọn bộ **`08_QuanLyNhom/`**: Biên bản họp nhóm giai đoạn sau Lab 3 (từ `Mau_Bien_Ban_Hop_Nhom.md`), Nhật ký thực nghiệm tổng hợp, cập nhật `Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md` (bỏ nhắc `24-72h`), Bảng đánh giá đóng góp % cuối kỳ của 7 thành viên (tổng `100.00%`, từ `Mau_Bang_Danh_Gia_Dong_Gop_Cuoi_Ky.md`). | `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/` | Báo cáo **TV01** nghiệm thu cổng 15/12. |

---

### 3.2. Thành viên 03: Quách Tuấn Kiệt (MSSV: `24520911`) - Kỹ sư Dữ liệu Mẫu, DAMA, AccTEMPO, Chương 3 & Tái lập

#### Đợt 1 - Bổ sung số liệu, bút danh hóa PII & đồng bộ BTVN (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV03-D1-01` | Sửa `DS317_Trich_Xuat_Data_Demo_39_Cols.ipynb` và tái trích xuất **`demo_sample_3000.{csv,parquet,audit.json}`**: (1) thay `trip_id` chứa MMSI thật bằng **`Trip_Hash_ID`** (0 lộ MMSI trong mọi cột); (2) phân tầng lấy mẫu đại diện đủ cả **5 khoảng rời (`H1`, `H2a`, `H2b`, `H3`, `H4 >168h`)**; cập nhật `04_Data/README.md`. | `Thanh_Vien_03_QuachTuanKiet/`, `DS317_R11_Nhom03_HoSoNopDoAn/04_Data/`, gửi ngay sang `Thanh_Vien_02_DoVanLoc/data/` | `demo_sample_3000` có đủ 5 khoảng rời (`H4 > 0` dòng), 0 cột chứa MMSI thật, cập nhật `audit.json` khớp SHA-256. |
| `TV03-D1-02` | Bút danh hóa tệp mẫu BT5 [`ais_sample_clustering_outlier.parquet`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/Ket_Qua_Thuc_Nghiem/ais_sample_clustering_outlier.parquet): loại bỏ `vessel_name`, `imo`, `call_sign`, hash `mmsi -> Vessel_Hash_ID`; cập nhật `DS317_BT5_Chay_Thuc_Nghiem_Va_Xuat_So_Lieu.py` & notebook BT5 nếu cần chạy lại. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/Ket_Qua_Thuc_Nghiem/ais_sample_clustering_outlier.parquet` | Kiểm tra schema không còn `mmsi`, `vessel_name`, `imo`, `call_sign`. |
| `TV03-D1-03` | Đồng bộ ngược **`BT1/Bước 1 - Rà soát tài sản dữ liệu.xlsx`** và **`BT3/Lab3_DS317.R11_Nhom03_DataInventory.xlsx`** (+ `08_QuanLyNhom/Lab3_DS317.R11_Nhom03_DataInventory.xlsx`) & **`Lab3_DS317.R11_Nhom03_Code.ipynb`**: cập nhật quy mô `320.78M -> 208.62M RAW_18 -> 96.99M PREP_27`, 27 thuộc tính + 12 thuộc tính RTMA, thêm cột **Time of Availability (as-of)** chống rò rỉ; chuẩn hóa dấu `-`. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_.../` & `BT3_.../` & `08_QuanLyNhom/` | Không còn số cũ `80,782,630` hay `14.03 GB` mâu thuẫn; đủ 3 sheet chuẩn và cột `as-of`. |
| `TV03-D1-04` | Đồng bộ ngược **`BT2 - Đo lường và giám sát độ đo chất lượng dữ liệu.docx/.pdf`**: bổ sung bảng Trước/Sau `RAW_18 -> PREP_27` (`dama_comparison_raw_vs_prep27.csv`), bảng phân rã Q1-Q4 (`dama_quarterly_before_after_summary.csv`), **chỉ số AccTEMPO (`acctempo_diagnostic_summary.csv`)**, chẩn đoán chế độ lỗi `F1-F4`, chèn biểu đồ `fig7` & `fig8` (nhận từ TV04). | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT2_Do_Luong_Chat_Luong_Du_Lieu/` | Báo cáo BT2 có đủ 6 chiều Trước/Sau + AccTEMPO + Q1-Q4 + xuất `.pdf` sạch dấu `-`. |
| `TV03-D1-05` | Sửa sai số lượng đặc trưng trong `Bao_cao_Modules/Bao_cao_Thuc_nghiem_Module_M3_Ablation_Study.docx` (`EXP4=23`, `EXP5=22`, `EXP6=40` khớp `m3_v2_master_summary_mean_std.csv`); sửa `"Mã Gia Kiệt"` -> `"Võ Đình Kiên"` tại dòng 151 `Chuong_05_Phan_Module_M3_Feature_Engineering.md/.docx` và bổ sung bảng M3 theo 5 khoảng rời; khai báo AI phần `3.4` gửi TV05. | `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Bao_cao_Modules/Bao_cao_Thuc_nghiem_Module_M3_Ablation_Study.docx`, `Thanh_Vien_03_QuachTuanKiet/` | 0 lỗi số đặc trưng M3; 0 lỗi tên thành viên; có số liệu M3 theo 5 khoảng rời. |

#### Đợt 2 - Viết Chương 3 (phần Dữ liệu), Kiểm thử Tái lập & Đồng bộ Hồ sơ (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV03-D2-01` | Cập nhật `Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md/.docx` khớp chuẩn **Chương 3 (phần Dữ liệu, Từ điển, DAMA 6 chiều, AccTEMPO, Data Drift PSI/JSD Q1-Q4)**; sửa thuật ngữ `"ẩn danh"` -> `"bút danh hóa"`. | `Thanh_Vien_03_QuachTuanKiet/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md/.docx` | Gửi **TV05** ghép phần đầu Chương 3 cùng phần Tiền xử lý/EDA của **TV04**. |
| `TV03-D2-02` | Cập nhật `Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md` bổ sung AccTEMPO & 5 khoảng rời. | `Thanh_Vien_03_QuachTuanKiet/Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md` | Gửi **TV07** dựng Slide Phần 3. |
| `TV03-D2-03` | Kiểm thử sạch môi trường từ `03_SourceCode/requirements.txt` & `environment.yml`, cập nhật `Kiem_Tra_Tai_Lap_Code.md`, chạy `python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py`, cập nhật đúng số đếm tệp trong `DS317_R11_Nhom03_HoSoNopDoAn/README.md` (`86` notebooks...) & viết mục Phụ lục Cài đặt/Cấu trúc mã nguồn. | `DS317_R11_Nhom03_HoSoNopDoAn/README.md`, `03_SourceCode/README.md`, `Thanh_Vien_03_QuachTuanKiet/Kiem_Tra_Tai_Lap_Code.md` | Gửi Phụ lục Cài đặt cho **TV05** ghép cuối Báo cáo; báo **TV01** nghiệm thu. |

---

### 3.3. Thành viên 04: Huỳnh Chí Kiên (MSSV: `24520880`) - EDA `>= 5` Biểu đồ, Bộ Biểu đồ 5 Khoảng rời 300 DPI, BT5, M1/M2/M4/M8/SHAP

#### Đợt 1 - Bổ sung biểu đồ thiếu, chuẩn hóa 5 khoảng rời & đồng bộ BT5 (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV04-D1-01` | Thiết kế bổ sung **Biểu đồ EDA thứ 5 & 6 (`DPI >= 300`)** (đáp ứng yêu cầu `>= 5` biểu đồ EDA của `DS317_Yeu_cau_noi_dung_do_an.pdf`): (1) Phân bố `Target_Hours` & tỷ trọng theo **5 khoảng rời (`H1..H4`)** qua 4 Quý Q1-Q4; (2) Biến động tỷ lệ thiếu / chất lượng hoặc tốc độ theo mùa vụ Q1-Q4 kèm nhận định nghiệp vụ. | `04_So_Lieu_Kiem_Ke_Va_Bieu_Do/Hinh_Anh_Bieu_Do_Chung/` & `06_Results/` | Có đủ `>= 5` biểu đồ EDA `DPI >= 300` (`.png` & `.pdf`), có chú thích nhận định nghiệp vụ. |
| `TV04-D1-02` | Vẽ sơ đồ hình ảnh `DPI >= 300` (`.png` & `.pdf`) cho **Kiến trúc dữ liệu lớn 7 thành phần (Medallion/Delta)** và **Lược đồ hình sao Star Schema (1 Fact + 5 Dim)** dựa trên đặc tả trong `TV01/Kien_Truc_Du_Lieu_Lon_Va_BI.md`. | `Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/` | Đáp ứng Bước 2 PDF; bàn giao ngay cho **TV06** (Ch.4), **TV02** (Ch.6) & **TV07** (Slide). |
| `TV04-D1-03` | Nâng cấp bộ biểu đồ Engine v2.1 (`DPI >= 300`, `.png` & `.pdf`) lên chuẩn **5 khoảng rời (`H1`, `H2a`, `H2b`, `H3`, `H4`)**: (1) sửa `fig5`, `fig6` trong `generate_buoc4_fig5_fig6.py` từ 3 nhóm sang **5 khoảng rời**; (2) cập nhật `fig3` Delta Ablation đủ `M1-M8` & `C0-C3`; (3) vẽ biểu đồ mới so sánh **`M7+` (`E0_Global` vs `E0_Adaptive` vs `E4_Asym_Norm`) về `PICP_90`, `MPIW` và `Exp_Berth_Cost_USD` theo 5 khoảng rời** từ `m7_plus_summary_12strata.csv`; sửa `chu_thich_bieu_do.md` bỏ `24-72h` & dấu `–`/`—`. | `Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/` -> đồng bộ sang `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/charts/` & `06_Results/` | 100% biểu đồ Chương 4 & 5 dùng **5 khoảng rời**, `DPI >= 300`, khớp số liệu `benchmark_5horizons_mean_std.csv` & `m7_plus_summary_12strata.csv`. |
| `TV04-D1-04` | Đồng bộ ngược **`BT5`** (`BT5 - Gom nhóm và xác định ngoại lai dữ liệu AIS.docx` & `Đề xuất ý tưởng làm giàu dữ liệu Chương 8 và Chương 10.docx`): xóa **11 typo `Engine v2.1 (3 seeds).1`**, sửa chuẩn dấu `-`, bổ sung kết nối `Raw` vs `Raw + M8`, bảng **Wilcoxon Holm (`9/9` lượt thắng `EXP2_TH2b_C10`)** và kết quả `M8` theo **5 khoảng rời**; điền khai báo AI phần `3.5` gửi TV05. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/` | 0 typo `Engine v2.1 (3 seeds).1`; đủ số liệu M8 5 khoảng rời & Wilcoxon `9/9`. |

#### Đợt 2 - Viết phần Tiền xử lý/EDA (Ch.3), M1/M2/M4/M8/SHAP (Ch.5) & Bàn giao hình ảnh (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV04-D2-01` | Viết bản thảo **Chương 3 (phần Tiền xử lý, Kỹ thuật đặc trưng M1-M3 & EDA `>= 5` biểu đồ)** theo mẫu *Phát hiện - Hành động - Lý do* và giao thức chống rò rỉ dữ liệu (`RECOVER_Q1_RAW_NANS = True`, `ffill` nhân quả, chia tập `80/10/10`). | `Thanh_Vien_04_HuynhChiKien/Chuong_03_Phan_Tien_Xu_Ly_Va_EDA.md` & `.docx` | Gửi **TV05** ghép tiếp sau phần Dữ liệu/DAMA của **TV03** trong Chương 3. |
| `TV04-D2-02` | Cập nhật `buoc3_chuong5_m1_m2.md`, `buoc5_chuong5_shap.md` (thêm phân rã 5 khoảng rời) và viết bổ sung **Chương 5 phần `M4 (RTMA_32)` và `M8 (EXP0..EXP4)`** (theo `Tong_Hop_Ket_Qua...md` & `benchmark_5horizons_mean_std.csv`). | `Thanh_Vien_04_HuynhChiKien/Chuong_05_M1_M2_M4_M8_SHAP.md` & `.docx` | Gửi **TV05** ghép Chương 5. |
| `TV04-D2-03` | Cập nhật input **Phần 4 (Kiến trúc), Phần 5 (Ablation M1-M8) & Phần 7 (SHAP)** kèm trọn bộ file ảnh PNG `DPI >= 300`. | `Thanh_Vien_04_HuynhChiKien/` | Gửi **TV07** dựng Slide. |

---

### 3.4. Thành viên 05: Nguyễn Hữu Bảo Lộc (MSSV: `24520983`) - SOTA, Đồng bộ BT1/BT3/BT4, Khai báo AI, Tổng Biên Tập Báo Cáo 7 Chương & Chương 7

#### Đợt 1 - Đồng bộ BT1/BT3/BT4, M5 5 khoảng rời & Gom 7/7 Khai báo AI (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV05-D1-01` | Đồng bộ ngược **`BT1/Bước 4 - Thẩm định tính khả thi.docx`** & **`DS317.R11_Nhom03_DeXuat.docx/.pdf`**: xóa đoạn copy-paste PA1 dán lặp vào PA2/PA3, sửa `Q1 0% missing` (đổi sang chuẩn `RECOVER_Q1_RAW_NANS = True`), bỏ `DS317.P11`, thống nhất `alpha`, quy mô `96,998,859 PREP_27` và **5 khoảng rời**; xuất lại `.pdf` cho `DeXuat`. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/` | Không còn copy-paste PA2/PA3, không còn `DS317.P11`, xuất đủ `.docx` & `.pdf`. |
| `TV05-D1-02` | **Chủ trì đồng bộ ngược `BT3 (Lab 3)`**: cập nhật [`Lab3_DS317.R11_Nhom03_ThuyetMinh.docx/.pdf`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/Lab3_DS317.R11_Nhom03_ThuyetMinh.docx) & [`Lab3_DS317.R11_Nhom03_PhanCong.docx/.pdf`](../01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/Lab3_DS317.R11_Nhom03_PhanCong.docx) (và đồng bộ sang `08_QuanLyNhom/`): bỏ số cũ `Ridge 15.79h`, `80.78M`, `<= 6.0h`, `+-14.09h`; đưa đủ **Engine v2.1 3-Seed, 7 mô hình, 5 khoảng rời, `M8`, `M7+`, `AccTEMPO`, `>= 5` biểu đồ EDA**; sửa tên Khoa `KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN`, mã `DS317.R11`, tổng đóng góp **`100.00%`**, ghi chú sĩ số 7 thành viên theo phân chia lớp. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/` & `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/` | Thuyết minh Lab 3 & Phân công khớp 100% số liệu Engine v2.1 3-Seed, đúng tên Khoa/lớp, tổng 100.00%, dấu `-` ASCII. |
| `TV05-D1-03` | Đồng bộ ngược **`BT4/Phân loại phương thức học của các thuật toán dự kiến.docx`**: xóa sạch **19 typo `Engine v2.1 (3 seeds).1`**, bổ sung phân loại đầy đủ 5 phương thức học (Supervised 7 mô hình, Unsupervised K-Means/GMM/IF từ BT5/M8, và lập luận 3 phương thức còn lại); cập nhật `Chuong5_Module_M5.md/.docx` & `BaoCao_M5.docx` bổ sung bảng **M5 theo 5 khoảng rời** (`T1`/`ST1` trên `H1..H4`). | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT4_.../` & `03_Bao_Cao_.../BaoCao_M5.docx` & `Thanh_Vien_05_NguyenHuuBaoLoc/` | 0 typo `Engine v2.1 (3 seeds).1`; M5 có đủ số liệu 5 khoảng rời. |
| `TV05-D1-04` | Hoàn thiện mục `3.1` (xóa `[ ]`, `[Bảo Lộc xác nhận lại...]`), thu nhận phần khai báo của 6 thành viên còn lại (`TV01..TV04, TV06, TV07`, riêng phần TV01 chỉ hỏi xác nhận đã dùng công cụ gì nếu có khi làm Engine v2.1 để ghi nhận trung thực) và tổng hợp Bảng mục `4` trong **`Ban_Khai_Bao_Su_Dung_AI.docx`**. Hoàn thiện `references.bib` (`>= 10` tài liệu IEEE chuẩn xác). | `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/Ban_Khai_Bao_Su_Dung_AI.docx` & `Thanh_Vien_05_NguyenHuuBaoLoc/` | Đủ 7/7 bảng khai báo AI, 0 placeholder `[ ]`. |

#### Đợt 2 - Viết Ch.2 (SOTA), Ch.7 & Tổng Biên Tập Báo Cáo 7 Chương (`01_BaoCao/`) (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV05-D2-01` | Chuyển `Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu` thành **Chương 2 (phần Công trình liên quan `>= 5` bài báo & Cơ sở DAMA/AccTEMPO)** ghép cùng phần Toán học từ **TV06**; viết **Chương 7 (Kết luận & Hướng phát triển)** đối chiếu từng mục tiêu đề tài. | `Thanh_Vien_05_NguyenHuuBaoLoc/Chuong_02_SOTA_DAMA.md` & `Chuong_07_Ket_Luan_Va_Huong_Phat_Trien.md` | Ghép trực tiếp vào Báo cáo tổng thể. |
| `TV05-D2-02` | **Tổng biên tập Báo cáo Đồ án 7 Chương (`01_BaoCao/`):** Ghép hoàn chỉnh Phần đầu + Chương 1 (`TV02`) + Chương 2 (`TV05+TV06`) + Chương 3 (`TV03+TV04`) + Chương 4 (`TV06`) + Chương 5 (`TV04+TV05+TV06+TV07+TV03`) + Chương 6 (`TV02+TV05`) + Chương 7 (`TV05`) + Phần cuối (`>= 10` TLTK IEEE, Phụ lục cài đặt/mã nguồn, `experiment_log.csv`, Nhật ký thay đổi, Khai báo AI). Kiểm chuẩn **30-50 trang nội dung chính**, khổ A4, lề `3-2-2-2 cm`, `Times New Roman 13`, `giãn dòng 1.5`, tiêu đề bảng trên / hình dưới, **0 dấu `–`/`—`**, xuất cả `.docx` & `.pdf`. | `DS317_R11_Nhom03_HoSoNopDoAn/01_BaoCao/BaoCao_CuoiKy_DS317.R11_Nhom03.docx` & `.pdf` | Báo cáo **TV01** nghiệm thu cổng 15/12. |
| `TV05-D2-03` | Cập nhật `Noi_Dung_Slide_Phan_2_va_10.md/.docx` theo 5 khoảng rời & chuẩn bút danh hóa. | `Thanh_Vien_05_NguyenHuuBaoLoc/` | Gửi **TV07** dựng Slide Phần 2 & 10. |

---

### 3.5. Thành viên 06: Lê Sỹ Liêm (MSSV: `24520951`) - Dữ liệu 5 Khoảng rời, ROI 5 Khoảng rời, Đồng bộ BT4, Ch.2/4/5

#### Đợt 1 - Chuẩn hóa 5 khoảng rời, M7+, ROI, `experiment_log` & Đồng bộ BT1/BT4 (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV06-D1-01` | Nâng cấp hệ thống phân tích thời gian (`time_group_analysis/`) & kiểm định thống kê (`statistical_tests/`) sang **5 khoảng rời (`H1`, `H2a`, `H2b`, `H3`, `H4`)**: xuất bảng tóm tắt từ `benchmark_5horizons_mean_std.csv`, `benchmark_5horizons_wilcoxon_holm.csv`, `m7_plus_summary_12strata.csv`, `wape_mase_summary_3seeds.csv`, `stability_9runs_fold_seed_3seeds.csv`; bỏ nhận xét `3 nhóm` cũ. | `Thanh_Vien_06_LeSyLiem/time_group_analysis/` & `statistical_tests/` | Có bảng chuẩn 5 khoảng rời cho đủ B0, M1-M8, C0-C3, M7+; gửi cho TV04, TV05, TV07. |
| `TV06-D1-02` | Nâng cấp **`Maritime_Logistics_ROI_Model_3Seeds.xlsx`** (`build_roi_model.py`, `Huong_Dan_Doc_Mo_Hinh_ROI.md`): tách nhóm `24-72h` thành **`H2a (24,48]h`** và **`H2b (48,72]h`**, bổ sung **`H4_GT_168h`**, và tích hợp chỉ số kinh tế **`Exp_Berth_Cost_USD`** từ **`M7+ E4_Asym_Norm_0.030_0.070`** (`18,587 USD` tại `H1`, `37,296 USD` tại `H2a`, `55,005 USD` tại `H2b`, `90,944 USD` tại `H3`, so với `E0_M7_Adaptive`). | `Thanh_Vien_06_LeSyLiem/roi_model/` -> đồng bộ sang `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx` & `06_Results/` | 100% công thức Excel tham chiếu động đúng 5 khoảng rời + M7+; không còn chữ `3 nhóm` cũ. |
| `TV06-D1-03` | Bổ sung **`49` dòng `M7+ Safe Conformal`** (`7` biến thể `E0_M7_Global`, `E0_M7_Adaptive`, `E1`, `E3`, `E4_CQR`, `E4_Norm`, `E5_ACI` × `7` mô hình) vào **`DS317_R11_Nhom03_HoSoNopDoAn/06_Results/experiment_log.csv`** (từ `303` -> `352` dòng). | `DS317_R11_Nhom03_HoSoNopDoAn/06_Results/experiment_log.csv` | Có đủ 352 dòng log từ Baseline thô đến M7+ 3-Seed, không lỗi schema. |
| `TV06-D1-04` | Đồng bộ ngược **`BT1/Bước 3`** (cập nhật `96,998,859 PREP_27`, `102,050` chuyến, `11,632` tàu, 5 khoảng rời, bỏ `+-14.09h`) và toàn bộ **3 tệp `BT4`**: (1) `Liệt kê độ đo...docx/.pdf` (bổ sung `WAPE`, `MASE`, `AsymCost`, `Underprediction_pct`, `Within_3h`, `PICP_90`, `MPIW`, `Winkler_90`, `Exp_Berth_Cost_USD` & Ngưỡng chấp nhận mới); (2) `Kịch bản thực nghiệm.docx` (viết lại theo Engine v2.1 3-Seed, `80/10/10`, 7 mô hình, 5 khoảng rời, M8, M7+); (3) `Kế hoạch giám sát...docx` (xóa typo `Engine v2.1 (3 seeds).1`, xóa 5 link rác MathJax, thêm bảng Chỉ số-Ngưỡng-Tần suất & 3 cơ chế Retrain); khai báo AI phần `3.6` gửi TV05. | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_.../Bước 3...docx` & `BT4_Cong_Nghe_Khai_Pha_Du_Lieu/` | Sạch typo & link rác; đủ độ đo, ngưỡng chấp nhận, kịch bản 3-Seed & kế hoạch giám sát; xuất `.pdf`. |

#### Đợt 2 - Viết Ch.2 (Toán học), Ch.4, Ch.5 (M7/M7+, C0-C3, Ổn định, Wilcoxon, ROI) & Input Slide (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV06-D2-01` | Cập nhật `Chuong_02_Co_So_Toan_Hoc_M6_M7.md` (bổ sung cơ sở lý thuyết 7 mô hình từ `Khung 5 tiêu chí...md`, `M7+`, `WAPE/MASE`, `Wilcoxon Holm`). | `Thanh_Vien_06_LeSyLiem/report_drafts/Chuong_02_Co_So_Toan_Hoc_M6_M7.md` & `.docx` | Gửi **TV05** ghép vào Chương 2. |
| `TV06-D2-02` | Viết đầy đủ **Chương 4 (Phương pháp đề xuất)** chuẩn PDF: Kiến trúc 7 thành phần + Delta/Lakehouse, Mô tả 7 mô hình + siêu tham số tinh chỉnh (`parameters_summary_3seeds.csv`), Kịch bản chia tập `80/10/10`, Độ đo & Ngưỡng chấp nhận theo **5 khoảng rời**. | `Thanh_Vien_06_LeSyLiem/report_drafts/Chuong_04_Phuong_Phap_De_Xuat.md` & `.docx` | Gửi **TV05** ghép Chương 4. |
| `TV06-D2-03` | Cập nhật `Chuong_05_M7_3Nhom_KiemDinh_ROI.md` thành **Chương 5 (M7 & M7+ 12 strata, Kết hợp C0-C3, Độ ổn định 9 lượt `stability_9runs`, Bảng 5 khoảng rời, `WAPE/MASE`, Wilcoxon 35 cặp & M7+ 663/735, ROI 5 khoảng rời, Đối chiếu Ngưỡng chấp nhận)**. | `Thanh_Vien_06_LeSyLiem/report_drafts/Chuong_05_M7_C0C3_5Khoang_KiemDinh_ROI.md` & `.docx` | Gửi **TV05** ghép Chương 5. |
| `TV06-D2-04` | Soạn văn bản + bảng số liệu đầu vào **Phần 6 (Kết quả thực nghiệm & Kiểm định 5 khoảng rời) & Phần 8 (ROI cảng biển & M7+)** cho Slide. | `Thanh_Vien_06_LeSyLiem/Noi_Dung_Slide_Phan_6_va_8.md` | Gửi **TV07** dựng Slide Phần 6 & 8. |

---

### 3.6. Thành viên 07: Trần Hồng Lĩnh (MSSV: `24520970`) - Case Study 5 Khoảng rời, M6, Đồng bộ Slides Lab 3, Chủ trì Slide 10 Phần & Video Thuyết trình

#### Đợt 1 - Nâng cấp Case Study & M6 sang 5 khoảng rời, Đồng bộ BT3 Slides (Deadline: 23:59 ngày 13/12/2026)
| Mã | Đầu việc cụ thể | Tệp nguồn / Tệp đích | Tiêu chí hoàn thành (DoD) |
| :-: | :--- | :--- | :--- |
| `TV07-D1-01` | Nâng cấp **`Bao_Cao_Phan_Tich_Loi_Case_Study.docx`**: tách bảng Fold 3 Q4 từ 4 tầng cũ (`H2_24_72h`) sang **5 khoảng rời (`H1_LE_24h`, `H2a_24_48h`, `H2b_48_72h`, `H3_72_168h`, `H4_GT_168h`)**; bổ sung phần **diễn giải cơ chế sai số vật lý & hàng hải chi tiết** cho từng nhóm trong 20 case (`error_analysis_case_studies_3seeds_fold3.csv`); sửa `"ẩn danh"` -> `"bút danh hóa"`. | `Thanh_Vien_07_TranHongLinh/Bao_Cao_Phan_Tich_Loi_Case_Study.docx` | Bảng đủ 5 khoảng rời khớp `benchmark_5horizons`, đủ phân tích nguyên nhân cho 20 case, 0 dấu `–`/`—`. |
| `TV07-D1-02` | Cập nhật **`M6_bao_cao.docx`** & **`03_Bao_Cao_.../Bao_cao_Thuc_nghiem_Module_M6.docx`**: bổ sung bảng kết quả M6 phân rã theo **5 khoảng rời** và **Wilcoxon Holm (`m6_asymloss_v3_a2.5` vs `V0c`)**; khai báo AI phần `3.7` gửi TV05. | `Thanh_Vien_07_TranHongLinh/M6_bao_cao.docx` & `03_Bao_Cao_.../Bao_cao_Thuc_nghiem_Module_M6.docx` | Khớp 100% số liệu `benchmark_5horizons_mean_std.csv` & `wilcoxon_summary`. |
| `TV07-D1-03` | Đồng bộ ngược **`BT3/Lab3_DS317.R11_Nhom03_Slides.pdf`** (bổ sung cả bản gốc `.pptx`), **`Kịch bản thuyết trình 15 phút.docx/.pdf`** & đóng gói **`Lab3_DS317.R11_Nhom03.zip`** (đủ 5 tệp chuẩn Mục 7 PDF Thực hành sau khi TV03/TV05 chốt xong `ThuyetMinh`, `DataInventory`, `Code`, `PhanCong`). | `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT3_Thuyet_Minh_De_Tai/` | Slides & kịch bản Lab 3 khớp số liệu mới; tệp ZIP Lab 3 đủ 5 sản phẩm đúng quy cách đặt tên. |

#### Đợt 2 - Viết Chương 5 (B0, M6, Case Study), Chủ trì Bộ Slide 10 Phần & Video Thuyết trình (Deadline: 23:59 ngày 15/12/2026)
| Mã | Đầu việc cụ thể | Tệp đích | Bàn giao tiếp theo |
| :-: | :--- | :--- | :--- |
| `TV07-D2-01` | Xuất bản thảo **Chương 5 (phần Baseline B0, Module M6 Asymmetric Loss & Phân tích lỗi Case Study 5 khoảng rời)** chuẩn văn phong học thuật. | `Thanh_Vien_07_TranHongLinh/Chuong_05_B0_M6_CaseStudy.md` & `.docx` | Gửi **TV05** ghép vào Chương 5. |
| `TV07-D2-02` | **Chủ trì thiết kế trọn bộ Slide Bảo vệ Cuối kỳ 10 phần** đúng bố cục `DS317_Huong_dan_DO_AN_MON_HOC.pdf` (1. Bìa; 2. Bối cảnh 2 slides; 3. Bài toán & Mục tiêu 1-2 slides; 4. Dữ liệu 2-3 slides; 5. Phương pháp 2-3 slides; 6. Kết quả 5 khoảng rời & M7+ 3-4 slides; 7. Giá trị nghiệp vụ/ROI & Triển khai 2 slides; 8. Demo chương trình 1 slide + ảnh/clip; 9. Kết luận & Hạn chế 1-2 slides; 10. Phân công nhóm 1 slide), nhận input từ TV02..TV06, xuất cả `.pptx` & `.pdf`. | `DS317_R11_Nhom03_HoSoNopDoAn/02_Slides/DS317_R11_Nhom03_Slides.pptx` & `.pdf` | Báo cáo **TV01** duyệt học thuật & nghiệm thu cổng 15/12. |
| `TV07-D2-03` | Điều phối phân đoạn thuyết trình cho **đủ 7 thành viên** (mỗi người ~2 phút, tất cả đều tham gia theo Mục 6.2 PDF), chuẩn bị danh mục Q&A phản biện và ghép hoàn chỉnh **Video thuyết trình có đủ thành viên** theo yêu cầu `DS317_Yeu_cau_noi_dung_do_an.pdf`. | `DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/` (hoặc link Drive ghi rõ trong `07_Demo/README.md` nếu file lớn) | Báo cáo **TV01** nghiệm thu cổng 15/12. |

---

## 4. Quy Trình Tự Rà Soát & Cổng Kiểm Duyệt Của Võ Đình Kiên (`TV01`)

Mỗi thành viên **bắt buộc** tự đọc lại toàn bộ sản phẩm của mình và kiểm tra đủ **10 tiêu chí sau** trước khi nhắn báo cáo hoàn thành cho **Võ Đình Kiên (`TV01`)** vào 2 mốc **13/12** và **15/12**:

1. **Đúng nguồn chân lý số liệu:** Mọi con số đều khớp với [Báo cáo kiểm toán - Mục 5 (Single Source of Truth)](B%C3%A1o%20c%C3%A1o%20ki%E1%BB%83m%20to%C3%A1n%20s%E1%BB%91%20li%E1%BB%87u%20thi%E1%BA%BFu%20v%C3%A0%20b%E1%BA%A5t%20%C4%91%E1%BB%93ng%20b%E1%BB%99.md#5-b%E1%BA%A3ng-ngu%E1%BB%93n-ch%C3%A2n-l%C3%BD-duy-nh%E1%BA%A5t-single-source-of-truth-cho-%C4%91%E1%BB%A3t-%C4%91%E1%BB%93ng-b%E1%BB%99) và ghi rõ phạm vi bảng (`09_/10_` vs `benchmark_5horizons`).
2. **Thống nhất 5 khoảng rời:** Không còn sót bảng/biểu đồ/mô tả `24-72h` hay `3 nhóm` cũ ở Báo cáo, Slide, Demo, ROI, Case Study, BTVN; đủ `H1 [0,24]h`, `H2a (24,48]h`, `H2b (48,72]h`, `H3 (72,168]h`, `H4 >168h`.
3. **Sạch lỗi PII & đúng thuật ngữ pháp lý:** Không lộ `mmsi`, `vessel_name`, `imo`, `call_sign` hay tiền tố MMSI trong `trip_id`; dùng nhất quán **`bút danh hóa`** thay cho `"ẩn danh hóa"`; Demo App ghi chú rõ `Self_Reported_Offset_h` là mô phỏng.
4. **Đúng hành chính & tổng đóng góp:** Đúng tên Khoa `KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN`, đúng mã lớp `DS317.R11` (không sót `DS317.P11`), tổng tỷ lệ đóng góp 7 thành viên bằng **`100.00%`**.
5. **Sạch lỗi typo & liên kết:** Không còn chuỗi `Engine v2.1 (3 seeds).1`, không còn tên `"Mã Gia Kiệt"`, không còn link rác `mathjax-viewer`, không còn đường dẫn `02_Runner...`/`07_...`/`08_...` cũ hoặc broken link.
6. **Chuẩn dấu gạch ngang Word:** Toàn bộ file `.docx` (và file `.md` dùng để chuyển sang Word) dùng 100% dấu `-` ASCII (`0x2D`), **0 ký tự `–` hoặc `—`**.
7. **Đúng khung 7 Chương PDF:** Đánh số chương và nội dung khớp `DS317_Huong_dan_DO_AN_MON_HOC.pdf`, không ghép nhầm SOTA vào Ch.1 hay Khai báo AI vào nội dung chính Ch.7.
8. **Đủ bộ sản phẩm kép & tái lập:** Báo cáo đủ `.docx` + `.pdf` (`30-50` trang nội dung), Slides đủ `.pptx` + `.pdf`, Demo chạy mượt `<= 3` phút trên dữ liệu mẫu mới, `experiment_log.csv` đủ `352` dòng.
9. **Trung thực AI & Trích dẫn:** Đủ 7/7 thành viên trong `Ban_Khai_Bao_Su_Dung_AI.docx`, khớp với `08_QuanLyNhom/README.md`; `>= 10` tài liệu tham khảo IEEE có thật.
10. **Tự đọc kiểm tra câu chữ:** Chính thành viên phụ trách đã đọc soát lại từ đầu đến cuối, hiểu rõ mọi số liệu và công thức trong phần mình nộp để sẵn sàng trả lời phản biện hội đồng.

### Mẫu báo cáo hoàn thành gửi Võ Đình Kiên (tại cổng 13/12 và 15/12)
```text
[BÁO CÁO MỐC <13/12 hoặc 15/12>] - TV<02..07> <Họ và Tên>
1. Danh sách tệp đã hoàn thành (kèm đường dẫn trong repo): ...
2. Số liệu đã đối chiếu khớp Single Source of Truth (ghi rõ bảng CSV/mục): ...
3. Đã tự rà soát đủ 10/10 tiêu chí Checklist (0 dấu –/—, 0 typo, 0 lộ MMSI, đúng 5 khoảng rời): [Xác nhận]
4. Điểm vướng mắc hoặc cần thành viên kế tiếp tiếp nhận (nếu có): ...
```
