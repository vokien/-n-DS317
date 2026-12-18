# Bản khai báo sử dụng công cụ trí tuệ nhân tạo

**Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (NOAA AIS 2025)
**Nhóm:** Nhóm 03, lớp DS317.R11 - Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
**Ngày lập:** 30/11/2026 | **Người soạn mẫu:** Nguyễn Hữu Bảo Lộc

## 1. Căn cứ

- **Thông tư 49/2026/TT-BGDĐT** (hiệu lực 15/8/2026), Điều 10:
  - khoản 1: trí tuệ nhân tạo "chỉ là công cụ hỗ trợ, không thay thế trách nhiệm học thuật của người học";
  - khoản 3 điểm b: người học phải công bố việc sử dụng công nghệ, AI theo quy định và chịu trách nhiệm về sản phẩm học tập;
  - khoản 2 điểm đ: không công bố hoặc công bố không đầy đủ việc sử dụng AI khi có yêu cầu là hành vi vi phạm.
- **Luật Trí tuệ nhân tạo số 134/2025/QH15**, Điều 6 khoản 3: ứng dụng AI trong nghiên cứu khoa học phải bảo đảm đạo đức nghiên cứu, liêm chính khoa học, phòng ngừa gian lận và đạo văn.
- **Quyết định 851/QĐ-ĐHCNTT** ngày 14/8/2024 của UIT về liêm chính học thuật.
- Nhóm chưa tìm thấy quy định riêng của UIT hoặc ĐHQG-HCM về sử dụng AI tạo sinh. Nếu có, bản khai báo này sẽ được điều chỉnh theo mẫu của Trường.

## 2. Cam kết chung của nhóm

1. Mọi **số liệu thực nghiệm** trong báo cáo, slide và demo đều được tạo bằng mã chạy trên dữ liệu thật (Kaggle). Không có số liệu nào do công cụ AI "viết ra" mà không có tệp kết quả gốc đối chứng.
2. Mọi **trích dẫn** đều được đối chiếu với nguồn gốc (DOI, trang nhà xuất bản, Công báo). Công cụ AI không được dùng làm nguồn trích dẫn.
3. Nội dung do AI hỗ trợ soạn thảo đều được thành viên phụ trách **đọc lại, sửa và chịu trách nhiệm** như nội dung tự viết.
4. Nhóm không dùng AI để làm thay phần đánh giá của giảng viên, không nhập dữ liệu cá nhân hay thông tin bí mật vào công cụ AI.
5. Khóa truy cập (API key, token Kaggle) không được đưa vào lời nhắc (prompt) hay tệp gửi cho công cụ AI.

## 3. Khai báo của từng thành viên

Hướng dẫn khai: mỗi thành viên liệt kê **mọi** công cụ AI đã dùng cho đồ án (kể cả công cụ dịch, kiểm tra chính tả có AI, trợ lý lập trình). "Mức độ" chọn một trong ba:
- **Hỗ trợ nhẹ:** sửa chính tả, gợi ý cú pháp, dịch thuật ngữ;
- **Hỗ trợ đáng kể:** AI tạo bản nháp văn bản hoặc mã, thành viên chỉnh sửa;
- **Chủ yếu do AI tạo:** thành viên chủ yếu rà soát và kiểm chứng.

### 3.1. Nguyễn Hữu Bảo Lộc (24520983)

**Công cụ:** Claude (Anthropic), dùng qua Claude Code (tiện ích VS Code), có khả năng đọc tệp, chạy mã và tra cứu web.

