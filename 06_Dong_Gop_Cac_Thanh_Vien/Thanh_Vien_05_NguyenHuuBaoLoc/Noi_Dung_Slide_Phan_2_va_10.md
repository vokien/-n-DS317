# Nội dung Slide Phần 2 và Phần 10 (gửi Trần Hồng Lĩnh)

> Người cung cấp: Nguyễn Hữu Bảo Lộc. Theo `02_Slides/README.md`: Phần 2 dài 1.5 phút, Phần 10 dài 1.0 phút, người trình bày là Bảo Lộc.
> Mỗi slide gồm: **tiêu đề**, **nội dung trên slide** (tối đa 4-5 ý ngắn), **hình/bảng đề xuất**, **lời nói** (đã canh thời lượng), **nguồn**.
> Hình đi kèm nằm trong `hinh_anh/` (PNG, 300 DPI, nền trắng, phông Arial). Lĩnh tùy chỉnh bố cục và màu theo template chung.
> Cập nhật Mốc 2 (TV05-D2-03): đồng bộ 5 khoảng rời H1, H2a, H2b, H3, H4; số liệu C3, Đợt 24, Đợt 27 lấy bản sau khi chạy lại RTMA `q1..q4` (PR #40); M7+ thay cho M7; thuật ngữ bút danh hóa.

---

## PHẦN 2 - Khảo sát SOTA và cơ sở lý thuyết (1.5 phút, 2 slide)

### Slide 2.1 - Sáu công trình SOTA để lại sáu khoảng trống

**Nội dung trên slide**
- Khảo sát 6 công trình (2015-2025), chấm trên 20 khía cạnh của bài toán ETA, có bằng chứng kèm số trang
- Không công trình nào có điểm độ sâu vượt 0.6
- 6 khoảng trống (điểm < 0.3): khoảng dự báo (K13), giám sát drift / chất lượng dữ liệu (K20), loss bất đối xứng (K11), kiểm định thống kê (K16), đánh giá riêng 24-72 h (K3), nhãn ATA từ AIS (K5)
- Đề tài lấp từng khoảng trống: M7+ (khoảng 90%), DAMA + AccTEMPO + PSI + Web Demo, M6, Wilcoxon-Holm / DM / bootstrap, đánh giá 5 khoảng rời H1-H4, nhãn ATA suy từ AIS

**Hình đề xuất:** `hinh_anh/bieu_do_diem_do_sau_20_khia_canh.png` chiếm khoảng 60% chiều rộng slide (bên trái); bên phải là cột ánh xạ "khoảng trống → module của đề tài".

**Lời nói (khoảng 45 giây)**
> "Nhóm khảo sát sáu công trình dự báo giờ tàu đến cảng, từ 2015 đến 2025, và chấm chúng trên 20 khía cạnh của bài toán. Mỗi ô chấm đều có bằng chứng kèm số trang. Kết quả là không công trình nào giải quyết sâu quá 60% các khía cạnh. Sáu khía cạnh màu xanh gần như bị bỏ trống: chưa ai đưa ra khoảng dự báo có độ bao phủ, chưa ai huấn luyện với hàm mất mát bất đối xứng, gần như không ai kiểm định thống kê hay giám sát trôi dữ liệu. Mỗi khoảng trống này ứng với một module của đề tài, như cột bên phải; riêng khoảng 24 đến 72 giờ, đề tài tách thành hai khoảng H2a và H2b trong năm khoảng đánh giá."

**Nguồn:** `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`; [pani2015prediction], [elmekkaoui2023deep], [kolley2023robust], [abdi2024enhancing], [guan2024research], [chu2025vessel].

### Slide 2.2 - Bốn trụ cột lý thuyết của đề tài

**Nội dung trên slide** (4 ô, mỗi ô một dòng chính + một dòng phụ)

| Trụ cột | Ý chính | Dùng ở đâu |
|---|---|---|
| **GBDT** (LightGBM, XGBoost, CatBoost) | Cây tăng cường gradient: mạnh trên dữ liệu bảng, xử lý được giá trị thiếu, huấn luyện nhanh | Mô hình lõi; C3 XGBoost đạt MAE `LE_168h` **20.94 h** (B0 tốt nhất 24.27 h); CatBoost `quantile_log` cho MAE H1 thấp nhất nhóm GBDT, dùng cho Web Demo |
| **Chất lượng dữ liệu** (DAMA-DMBOK, ISO 8000, AccTEMPO) | Đo 6 chiều (đầy đủ, duy nhất, kịp thời, hợp lệ, chính xác, nhất quán) và độ phù hợp cho tác vụ (AccTEMPO) | Kiểm toán `208.62` triệu dòng `RAW_18` → `97.00` triệu dòng `PREP_27`; AccTEMPO phát hiện dữ liệu rò rỉ ($S_{san}$ 0.39) |
| **Loss bất đối xứng** | Phạt dự báo sớm nặng hơn dự báo trễ; mức tối ưu là phân vị τ = c_sớm / (c_sớm + c_trễ) | Module M6 |
| **Conformal prediction** | Khoảng dự báo từ phân vị phần dư trên tập hiệu chỉnh; bảo đảm độ bao phủ khi dữ liệu hoán đổi được | Module M7 và M7+ (tách chế độ neo chờ, chuẩn hóa độ khó, khoảng bất đối xứng) |

**Hình đề xuất:** 4 ô biểu tượng (cây, khiên dữ liệu, cán cân lệch, dải khoảng tin cậy). Có thể thêm một hình nhỏ đường loss bất đối xứng hình chữ V lệch: nhánh trái (dự báo sớm) dốc gấp 2.5 lần nhánh phải.

**Lời nói (khoảng 45 giây)**
> "Đề tài dựa trên bốn trụ cột. Thứ nhất, các mô hình cây tăng cường gradient: chúng mạnh trên dữ liệu bảng như AIS, chịu được giá trị thiếu, và khi kết hợp đầy đủ các module ở C3, sai số ở cửa sổ 7 ngày còn khoảng 21 giờ, so với 24.3 giờ của baseline. Thứ hai, khung chất lượng dữ liệu DAMA và ISO 8000 để kiểm toán 6 chiều trên hơn 208 triệu dòng thô, kèm chỉ số AccTEMPO để phát hiện dữ liệu cho hiệu năng ảo do rò rỉ. Thứ ba, hàm mất mát bất đối xứng: với cảng, báo tàu đến sớm làm cầu bến và công nhân chờ không, nên lỗi này được phạt nặng hơn. Về lý thuyết, mức dự báo tối ưu là một phân vị phụ thuộc tỉ lệ chi phí. Thứ tư, conformal prediction, để biến dự báo điểm thành khoảng 90% có kiểm chứng độ bao phủ; phiên bản cải tiến M7+ làm khoảng hẹp lại cho tàu sắp cập bến."

**Nguồn:** [chen2016xgboost], [ke2017lightgbm], [prokhorenkova2018catboost], [dama2017dmbok], [iso2022data], [koenker1978regression], [newey1987asymmetric], [vovk2005algorithmic], [romano2019conformalized].

> **Lưu ý khi trả lời phản biện:** Bảo đảm độ bao phủ của conformal cần giả định dữ liệu *hoán đổi được* (exchangeable). Dữ liệu AIS theo thời gian vi phạm giả định này, nên độ bao phủ thực tế của khoảng cố định toàn cục chỉ khoảng 86-87% thay vì 90% (B0, Engine v2). Đây là lý do M7 dùng phiên bản thích nghi theo cụm.

---

## PHẦN 10 - Kết luận, pháp lý, đạo đức AI và hướng mở rộng (1.0 phút)

### Slide 10.1 - Kết luận, tuân thủ và hướng mở rộng

**Nội dung trên slide** (3 cột)

| Kết luận chính | Pháp lý và đạo đức AI | Hướng mở rộng |
|---|---|---|
| Cửa sổ 7 ngày (`LE_168h`): MAE **24.27 h → 20.94 h** (-13.69%, C3 XGBoost); khoảng H1 [0, 24] h: **5.97 h → 4.06 h** (-31.99%) | Dữ liệu NOAA công khai, dùng phi thương mại, có ghi nguồn; phù hợp **Luật Dữ liệu 60/2024/QH15** (Điều 23) | Mô hình riêng cho tàu neo chờ dài ngày (H4 > 168 h) |
| M7+ (trung bình 7 mô hình, `LE_168h`): PICP **93.75%**, MPIW **928 h → 309 h**, chi phí giữ bến kỳ vọng **-65.90%** | Mã tàu và mã chuyến được **bút danh hóa** (`Vessel_Hash_ID`, `Trip_Hash_ID`) theo **Luật 91/2025/QH15**; không có dữ liệu thuyền viên | Đưa khoảng M7+ vào tối ưu xếp cầu bến (MILP) |
| Web Demo: CatBoost `quantile_log` + M7+, MAE H1 thấp nhất nhóm GBDT ở cả 3 fold; ROI ước tính **1,692.77%**, hoàn vốn **0.67 tháng** | Khai báo sử dụng AI theo **Thông tư 49/2026/TT-BGDĐT**; AI chỉ hỗ trợ, nhóm chịu trách nhiệm | Học chuyển giao sang cảng Việt Nam; dữ liệu nhiều năm |

**Hình đề xuất:** 3 cột với biểu tượng (mục tiêu, cán cân pháp lý, mũi tên hướng lên). Số **20.94 h** và **-65.90%** làm điểm nhấn lớn ở cột 1.

**Lời nói (khoảng 60 giây)**
> "Tóm lại, ở cửa sổ điều độ 7 ngày, sai số trung bình giảm từ 24.27 giờ của baseline xuống 20.94 giờ khi kết hợp đầy đủ các module; riêng khoảng 24 giờ trước khi cập bến, sai số giảm gần một phần ba, còn khoảng 4 giờ. Khoảng dự báo 90% của M7+ vẫn giữ độ bao phủ trên 93% nhưng hẹp hơn ba lần, nhờ đó chi phí giữ bến kỳ vọng giảm khoảng 66%. Web Demo chạy mô hình CatBoost hồi quy trung vị, chính xác nhất nhóm cây ở khoảng 24 giờ. Về pháp lý, nhóm chỉ dùng dữ liệu công khai của NOAA cho mục đích học tập, mã tàu và mã chuyến được bút danh hóa, và nhóm khai báo minh bạch việc dùng công cụ AI. Hướng tiếp theo là xử lý nhóm tàu neo chờ dài ngày, đưa khoảng dự báo vào tối ưu xếp bến, và thử nghiệm trên cảng Việt Nam."

**Nguồn:** `Chuong_07_Ket_Luan_Va_Huong_Phat_Trien.md`; `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md`; `m7_plus_summary_12strata.csv`; `07_Demo/Ban_Giao_CatBoost_Quantile_Demo.md`; mô hình ROI 5 khoảng rời của TV06 (PR #28); `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md`.

> **Điều kiện trước khi trình bày:**
> - Số ROI (1,692.77%, 0.67 tháng) lấy từ mô hình 5 khoảng rời của TV06 (PR #28). Tệp ROI trên `main` sau PR #40 đang là cấu trúc 4 tầng cũ cho kết quả khác (ROI 1,269.07%). Nếu nhóm chốt số khác trước buổi bảo vệ, thay cả hai ô ROI.
> - Không nói "ẩn danh hóa"; dùng "bút danh hóa".
> - Không nói M6 "tiết kiệm hàng triệu USD" khi chưa có đối chứng "baseline + dịch hằng số": kết quả M6 hiện được chấm bằng độ đo AsymCost cùng dạng với hàm huấn luyện.

**Câu hỏi phản biện có thể gặp và gợi ý trả lời**
- *"Băm MMSI có đủ để gọi là ẩn danh không?"* → Không. SHA-256 không khóa trên 10⁹ giá trị MMSI dò ngược được, nên đó là bút danh hóa. Luật 91 Điều 2 khoản 11 yêu cầu "không thể xác định". Nhóm dùng HMAC có khóa bí mật (hoặc mã ngẫu nhiên). MMSI của tàu doanh nghiệp thông thường không phải dữ liệu cá nhân, nên đây là biện pháp giảm thiểu bổ sung.
- *"Dữ liệu Mỹ, sao lại áp dụng luật Việt Nam?"* → Cả Luật 91 và Luật 60 đều áp dụng với cá nhân Việt Nam xử lý dữ liệu, không phụ thuộc nguồn dữ liệu (Luật 91 Điều 1; Luật 60 Điều 2). Luật 60 Điều 23 cho phép tự do xử lý dữ liệu nước ngoài tại Việt Nam.
- *"Sao Web Demo không dùng cấu hình có MAE 7 ngày thấp nhất?"* → Cấu hình trộn checkpoint của Đợt 24 thấp hơn khoảng 0.6 đến 1.0 giờ ở cửa sổ 7 ngày nhưng cần nạp nhiều mốc cây và quy tắc trộn. Demo ưu tiên khoảng 24 giờ, nơi quyết định hoa tiêu và nhân công gây chi phí trực tiếp lớn nhất, và CatBoost `quantile_log` thấp nhất nhóm GBDT ở khoảng này.
