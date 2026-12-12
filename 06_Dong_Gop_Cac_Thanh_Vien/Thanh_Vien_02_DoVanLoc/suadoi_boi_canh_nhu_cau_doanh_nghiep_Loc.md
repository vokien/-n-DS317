# De Xuat Sua Doi BT1 - Buoc 2: Xac Dinh Boi Canh va Nhu Cau Doanh Nghiep (Do Van Loc)

- **Nguoi de xuat:** Do Van Loc (MSSV: `24520977` - TV02)
- **Tep muc tieu can sua:** `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/Bước 2 - Xác định bối cảnh và nhu cầu doanh nghiệp.docx`
- **Can cu doi chieu:**
  - `00_Quan_Ly_Va_Tai_Lieu_Chung/Phân công hoàn thiện BTVN và Đồ án cuối kỳ.md` (`TV02-D1-01`)
  - `00_Quan_Ly_Va_Tai_Lieu_Chung/Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md` (Muc 4 P1.3 & Muc 5.3)
  - `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/roi_model/Huong_Dan_Doc_Mo_Hinh_ROI.md` & `Maritime_Logistics_ROI_Model_3Seeds.xlsx`
- **Quy chuan ky tu:** Chi su dung dau gach ngang chuan ASCII `-` (`0x2D`), khong dung en-dash hay em-dash.

---

## 1. Vi Tri 1 - Bang 0 (`2.1. Cac yeu to boi canh`), Hang 3 (`R3: Quyet dinh can ho tro`)

- **Vi tri trong `.docx`:** Bang thu nhat (Table 0), Hang 4 (`Quyet dinh can ho tro`), Cot 2 (`Noi dung`).
- **Noi dung hien tai:**
  > Xác định thời điểm thực tế tàu cập bến (ATA) và độ lệch lịch trình (trễ/sớm) trong tầm nhìn 24-72h để chốt và điều chỉnh kịp thời lịch phân bổ cầu bến tại mốc -48h (berth planning) và điều phối hoa tiêu, tàu lai dắt tại mốc -3h (port planning) theo chuẩn IMO JIT Arrival; chủ động dời hoặc bổ sung ca công nhân làm hàng.
- **Noi dung de xuat sua thanh:**
  > Xác định thời điểm thực tế tàu cập bến (ATB/ATA) và độ lệch lịch trình (trễ/sớm) theo hệ phân tầng 5 khoảng rời (`H1_LE_24h`: `[0, 24]` giờ, `H2a_24_48h`: `(24, 48]` giờ, `H2b_48_72h`: `(48, 72]` giờ, `H3_72_168h`: `(72, 168]` giờ trong tầm lập lịch 7 ngày `LE_168h`, và `H4_GT_168h`: `> 168` giờ) kèm khoảng an toàn 90% Conformal Prediction, để chốt và điều chỉnh kịp thời lịch phân bổ cầu bến tại mốc `-48h` (berth planning), bố trí ca bốc dỡ (`< 24h`) và điều phối hoa tiêu, tàu lai dắt tại mốc `-3h` (port planning) theo chuẩn IMO JIT Arrival.

---

## 2. Vi Tri 2 - Bang 0 (`2.1. Cac yeu to boi canh`), Hang 5 (`R5: Chi phi cua viec lam sai`)

- **Vi tri trong `.docx`:** Bang thu nhat (Table 0), Hang 6 (`Chi phí của việc làm sai`), Cot 2 (`Noi dung`).
- **Noi dung hien tai:**
  > - Dự báo sớm (tàu đến muộn hơn dự báo): Công nhân và cẩu bờ/thiết bị rót chờ việc không tải, bến bị bỏ trống (idle berth); chi phí nhân công chờ việc tốn khoảng 480 USD/giờ (theo thỏa thuận PMA/ILWU); cầu bến bị phong tỏa không khai thác được, làm trễ dây chuyền các tàu sau.
  > - Dự báo muộn (tàu đến sớm hơn dự báo): Tàu đến nhưng chưa có bến trống, buộc phải neo chờ ngoài phao số 0; phát sinh phí phạt lưu tàu dôi nhật (demurrage) đắt đỏ (18,000 USD/ngày với tàu hàng rời, 35,000 - 50,000 USD/ngày với tàu dầu); tiêu tốn nhiên liệu chạy máy phụ và phát thải CO2.
  > => Hậu quả của dự báo sớm nghiêm trọng hơn do phát sinh chi phí phạt cẩu bến 1,200 USD/h và lãng phí nhân công cẩu bãi.