| Sản phẩm | Mục đích dùng AI | Mức độ | Cách kiểm chứng |
|---|---|---|---|
| Bản thảo Chương 1 mục 1.4 (Tổng quan nghiên cứu) | Soạn văn bản từ bảng Related Work 6 bài báo đã có | Hỗ trợ đáng kể | Mọi nhận định lấy từ bảng `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx` (có số trang PDF); người khai đọc lại toàn bộ |
| Bản thảo Chương 5 phần M5 | Soạn văn bản; viết script sinh bảng từ CSV Engine v2 | Hỗ trợ đáng kể | Bảng sinh tự động bằng `scripts/m5_tables.py` từ tệp kết quả gốc; số liệu khớp `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` |
| `references.bib` | Kiểm tra và bổ sung thông tin thư mục | Hỗ trợ đáng kể | Từng mục đối chiếu Crossref, trang nhà xuất bản; nhật ký `references_verification_log.md` |
| Tài liệu pháp lý và đạo đức AI | Tra cứu văn bản pháp luật; soạn bản thảo | Hỗ trợ đáng kể | Số hiệu, điều, khoản đối chiếu Công báo hoặc chinhphu.vn; mục chưa xác minh được ghi rõ (`nghien_cuu_phap_ly_nguon.md`) |
| Nội dung Slide phần 2 và 10; biểu đồ điểm độ sâu | Soạn nội dung và lời nói; viết mã vẽ biểu đồ | Hỗ trợ đáng kể | Số liệu biểu đồ lấy từ sheet "4. Thống kê độ sâu" |
| Báo cáo Kịch bản 4 (thời tiết RTMA, bản Word) và Đề xuất nâng cao ML/DL | Soạn văn bản, viết script dựng tệp Word | Hỗ trợ đáng kể | Sử dụng các văn bản của nhóm để thực hiện kịch bản |
| Notebook M5 trên Kaggle (Engine v1, 24/11/2026) và các kernel KB4 | Fix bug | Hỗ trợ đáng kể | code gốc lấy từ kaggle của nhóm |

**Không dùng AI để:** tạo hoặc sửa số liệu kết quả thực nghiệm; chọn cấu hình mô hình dựa trên kết quả Q4.

### 3.2. Võ Đình Kiên (24520893)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Script hỗ trợ pipeline và tổng hợp thực nghiệm | Google Antigravity | Viết bản nháp script xử lý tệp, tổng hợp kết quả và tạo bảng. | Hỗ trợ đáng kể | Đọc lại mã, chạy thử trên đầu ra thực nghiệm và đối chiếu kết quả với CSV gốc. |
| Bản thảo phần thực nghiệm M4 RTMA và nội dung tổng hợp báo cáo | Google Antigravity | Gợi ý dàn ý, cách trình bày phương pháp, kết quả và nhận xét. | Hỗ trợ đáng kể | Đối chiếu với notebook, đầu ra thực nghiệm và tài liệu nhóm trước khi chốt nội dung. |
| Rà soát số liệu trong báo cáo, slide và demo | Google Antigravity | Tìm số liệu, độ đo và cách chia khoảng ETA không nhất quán giữa các tệp. | Hỗ trợ đáng kể | Truy lại notebook và CSV gốc, kiểm tra đơn vị, tập đánh giá và cách gộp seed trước khi sửa. |
| Checklist điều phối và nghiệm thu hồ sơ | Google Antigravity | Gợi ý đầu việc, thứ tự rà soát và các mục kiểm tra khi tổng hợp hồ sơ. | Hỗ trợ đáng kể | Đối chiếu tài liệu phân công và sản phẩm thực tế. Nhóm trưởng tự quyết định nội dung nghiệm thu. |

### 3.3. Đỗ Văn Lộc (24520977)

