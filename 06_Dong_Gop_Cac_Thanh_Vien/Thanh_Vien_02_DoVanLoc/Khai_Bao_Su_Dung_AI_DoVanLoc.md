# Bản Khai Báo Sử Dụng Công Cụ Trí Tuệ Nhân Tạo - Cá Nhân Đỗ Văn Lộc

- **Thành viên:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Mục đích:** Nội dung hoàn chỉnh cho **Mục 3.3** trong `Ban_Khai_Bao_Su_Dung_AI.md/.docx` (gửi TV05 Nguyễn Hữu Bảo Lộc tổng hợp).
- **Quy chuẩn định dạng:** Tiếng Việt có dấu đầy đủ, chỉ sử dụng dấu gạch ngang chuẩn ASCII `-` (`0x2D`).
- **Lưu ý trước khi nộp cuối kỳ:** Bổ sung xác nhận dòng tổng hợp video demo (sau khi hoàn tất quay màn hình) vào bảng bên dưới trước khi ký xác nhận.

---

### 3.3. Đỗ Văn Lộc (24520977)

**Công cụ chính:** Google Antigravity (IDE agentic sử dụng mô hình Gemini, hỗ trợ đọc tệp cục bộ, chỉnh sửa mã nguồn, soạn thảo tài liệu và chạy kiểm thử).

| Sản phẩm | Công cụ AI | Mục đích | Mức độ | Cách kiểm chứng |
|---|---|---|---|---|
| Web Demo Streamlit (`app.py`, `config.yaml`, `components/*`, `Mo_Web_Demo.bat`) | Google Antigravity (Gemini) | Hỗ trợ thiết kế lại giao diện 3 tab (`1. Điều độ & Lịch cầu bến`, `2. Hiệu quả điều phối & Rủi ro`, `3. Thống kê Đội tàu & Lưu lượng`), nâng cấp bản đồ tự động zoom theo cụm cảng, chuẩn hóa 5 khoảng thời gian rời (`[0, 24]h`, `(24, 48]h`, `(48, 72]h`, `(72, 168]h`, `> 168h`), tích hợp mô hình khóa cứng `C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Safe Conformal` (Thực nghiệm 27) và hỗ trợ `Trip_Hash_ID` từ `demo_sample_3000` ẩn danh | Hỗ trợ đáng kể | Người khai đọc và rà soát toàn bộ mã nguồn Python, đối chiếu thông số mô hình với `EXP27_SUMMARY.md` và `Ban_Giao_CatBoost_Quantile_Demo.md`, chạy kiểm thử `py_compile`, `streamlit.testing.v1.AppTest` (`0` exception) cũng như chạy thực tế bằng `streamlit run app.py` |
| Sơ đồ Use Case & Luồng người dùng (`Demo_User_Flow.drawio`) + Đặc tả Use Case (`Dac_Ta_Use_Case_Web_Demo.md/.docx`) | Google Antigravity (Gemini) | Hỗ trợ phác thảo sơ đồ UML Use Case & User Flow định dạng XML `.drawio`, chuẩn hóa bảng đặc tả 5 Use Case theo mẫu 13 trường và xuất tệp `.docx` | Hỗ trợ đáng kể | Kiểm tra cấu trúc XML hợp lệ, mở trực tiếp trên draw.io / Microsoft Word và đối chiếu 1-1 từng luồng chính/ngoại lệ với giao diện thật của `app.py` |
| Thực thi 7 notebook xuất model & dự đoán 3-Seed trên Kaggle (`CPU06..10`, `GPU03..04`) | Google Antigravity (Gemini) | Hỗ trợ khởi tạo tệp `kernel-metadata.json` và chạy lệnh Kaggle CLI đẩy các notebook có sẵn của nhóm lên Kaggle | Hỗ trợ nhẹ | Toàn bộ mã nguồn notebook giữ nguyên theo kịch bản nhóm và thực thi 100% trên máy chủ Kaggle (`COMPLETE`); đối chiếu trạng thái từng kernel qua Kaggle CLI |
| Đề xuất đồng bộ bối cảnh `BT1 - Bước 2` (`suadoi_boi_canh_nhu_cau_doanh_nghiep_Loc.md`) | Google Antigravity (Gemini) | Hỗ trợ rà soát 4 vị trí sai lệch đơn giá cũ và soạn văn bản đề xuất đồng bộ sang đơn giá chuẩn ILWU (`56.85 USD/giờ/người`, tổ 12 người = `682.20 USD/giờ`) và phí lưu tàu (`15,800 - 90,500 USD/ngày`) | Hỗ trợ đáng kể | Đối chiếu từng con số trực tiếp với `Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md` và `Huong_Dan_Doc_Mo_Hinh_ROI.md` (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`) |
| Báo cáo Chương 1, Chương 6 (`Chuong_01_Tong_Quan.md/.docx`, `Chuong_06_Ung_Dung_Va_Trien_Khai.md/.docx`) và Hồ sơ `08_QuanLyNhom/` | Google Antigravity (Gemini) | Hỗ trợ hệ thống hóa văn bản, định dạng `.docx` chuẩn A4 (Times New Roman 13pt) và tổng hợp nhật ký thực nghiệm, biên bản họp, bảng đánh giá đóng góp từ tài liệu nhóm | Hỗ trợ đáng kể | Người khai kiểm tra đối chiếu 100% số liệu với `benchmark_5horizons_mean_std.csv`, `tong_hop_mae_full.md`, `EXP27_SUMMARY.md`, `drift_monitoring_psi_jsd_3seeds.csv` và kiểm duyệt nội dung pháp lý từ TV05 |

**Không dùng AI để:** tự ý bịa hoặc sửa số liệu kết quả thực nghiệm; thay đổi trọng số mô hình đã huấn luyện từ Kaggle; hay gửi token xác thực (Kaggle/GitHub) và dữ liệu gốc nhạy cảm ra ngoài phạm vi cho phép.

---

## Phần Đề Xuất Sửa File Nhóm (`TV02-D1-04` - Chờ Duyệt Trước Khi Sửa Trực Tiếp)

- **Tệp dùng chung:** `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md` (dòng 51)
- **Nội dung hiện tại:**
  > - Nhóm công khai việc sử dụng các trợ lý AI mã nguồn mở trong việc tối ưu hóa cú pháp mã nguồn và kiểm tra lỗi chính tả.
- **Đề xuất sửa thành (đồng bộ với nhận xét của TV05 trong `Ban_Khai_Bao_Su_Dung_AI.md` dòng 90):**
  > - Nhóm công khai việc sử dụng các công cụ AI tạo sinh và trợ lý lập trình (như Claude Code, Google Antigravity / Gemini, v.v.) để hỗ trợ soạn thảo tài liệu, tái cấu trúc mã nguồn, vẽ biểu đồ và tạo script kiểm chứng; toàn bộ chi tiết công cụ, phạm vi và cách kiểm chứng của từng thành viên được kê khai đầy đủ tại `Ban_Khai_Bao_Su_Dung_AI.md/.docx`.
