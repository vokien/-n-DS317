# Nội dung Slide Phần 2 và Phần 10 (gửi Trần Hồng Lĩnh)

> Người cung cấp: Nguyễn Hữu Bảo Lộc. Theo `02_Slides/README.md`: Phần 2 dài 1.5 phút, Phần 10 dài 1.0 phút, người trình bày là Bảo Lộc.
> Mỗi slide gồm: **tiêu đề**, **nội dung trên slide** (tối đa 4-5 ý ngắn), **hình/bảng đề xuất**, **lời nói** (đã canh thời lượng), **nguồn**.
> Hình đi kèm nằm trong `hinh_anh/` (PNG, 300 DPI, nền trắng, phông Arial). Lĩnh tùy chỉnh bố cục và màu theo template chung.

---

## PHẦN 2 - Khảo sát SOTA và cơ sở lý thuyết (1.5 phút, 2 slide)

### Slide 2.1 - Sáu công trình SOTA để lại sáu khoảng trống

**Nội dung trên slide**
- Khảo sát 6 công trình (2015-2025), chấm trên 20 khía cạnh của bài toán ETA, có bằng chứng kèm số trang
- Không công trình nào có điểm độ sâu vượt 0.6
- 6 khoảng trống (điểm < 0.3): khoảng dự báo (K13), giám sát drift / chất lượng dữ liệu (K20), loss bất đối xứng (K11), kiểm định thống kê (K16), khung 24-72 h (K3), nhãn ATA từ AIS (K5)
- Đề tài lấp từng khoảng trống bằng một module: M7, DAMA + PSI + demo, M6, Wilcoxon/DM, phân tầng chân trời, nhãn ATA suy từ AIS

**Hình đề xuất:** `hinh_anh/bieu_do_diem_do_sau_20_khia_canh.png` chiếm khoảng 60% chiều rộng slide (bên trái); bên phải là cột ánh xạ "khoảng trống → module của đề tài".

**Lời nói (khoảng 45 giây)**
> "Nhóm khảo sát sáu công trình dự báo giờ tàu đến cảng, từ 2015 đến 2025, và chấm chúng trên 20 khía cạnh của bài toán. Mỗi ô chấm đều có bằng chứng kèm số trang. Kết quả là không công trình nào giải quyết sâu quá 60% các khía cạnh. Sáu khía cạnh màu xanh gần như bị bỏ trống: chưa ai đưa ra khoảng dự báo có độ bao phủ, chưa ai huấn luyện với hàm mất mát bất đối xứng, gần như không ai kiểm định thống kê hay giám sát trôi dữ liệu. Mỗi khoảng trống này ứng với một module của đề tài, như cột bên phải."

**Nguồn:** `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`; [pani2015prediction], [elmekkaoui2023deep], [kolley2023robust], [abdi2024enhancing], [guan2024research], [chu2025vessel].

### Slide 2.2 - Bốn trụ cột lý thuyết của đề tài

**Nội dung trên slide** (4 ô, mỗi ô một dòng chính + một dòng phụ)

| Trụ cột | Ý chính | Dùng ở đâu |
|---|---|---|
| **GBDT** (LightGBM, XGBoost, CatBoost) | Cây tăng cường gradient: mạnh trên dữ liệu bảng, xử lý được giá trị thiếu, huấn luyện nhanh | Mô hình lõi; kết hợp `log1p` (M5) đạt MAE thấp nhất tầng ≤ 168 h (**21.69 h**, CatBoost `ST1`) và **20.89 h** (XGBoost `C3`) |
| **Chất lượng dữ liệu** (DAMA-DMBOK, ISO 8000) | Đo 6 chiều: đầy đủ, duy nhất, kịp thời, hợp lệ, chính xác, nhất quán | Kiểm toán `208.62` triệu dòng `RAW_18` (`97.00` triệu dòng `PREP_27`) |
| **Loss bất đối xứng** | Phạt dự báo sớm nặng hơn dự báo trễ; mức tối ưu là phân vị τ = c_sớm / (c_sớm + c_trễ) | Module M6 |
| **Conformal prediction** | Khoảng dự báo từ phân vị phần dư trên tập hiệu chỉnh; bảo đảm độ bao phủ khi dữ liệu hoán đổi được | Module M7 (PICP, MPIW) |

**Hình đề xuất:** 4 ô biểu tượng (cây, khiên dữ liệu, cán cân lệch, dải khoảng tin cậy). Có thể thêm một hình nhỏ đường loss bất đối xứng hình chữ V lệch: nhánh trái (dự báo sớm) dốc gấp 2.5 lần nhánh phải.

**Lời nói (khoảng 45 giây)**
> "Đề tài dựa trên bốn trụ cột. Thứ nhất, các mô hình cây tăng cường gradient: chúng mạnh trên dữ liệu bảng như AIS, chịu được giá trị thiếu, và khi kết hợp biến đổi log ở M5, chúng cho sai số thấp nhất ở tầng dưới 7 ngày, khoảng 21.7 giờ (và 20.9 giờ khi kết hợp đầy đủ C3). Thứ hai, khung chất lượng dữ liệu DAMA và ISO 8000, dùng để kiểm toán 6 chiều trên hơn 208 triệu dòng thô RAW_18. Thứ ba, hàm mất mát bất đối xứng: với cảng, báo tàu đến sớm làm cầu bến và công nhân chờ không, nên lỗi này được phạt nặng hơn. Về lý thuyết, mức dự báo tối ưu là một phân vị phụ thuộc tỉ lệ chi phí. Thứ tư, conformal prediction, để biến dự báo điểm thành khoảng 90% có kiểm chứng độ bao phủ."

