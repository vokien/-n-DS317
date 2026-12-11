# Khai Báo Sử Dụng Công Cụ Trí Tuệ Nhân Tạo - Thành Viên 06 (Mục `3.6`)

- **Họ và tên:** Lê Sỹ Liêm
- **MSSV:** `24520951`
- **Vai trò:** Phụ trách phân tích 5 khoảng rời, kiểm định thống kê Wilcoxon-Holm, mô hình tài chính ROI, đồng bộ `BT1/Bước 3` & `BT4`, cập nhật `experiment_log.csv`, viết Chương 2 (Toán học), Chương 4, Chương 5 (phần M7/M7+, 5 khoảng rời, ổn định, Wilcoxon, ROI).
- **Công cụ AI sử dụng:** **Antigravity (Gemini - Google)** (hỗ trợ lập trình Python, tổng hợp bảng CSV/Excel/DOCX, rà soát nhất quán số liệu và soạn thảo nháp văn bản kỹ thuật).
- **Cam kết liêm chính học thuật:** Không sử dụng AI để tạo giả hoặc chỉnh sửa số liệu thực nghiệm; 100% số liệu, p-value kiểm định, trọng số ROI và bảng kết quả được trích xuất trực tiếp từ các tệp CSV gốc chạy trên Kaggle (Engine v2.1 - 3 Seeds `[42, 100, 999]`) và tự kiểm tra đối chiếu thủ công. Không đưa thông tin cá nhân/nhạy cảm (MMSI thô, API key, token) vào công cụ AI.

## Bảng khai báo chi tiết (khớp mẫu Mục `3.6` trong `Ban_Khai_Bao_Su_Dung_AI.docx`)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
| :--- | :--- | :--- | :--- | :--- |
| Bộ script & bảng tổng hợp 5 khoảng rời + `M7+` + Wilcoxon (`export_5horizons_tables.py`, `Phan_Tich_5_Khoang_Roi...md`, `Tong_Hop_Kiem_Dinh...md`) | Antigravity (Gemini) | Viết script Python lọc/gộp CSV tự động; soạn nháp phần diễn giải số liệu tiếng Việt | Hỗ trợ đáng kể | Đối chiếu trực tiếp từng ô kết quả với `benchmark_5horizons_mean_std.csv`, `benchmark_5horizons_wilcoxon_holm.csv`, `m7_plus_summary_12strata.csv` và Mục 5 `Báo cáo kiểm toán`. |
| Cập nhật `49` dòng `M7+` vào `experiment_log.csv` (`303 -> 352` dòng) | Antigravity (Gemini) | Viết script `update_experiment_log_m7plus.py` ánh xạ đúng 21 cột và kiểm tra SHA-256 | Hỗ trợ đáng kể | Kiểm tra bằng `pandas` xác nhận đủ `352` dòng dữ liệu, `49` dòng `M7_Plus_Conformal` khớp từng số lẻ với `m7_plus_summary_12strata.csv`. |
| Mô hình Excel ROI 5 khoảng rời & `M7+ Exp_Berth_Cost_USD` (`build_roi_model.py`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx`, `Huong_Dan_Doc_Mo_Hinh_ROI.md`) | Antigravity (Gemini) | Viết script `openpyxl` tạo 5 sheet công thức Excel động và hướng dẫn đọc | Hỗ trợ đáng kể | Mở tính toán lại toàn bộ workbook qua Microsoft Excel, kiểm tra `0` lỗi công thức và đổi thử ô `B4` (`Conservative`/`Base`/`Optimistic`). |
| Đồng bộ ngược 4 file Word `BT1/Bước 3` & `BT4` (`Độ đo + PDF`, `Kịch bản`, `Giám sát`) | Antigravity (Gemini) | Rà soát lỗi cũ, soạn thảo chuẩn hóa và viết script `python-docx` dựng văn bản chuẩn A4 | Hỗ trợ đáng kể | Chạy script kiểm tra tự động (0 typo, 0 liên kết rác ngoài, 0 dấu gạch ngang dài, đúng 5 khoảng rời) và tự đọc soát toàn bộ nội dung Word/PDF. |
| Bản thảo Chương 2 (Toán học), Chương 4, Chương 5 & nội dung Slide Phần 6, 8 | Antigravity (Gemini) | Hỗ trợ cấu trúc, diễn giải thuật ngữ dễ hiểu, kiểm tra khớp số liệu CSV nguồn | Hỗ trợ đáng kể | Tự đọc soát câu chữ và đối chiếu 100% số liệu với Single Source of Truth trước khi gửi TV05 và TV07. |