- **Diem sai lech can sua:** So cu `480 USD/giờ`, `1,200 USD/h`, `18,000 USD/ngày`, `35,000 - 50,000 USD/ngày` chua khop voi Single Source of Truth & Mo hinh ROI 3-Seed (`TV06`).
- **Noi dung de xuat sua thanh:**
  > - Dự báo sớm (tàu đến muộn hơn dự báo): Công nhân và cẩu bờ/thiết bị rót chờ việc không tải, bến bị bỏ trống (idle berth); đơn giá nhân công bốc dỡ chuẩn ILWU là `56.85 USD/giờ/người` (tổ `12` người tương đương `682.20 USD/giờ`, ca tối thiểu `4` giờ = `227.40 USD/người/lượt`, tức `2,728.80 USD/tổ/ca`); cầu bến bị phong tỏa không khai thác được, làm trễ dây chuyền các tàu sau.
  > - Dự báo muộn (tàu đến sớm hơn dự báo): Tàu đến nhưng chưa có bến trống, buộc phải neo chờ ngoài phao số 0; phát sinh phí thuê/lưu tàu dôi nhật (demurrage) trong dải `15,800 - 90,500 USD/ngày` (kịch bản chuẩn ROI dùng mức tham chiếu `22,500 USD/ngày` với tàu hàng và `55,000 USD/ngày` với tàu dầu Tanker); tiêu tốn nhiên liệu chạy máy phụ và phát thải CO2.
  > => Hậu quả của dự báo sớm cần được kiểm soát chặt bằng hàm mất mát bất đối xứng (Asymmetric Loss) và khoảng tin cậy 90% M7+ Conformal nhằm giảm đồng thời chi phí chờ nhân công ILWU (`682.20 USD/giờ`) và thời gian neo chờ tàu biển.

---

## 3. Vi Tri 3 - Bang 0 (`2.1. Cac yeu to boi canh`), Hang 6 (`R6: Chi so nghiep vu (KPI)`)

- **Vi tri trong `.docx`:** Bang thu nhat (Table 0), Hang 7 (`Chỉ số nghiệp vụ (KPI)`), Cot 2 (`Noi dung`).
- **Noi dung hien tai:**
  > 1. Số giờ công nhân cẩu bãi chờ việc không tải (tiết kiệm chi phí 480 USD/h). 2. Thời gian cầu bến bị bỏ trống (Idle Berth Hours). 3. Tỷ lệ tuân thủ kế hoạch cầu bến đúng giờ (JIT Berth Compliance Rate). 4. Thời gian tàu neo chờ ngoài phao số 0 và chi phí phạt lưu tàu (Demurrage).
- **Noi dung de xuat sua thanh:**
  > 1. Số giờ công nhân bốc xếp chờ việc không tải (`Idle_Time`, quy đổi theo đơn giá ILWU `56.85 USD/giờ/người`, tổ `12` người = `682.20 USD/giờ`). 2. Thời gian cầu bến bị bỏ trống (`Idle Berth Hours`) và độ rộng khoảng dự báo `MPIW_90`. 3. Tỷ lệ tuân thủ kế hoạch cầu bến đúng giờ (`JIT Berth Compliance Rate`) và tỷ lệ dự báo sớm (`Underprediction_pct`). 4. Thời gian tàu neo chờ ngoài phao số 0 (`Wait_Time`) và chi phí thuê/lưu tàu Demurrage (`15,800 - 90,500 USD/ngày`).

---

## 4. Vi Tri 4 - Bang 1 (`2.2. Cau phat bieu nhu cau nghiep vu`), Hang 0 (`R0`)

- **Vi tri trong `.docx`:** Bang thu hai (Table 1), Hang 1, Cot 1.
- **Noi dung hien tai:**
  > "Trung tâm Điều độ Cầu cảng cần dự đoán thời điểm cập bến thực tế (ATA) của từng tàu đang trên đường đến cảng, cập nhật theo mỗi bản tin AIS mới trong khung 72-24 giờ trước khi tàu cập bến và kèm khoảng an toàn 90%, để chốt và điều chỉnh kịp thời lịch phân bổ cầu cảng, cẩu và ca công nhân, nhằm giảm số giờ công nhân phải chờ việc và thời gian tàu neo chờ cầu cảng."
- **Noi dung de xuat sua thanh:**
  > "Trung tâm Điều độ Cầu cảng cần dự đoán thời điểm cập bến thực tế (ATB/ATA) của từng tàu đang trên đường đến cảng, cập nhật theo mỗi bản tin AIS mới trên toàn hành trình và phân tầng rõ theo 5 khoảng rời (`[0, 24]h`, `(24, 48]h`, `(48, 72]h`, `(72, 168]h`, `> 168h`) kèm khoảng an toàn 90% Conformal Prediction, để chốt và điều chỉnh kịp thời lịch phân bổ cầu cảng tại mốc `-48h`, ca công nhân tại `< 24h` và hoa tiêu tại `-3h`, nhằm giảm số giờ công nhân chờ việc (`682.20 USD/giờ`) và chi phí tàu neo chờ cầu cảng (`15,800 - 90,500 USD/ngày`)."