**Nguồn:** [chen2016xgboost], [ke2017lightgbm], [prokhorenkova2018catboost], [dama2017dmbok], [iso2022data], [koenker1978regression], [newey1987asymmetric], [vovk2005algorithmic], [romano2019conformalized].

> **Lưu ý khi trả lời phản biện:** Bảo đảm độ bao phủ của conformal cần giả định dữ liệu *hoán đổi được* (exchangeable). Dữ liệu AIS theo thời gian vi phạm giả định này, nên độ bao phủ thực tế của khoảng cố định toàn cục chỉ khoảng 86-87% thay vì 90% (B0, Engine v2). Đây là lý do M7 dùng phiên bản thích nghi theo cụm.

---

## PHẦN 10 - Kết luận, pháp lý, đạo đức AI và hướng mở rộng (1.0 phút)

### Slide 10.1 - Kết luận, tuân thủ và hướng mở rộng

**Nội dung trên slide** (3 cột)

| Kết luận chính | Pháp lý và đạo đức AI | Hướng mở rộng |
|---|---|---|
| Tầng ≤ 168 h (79.05% dữ liệu): M5 `ST1_mi16_log1p` CatBoost giảm MAE từ **24.44 h** (B0) còn **21.69 h** (XGBoost `T1` từ 24.23 h còn **21.75 h**; `C3_Full_Log1p` XGBoost còn **20.89 h**), ổn định qua 3 seeds × 3 folds | Dữ liệu NOAA công khai, dùng phi thương mại, có ghi nguồn; phù hợp **Luật Dữ liệu 60/2024/QH15** (Điều 23) | Hiệu chỉnh độ chệch khi đổi ngược `log1p`; loss phân vị trên không gian log |
| Toàn tập: đặc trưng hướng cảng (M3) và thời tiết RTMA (M4) giảm MAE còn khoảng 110-111 h | MMSI được **bút danh hóa** trên demo theo **Luật 91/2025/QH15**; không có dữ liệu thuyền viên | Khoảng dự báo thích nghi theo trôi dữ liệu (adaptive conformal) |
| Loss bất đối xứng (M6) giảm tỉ lệ dự báo sớm; khoảng thích nghi (M7) thu hẹp dải tin cậy | Khai báo sử dụng AI theo **Thông tư 49/2026/TT-BGDĐT**; AI chỉ hỗ trợ, nhóm chịu trách nhiệm | Kiểm chứng trên cảng Việt Nam; dự báo theo luồng thời gian thực |

**Hình đề xuất:** 3 cột với biểu tượng (mục tiêu, cán cân pháp lý, mũi tên hướng lên). Số **21.69 h** (M5) và **20.89 h** (C3) làm điểm nhấn lớn ở cột 1.

**Lời nói (khoảng 60 giây)**
> "Tóm lại, ở tầng dưới 7 ngày, chiếm khoảng 79% dữ liệu và là tầng quan trọng nhất cho điều phối cầu bến, sai số tuyệt đối trung bình giảm từ 24.44 giờ (CatBoost B0) xuống 21.69 giờ nhờ biến đổi log kết hợp mô hình cây ở M5, và đạt 20.89 giờ khi kết hợp đầy đủ các module ở C3. Trên toàn tập, đặc trưng hướng cảng và thời tiết giúp giảm sai số thêm vài giờ. Về pháp lý, nhóm chỉ dùng dữ liệu công khai của NOAA cho mục đích học tập, có ghi nguồn. Mã tàu được bút danh hóa trên demo, và nhóm khai báo minh bạch việc dùng công cụ AI theo quy định mới của Bộ Giáo dục. Hướng tiếp theo là hiệu chỉnh độ chệch của biến đổi log, làm khoảng dự báo thích nghi với trôi dữ liệu, và thử nghiệm trên cảng Việt Nam."

**Nguồn:** `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` (Phần 2, 4); `Chuong5_Module_M5.md`; `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md`.

> **Điều kiện trước khi trình bày:**
> - Cột "Pháp lý" chỉ đúng khi nhóm đã sửa cơ chế băm và gỡ MMSI gốc khỏi dữ liệu demo (mục 8 tài liệu pháp lý, việc #2 và #3). Nếu chưa sửa, đổi câu thành "đang chuyển sang bút danh hóa có khóa".
> - Không nói "ẩn danh hóa".
> - Không nói M6 "tiết kiệm hàng triệu USD" khi chưa có đối chứng "baseline + dịch hằng số": kết quả M6 hiện được chấm bằng chính độ đo AsymCost dùng để huấn luyện.

**Câu hỏi phản biện có thể gặp và gợi ý trả lời**
- *"Băm MMSI có đủ để gọi là ẩn danh không?"* → Không. SHA-256 không khóa trên 10⁹ giá trị MMSI dò ngược được, nên đó là bút danh hóa. Luật 91 Điều 2 khoản 11 yêu cầu "không thể xác định". Nhóm dùng HMAC có khóa bí mật (hoặc mã ngẫu nhiên). MMSI của tàu doanh nghiệp thông thường không phải dữ liệu cá nhân, nên đây là biện pháp giảm thiểu bổ sung.
- *"Dữ liệu Mỹ, sao lại áp dụng luật Việt Nam?"* → Cả Luật 91 và Luật 60 đều áp dụng với cá nhân Việt Nam xử lý dữ liệu, không phụ thuộc nguồn dữ liệu (Luật 91 Điều 1; Luật 60 Điều 2). Luật 60 Điều 23 cho phép tự do xử lý dữ liệu nước ngoài tại Việt Nam.
