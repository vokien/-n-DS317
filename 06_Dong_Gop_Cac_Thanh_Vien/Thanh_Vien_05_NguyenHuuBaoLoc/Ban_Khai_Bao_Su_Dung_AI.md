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
| | | | | |

### 3.3. Đỗ Văn Lộc (24520977)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| | | | | |

### 3.4. Quách Tuấn Kiệt (24520911)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| | | | | |

### 3.5. Huỳnh Chí Kiên (24520880)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| | | | | |

### 3.6. Lê Sỹ Liêm (24520951)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| | | | | |

### 3.7. Trần Hồng Lĩnh (24520970)

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| | | | | |

## 4. Tổng hợp của nhóm (điền sau khi đủ 7 bản khai)

| Công cụ AI | Số thành viên dùng | Hạng mục chính | Mức độ cao nhất |
|---|:-:|---|---|
| | | | |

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