**Công cụ:** Google Antigravity (IDE agentic sử dụng mô hình Gemini, hỗ trợ đọc tệp cục bộ, chỉnh sửa mã nguồn, soạn thảo tài liệu và chạy kiểm thử) và ChatGPT / công cụ hỗ trợ dịch thuật - chính tả (nếu có).

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Web Demo Streamlit (app.py, config.yaml, components/*, Mo_Web_Demo.bat) | Google Antigravity (Gemini) | Hỗ trợ thiết kế lại giao diện 2 tab (Điều độ Cầu Bến & Thống kê Đội tàu), nâng cấp bản đồ tự động zoom theo cụm cảng, chuẩn hóa 5 khoảng thời gian rời (< 24h, 24-48h, 48-72h, 3-7 ngày, > 7 ngày), tích hợp mô hình C3_Full_Log1p - XGBoost và hỗ trợ Trip_Hash_ID từ demo_sample_3000 mới | Hỗ trợ đáng kể | Người khai đọc và rà soát toàn bộ mã nguồn Python, đối chiếu thông số mô hình với báo cáo Engine v2 (3-Seed), chạy kiểm thử py_compile và streamlit.testing.v1.AppTest (0 exception) cũng như chạy thực tế bằng streamlit run app.py |
| Sơ đồ Use Case & Luồng người dùng (Demo_User_Flow.drawio) + Đặc tả Use Case (Dac_Ta_Use_Case_Web_Demo.md/.docx) | Google Antigravity (Gemini) | Hỗ trợ phác thảo sơ đồ UML Use Case & User Flow định dạng XML .drawio, chuẩn hóa bảng đặc tả 5 Use Case theo mẫu 13 trường và xuất tệp .docx | Hỗ trợ đáng kể | Kiểm tra cấu trúc XML hợp lệ, mở trực tiếp trên draw.io / Microsoft Word và đối chiếu 1-1 từng luồng chính/ngoại lệ với giao diện thật của app.py |
| Thực thi 7 notebook xuất model & dự đoán 3-Seed trên Kaggle (CPU06..10, GPU03..04) | Google Antigravity (Gemini) | Hỗ trợ khởi tạo tệp kernel-metadata.json và chạy lệnh Kaggle CLI đẩy các notebook có sẵn của nhóm lên Kaggle | Hỗ trợ nhẹ | Toàn bộ mã nguồn notebook giữ nguyên theo kịch bản nhóm và thực thi 100% trên máy chủ Kaggle (COMPLETE); đối chiếu trạng thái từng kernel qua Kaggle CLI |
| Đề xuất đồng bộ bối cảnh BT1 - Bước 2 (suadoi_boi_canh_nhu_cau_doanh_nghiep_Loc.md) | Google Antigravity (Gemini) | Hỗ trợ rà soát 4 vị trí sai lệch đơn giá cũ và soạn văn bản đề xuất đồng bộ sang đơn giá chuẩn ILWU (56.85 USD/giờ/người, tổ 12 người = 682.20 USD/giờ) và phí lưu tàu (15,800 - 90,500 USD/ngày) | Hỗ trợ đáng kể | Đối chiếu từng con số trực tiếp với Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md và Huong_Dan_Doc_Mo_Hinh_ROI.md (Maritime_Logistics_ROI_Model_3Seeds.xlsx) |

**Không dùng AI để:** tự ý bịa hoặc sửa số liệu kết quả thực nghiệm; thay đổi trọng số mô hình đã huấn luyện từ Kaggle; hay gửi token xác thực (Kaggle/GitHub) và dữ liệu gốc nhạy cảm ra ngoài phạm vi cho phép.

### 3.4. Quách Tuấn Kiệt (24520911)

**Công cụ:** Google Antigravity (IDE agentic sử dụng mô hình Gemini, hỗ trợ đọc tệp cục bộ, chỉnh sửa mã nguồn, soạn thảo tài liệu và kiểm thử dữ liệu) và các công cụ hỗ trợ rà soát ngữ pháp - trình bày văn bản (nếu có).

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Bộ dữ liệu mẫu Demo (demo_sample_3000.csv, .parquet, _audit.json), notebook trích xuất (DS317_Trich_Xuat_Data_Demo_39_Cols.ipynb) & bút danh hóa dữ liệu mẫu BT5 (ais_sample_clustering_outlier.parquet, DS317_BT5_Chay_Thuc_Nghiem_Va_Xuat_So_Lieu.py) | Google Antigravity (Gemini) | Hỗ trợ tái cấu trúc notebook trích xuất phân tầng đều 5 khoảng thời gian rời (H1_LE_24h..H4_GT_168h, 600 dòng/nhóm), thiết lập băm định danh Vessel_Hash_ID / Trip_Hash_ID và rà soát loại bỏ hoàn toàn các cột định danh gốc (mmsi, trip_id, vessel_name, imo, call_sign) | Hỗ trợ đáng kể | Thực thi trực tiếp notebook trên Kaggle với Q4 và RTMA test.parquet, kiểm tra schema đầu ra bằng Python (has_raw_mmsi = false, has_raw_trip_id = false), đối chiếu dung lượng và mã băm SHA-256 trong demo_sample_3000_audit.json |
| Đồng bộ Kiểm kê Tài sản Dữ liệu & Từ điển (BT1/Bước 1 - Rà soát tài sản dữ liệu.xlsx, BT3/Lab3_...DataInventory.xlsx, 08_QuanLyNhom/Lab3_...DataInventory.xlsx, Lab3_...Code.ipynb) | Google Antigravity (Gemini) | Hỗ trợ rà soát phát hiện số liệu cũ (80,660, 80,782, 14.03 GB), bổ sung cột Time of Availability (as-of) chống rò rỉ cho 27 + 12 thuộc tính RTMA và chuẩn hóa ký tự dấu - ASCII | Hỗ trợ đáng kể | Mở kiểm tra trực tiếp cả 3 sheet trong các tệp .xlsx, chạy script quét chuỗi số cũ và đối chiếu từng con số quy mô (320,776,922 -> 208,622,888 RAW_18 -> 96,998,859 PREP_27) với Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md |
| Báo cáo Đo lường Chất lượng Dữ liệu BT2 (BT - Đo lường và giám sát độ đo chất lượng dữ liệu.docx/.pdf) | Google Antigravity (Gemini) | Hỗ trợ trình bày bảng đối chiếu 6 chiều DAMA Trước/Sau (RAW_18 -> PREP_27), phân rã theo quý Q1-Q4, bổ sung phân tích chỉ số AccTEMPO (V0..V3), chẩn đoán chế độ lỗi F1-F4 và chèn biểu đồ fig7, fig8 | Hỗ trợ đáng kể | Đối chiếu từng chữ số thập phân với dama_comparison_raw_vs_prep27.csv, dama_quarterly_before_after_summary.csv và acctempo_diagnostic_summary.csv; kiểm tra bố cục và xuất tệp .pdf |
| Phân tích Module M3 (Chuong_05_Phan_Module_M3_Feature_Engineering.md/.docx) & rà soát Bao_cao_Thuc_nghiem_Module_M3_Ablation_Study.docx | Google Antigravity (Gemini) | Hỗ trợ tổng hợp bảng kết quả M3 (EXP1..EXP6) theo 3 tầng tổng và phân rã 5 khoảng rời (H1..H4), rà soát sửa số lượng đặc trưng (EXP4=23, EXP5=22, EXP6=40) và chuẩn hóa tên thành viên | Hỗ trợ đáng kể | Đối chiếu trực tiếp từng giá trị MAE, RMSE, R2 và số lượng biến với m3_v2_master_summary_mean_std.csv và benchmark_5horizons_mean_std.csv |
| Cập nhật tài liệu liên kết Kho Dữ liệu Lớn & Hồ sơ (README.md, DS317_R11_Nhom03_HoSoNopDoAn/README.md, 04_Data/README.md) | Google Antigravity (Gemini) | Hỗ trợ biên tập mục TV03-D1-06 gắn liên kết Kaggle Datasets (RAW_18, PREP_27, RTMA 2025), đồng bộ bảng thông số demo_sample_3000 mới tại Mục 1 của 04_Data/README.md và thao tác Git (branch/commit/push) | Hỗ trợ đáng kể | Kiểm tra liên kết Kaggle Datasets thực tế, đối chiếu thông số trong 04_Data/README.md với demo_sample_3000_audit.json và kiểm tra git status / git diff trước khi xác nhận đẩy lên nhánh feature/quachtuankiet |
| Chuẩn bị Đợt 2 - Chương 3 DAMA (Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md/.docx), Slide Phần 3 & Kiểm thử tái lập mã nguồn (Kiem_Tra_Tai_Lap_Code.md) | Google Antigravity (Gemini) | Hỗ trợ soạn thảo nội dung Chương 3 (Dữ liệu, Từ điển, DAMA 6 chiều, AccTEMPO, Data Drift PSI/JSD), dàn ý Slide Phần 3 và rà soát quy trình cài đặt môi trường từ requirements.txt | Hỗ trợ đáng kể | Người khai tự rà soát toàn bộ thuật ngữ (bút danh hóa), đối chiếu 100% số liệu với Nguồn Chân Lý Mục 5 và tự chạy kiểm thử sạch trên môi trường mục tiêu trước ngày 15/12 |

**Không dùng AI để:** tự ý bịa đặt hoặc chỉnh sửa sai lệch số liệu thực nghiệm từ các tệp CSV gốc; đưa dữ liệu định danh tàu thật (mmsi, vessel_name, imo, call_sign) hoặc khóa bí mật lên kho lưu trữ công khai; hay tự động commit/push mã nguồn lên GitHub khi chưa có sự kiểm tra và xác nhận của người khai.

### 3.5. Huỳnh Chí Kiên (24520880)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| EDA và biểu đồ thực nghiệm | ChatGPT (OpenAI Codex) | Soạn notebook, vẽ hình và dự thảo nhận xét. | Chủ yếu do AI tạo | Chạy Kaggle, đối chiếu số dòng PREP_27 và MAE với benchmark. |
| Kiến trúc và Star Schema | ChatGPT (OpenAI Codex) | Tạo XML Draw.io, hình PNG và PDF. | Chủ yếu do AI tạo | Đối chiếu đặc tả TV01 và kiểm tra ảnh xuất. |
| BT5 và mục 3.5 | ChatGPT (OpenAI Codex) | Cập nhật bảng, diễn giải M8 và soạn khai báo AI. | Chủ yếu do AI tạo | Đối chiếu CSV gốc, tách lượt giảm MAE và lượt đạt ý nghĩa. |

### 3.6. Lê Sỹ Liêm (24520951)

**Công cụ:** Antigravity (Gemini - Google), dùng để hỗ trợ viết script Python tổng hợp CSV/Excel/DOCX, rà soát nhất quán số liệu và soạn nháp văn bản kỹ thuật.

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Bảng phân tích 5 khoảng rời, M7+ & kiểm định Wilcoxon-Holm (export_5horizons_tables.py & tài liệu phân tích) | Antigravity (Gemini) | Viết script tổng hợp từ CSV nguồn và soạn nháp phân tích tiếng Việt | Hỗ trợ đáng kể | Đối chiếu từng con số trực tiếp với benchmark_5horizons_mean_std.csv, m7_plus_summary_12strata.csv và Báo cáo kiểm toán Mục 5. |
| Cập nhật 49 dòng M7+ vào experiment_log.csv (303 -> 352 dòng) | Antigravity (Gemini) | Viết script ánh xạ 21 cột và kiểm tra trùng khớp SHA-256 | Hỗ trợ đáng kể | Kiểm tra bằng pandas xác nhận đủ 352 dòng dữ liệu và khớp chính xác với m7_plus_summary_12strata.csv. |
| Mô hình tài chính ROI 5 khoảng rời & M7+ (build_roi_model.py, Maritime_Logistics_ROI_Model_3Seeds.xlsx, hướng dẫn) | Antigravity (Gemini) | Viết script openpyxl dựng 5 sheet công thức Excel động và hướng dẫn đọc | Hỗ trợ đáng kể | Tính toán kiểm chứng toàn bộ công thức qua Excel COM (0 lỗi công thức) và kiểm tra đổi kịch bản tại ô B4. |
| Đồng bộ ngược BT1/Bước 3 & 3 tệp BT4 (.docx và .pdf) | Antigravity (Gemini) | Rà soát lỗi cũ, soạn thảo chuẩn hóa theo Engine v2.1 và xuất bản định dạng Word | Hỗ trợ đáng kể | Chạy kiểm toán tự động (0 typo, 0 liên kết rác ngoài, 0 dấu gạch dài) và tự đọc kiểm tra lại toàn bộ tài liệu. |
| Bản thảo Chương 2 (Toán học), Chương 4, Chương 5 & nội dung Slide Phần 6, 8 | Antigravity (Gemini) | Hỗ trợ cấu trúc hóa, diễn giải thuật ngữ và rà soát tính nhất quán số liệu | Hỗ trợ đáng kể | Tự đọc soát câu chữ từ đầu đến cuối và kiểm khớp 100% với tệp CSV 3-Seed nguồn trước khi bàn giao TV05 và TV07. |

**Không dùng AI để:** Tạo giả, ước lượng hoặc sửa đổi số liệu thực nghiệm; 100% kết quả thực nghiệm và kiểm định thống kê được tính trực tiếp từ tệp CSV Engine v2.1 trên Kaggle; không đưa dữ liệu định danh MMSI thô hay API key vào công cụ AI.

### 3.7. Trần Hồng Lĩnh (24520970)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Nghiên cứu hàm mất mát M6 (cai-tien-loss-m6-317.ipynb, CPU11-CPU15, GPU05-GPU06) | Gemini / ChatGPT, Antigravity IDE | Hỗ trợ viết khung vòng lặp huấn luyện tùy biến Custom Objective (LightGBM/XGBoost/CatBoost Expectile) và kiểm tra lỗi early stopping. | Hỗ trợ đáng kể | Tất cả 378 lượt M6 Engine v2.1 (3 Seeds x 3 Folds x 7 Mô hình x 6 mức alpha) được chạy thực tế trên Kaggle; kết quả đối chứng trực tiếp từ benchmark_5horizons_mean_std.csv và parity_audit. |
| Baseline B0 & Đánh giá tập thô 18 cột (DS317_04, Lab3_Code.ipynb) | ChatGPT / Gemini | Hỗ trợ tối ưu quản lý RAM/PyArrow khi đọc Parquet lớn và xuất bảng đối chuẩn 3 phiên bản dữ liệu. | Hỗ trợ nhẹ | Số liệu đối chuẩn RAW_18, BASE_22, PREP_27 được trích từ file output chạy thực tế trên Kaggle Kernel, không chỉnh sửa thủ công. |
| Báo cáo M6_bao_cao.docx & Bao_cao_Thuc_nghiem_Module_M6.docx | Antigravity AI | Hỗ trợ trích xuất bảng 5 khoảng rời và kiểm định Wilcoxon Holm từ các tệp CSV tổng hợp, biên tập văn bản Word chuẩn định dạng. | Hỗ trợ đáng kể | 100% số liệu trong bảng được script Python đọc tự động từ benchmark_5horizons_mean_std.csv, benchmark_5horizons_wilcoxon_holm.csv, wilcoxon_summary_9runs_35variants.csv và shap_3m/. |
| Bao_Cao_Phan_Tich_Loi_Case_Study.docx (Fold 3 - 20 Case Studies) | Antigravity AI | Hỗ trợ cấu trúc báo cáo 5 khoảng rời, bút danh hóa Trip_Hash_ID bằng SHA-256 và diễn giải cơ chế sai số hàng hải cho 20 ca. | Hỗ trợ đáng kể | Đối chiếu từng số liệu Dist, SOG, y_true, CI 90% với error_analysis_case_studies_3seeds_fold3.csv và benchmark_5horizons_all_runs.csv; kiểm tra 0 lộ MMSI gốc. |
| Kịch bản thuyết trình 15 phút & Đồng bộ BT3 Slides (PPTX/PDF) | Gemini, Antigravity AI | Hỗ trợ đồng bộ số liệu Single Source of Truth từ Thuyết minh sang kịch bản 15 phút, bố cục slide trình bày và chuẩn hóa dấu gạch ngang ASCII. | Hỗ trợ đáng kể | Thành viên trực tiếp rà soát toàn bộ lời thoại, kiểm tra khớp 100% với Báo cáo kiểm toán số liệu và cấu trúc 10 phần bảo vệ. |

**Không dùng AI để:** tự tạo, nội suy hoặc chỉnh sửa bất kỳ số liệu thực nghiệm nào; không đưa mã định danh tàu gốc (MMSI), API key hay token Kaggle vào lời nhắc (prompt).

## 4. Tổng hợp của nhóm

| Công cụ AI | Số thành viên dùng | Hạng mục chính | Mức độ cao nhất |
|---|:-:|---|---|
| Google Antigravity / Gemini (Google) | 5 (Võ Đình Kiên, Đỗ Văn Lộc, Quách Tuấn Kiệt, Lê Sỹ Liêm, Trần Hồng Lĩnh) | Script tổng hợp CSV/Excel/DOCX và rà soát số liệu; Web Demo và sơ đồ Use Case; dữ liệu mẫu bút danh hóa; khung huấn luyện M6; ROI; soạn nháp báo cáo, chương và slide | Hỗ trợ đáng kể |
| ChatGPT (OpenAI, gồm OpenAI Codex) | 2 (Huỳnh Chí Kiên, Trần Hồng Lĩnh) | Notebook EDA và biểu đồ; sơ đồ kiến trúc, Star Schema; BT5 và diễn giải M8; khung huấn luyện M6; tối ưu đọc Parquet | Chủ yếu do AI tạo |
| Claude (Anthropic), qua Claude Code | 1 (Nguyễn Hữu Bảo Lộc) | Bản thảo Chương 1 mục 1.4 và Chương 5 phần M5; references.bib; tài liệu pháp lý; slide phần 2 và 10; báo cáo Kịch bản 4; sửa lỗi notebook M5 | Hỗ trợ đáng kể |

> **Lưu ý:** README thư mục `08_QuanLyNhom` hiện ghi nhóm dùng "trợ lý AI mã nguồn mở" chỉ để "tối ưu hóa cú pháp mã nguồn và kiểm tra lỗi chính tả". Ít nhất một thành viên đã dùng công cụ không phải mã nguồn mở (Claude) cho việc soạn thảo và viết mã, nên câu này cần sửa theo bảng tổng hợp ở trên.

## 5. Xác nhận

Chúng tôi xác nhận nội dung khai báo trên là trung thực và đầy đủ, và chịu trách nhiệm về toàn bộ sản phẩm đồ án.

| Thành viên | Chữ ký | Ngày |
|---|---|---|
| Võ Đình Kiên (Nhóm trưởng) | | |
| Đỗ Văn Lộc | | |
| Quách Tuấn Kiệt | | |
| Huỳnh Chí Kiên | | |
| Nguyễn Hữu Bảo Lộc | | |
| Lê Sỹ Liêm | | |
| Trần Hồng Lĩnh | | |
