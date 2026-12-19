# Đặc Tả Use Case - Web Demo Trung Tâm Điều Độ Cầu Bến & Dự Báo Giờ Cập Bến

- **Tài liệu tham chiếu cấu trúc:** [Viết đặc tả Use Case sao đơn giản nhưng hiệu quả? - Thinhnotes](https://thinhnotes.com/chuyen-nghe-ba/viet-dac-ta-use-case-sao-don-gian-nhung-hieu-qua/)
- **Phạm vi:** Ứng dụng Web Streamlit ([app.py](../03_SourceCode/demo_app/app.py)) gồm 3 tab tác nghiệp nghiệp vụ cho Điều phối viên cầu bến (`1. Điều độ & Lịch cầu bến`, `2. Hiệu quả điều phối & Rủi ro`, `3. Thống kê Đội tàu & Lưu lượng`), sử dụng cố định mô hình 1-checkpoint tối ưu cho khung cận cảng `0-24h` và điều độ `<= 168h` (`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Safe Conformal`).

---

## Tổng Quan Danh Sách Use Case

| Use Case ID | Tên Use Case | Actor chính | Độ ưu tiên | Màn hình tương ứng |
| :--- | :--- | :--- | :--- | :--- |
| **UC-1.1** | Chọn nguồn dữ liệu & cấu hình theo dõi | Điều phối viên cầu bến | Must Have | Sidebar (`Bảng Điều Khiển`) |
| **UC-1.2** | Kiểm tra dự báo cập bến & quỹ đạo tàu đang chọn | Điều phối viên cầu bến | Must Have | Tab 1 (`1. Điều độ & Lịch cầu bến`) |
| **UC-1.3** | Theo dõi rủi ro, cảnh báo trùng cầu bến & xuất kế hoạch | Điều phối viên cầu bến | Must Have | Tab 2 (`2. Hiệu quả điều phối & Rủi ro` - Cột trái & Bảng dưới) |
| **UC-1.4** | Đánh giá hiệu quả điều độ thực tế (4 chỉ số cảng) | Điều phối viên cầu bến | Should Have | Tab 2 (`2. Hiệu quả điều phối & Rủi ro` - Cột phải) |
| **UC-2.1** | Thống kê đội tàu theo 5 khung giờ & xem bản đồ cảng | Điều phối viên cầu bến | Must Have | Tab 3 (`3. Thống kê Đội tàu & Lưu lượng`) |

---

## 1. UC-1.1: Chọn nguồn dữ liệu & cấu hình theo dõi

| Thành phần | Nội dung đặc tả |
| :--- | :--- |
| **Use Case ID** | `UC-1.1` |
| **Use Case Name** | Chọn nguồn dữ liệu & cấu hình theo dõi |
| **Description** | Là điều phối viên cầu bến, tôi muốn chọn nguồn dữ liệu tàu, tàu cần theo dõi, khu bến quản lý và chế độ biên an toàn để hệ thống chuẩn bị đúng ngữ cảnh điều độ và dự báo cập bến. |
| **Actor(s)** | Điều phối viên cầu bến |
| **Priority** | Must Have |
| **Trigger** | Điều phối viên mở ứng dụng web hoặc thay đổi bất kỳ tùy chọn nào trên Sidebar (`Bảng Điều Khiển`). |
| **Pre-Condition(s)** | - Ứng dụng web đang hoạt động và nạp sẵn cấu hình hệ thống (`config.yaml`).<br>- Bộ dữ liệu mẫu mặc định (`demo_sample_3000`) hoặc tệp danh sách tàu hợp lệ sẵn sàng để đọc. |
| **Post-Condition(s)** | - Hệ thống cập nhật tập dữ liệu tàu đang hoạt động (`df_active`), tàu đang theo dõi (`selected_idx`) và cấu hình khu bến (`2 Bến` hoặc `4 Bến`).<br>- Hệ thống nạp sẵn mô hình dự báo cố định (`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p)`) và cập nhật dữ liệu hiển thị đồng bộ cho cả 3 Tab (`Tab 1`, `Tab 2`, `Tab 3`). |
| **Basic Flow** | 1. Điều phối viên truy cập màn hình chính ứng dụng Web.<br>2. Hệ thống tự động nạp dữ liệu tàu mặc định (`Luồng tàu đang hành trình`), ẩn danh mã tàu MMSI và nạp mô hình dự báo mạnh nhất của nhóm.<br>3. Tại Sidebar mục **1. Nguồn Dữ Liệu Tàu**, điều phối viên giữ chế độ mặc định.<br>4. Tại mục **2. Chọn Tàu & Khu Bến**, điều phối viên chọn **Tàu cần theo dõi** từ danh sách tàu duy nhất và chọn **Khu bến quản lý** (`Cảng 2 Bến` hoặc `Tổ hợp 4 Bến chuyên dụng`).<br>5. Tại mục **3. Tùy Chọn & Kỹ Thuật**, điều phối viên giữ bật **Biên an toàn thực tế (7 ngày tới)** (và tắt **Chế độ Kỹ thuật**).<br>6. Hệ thống áp dụng cấu hình đã chọn và hiển thị ngay kết quả trên giao diện chính. |
| **Alternative Flow** | **3a. Điều phối viên tải danh sách tàu riêng từ máy tính:**<br>3a1. Tại mục **1. Nguồn Dữ Liệu Tàu**, điều phối viên chọn `Tải danh sách tàu từ máy (.csv / .parquet)`.<br>3a2. Điều phối viên chọn tệp `.csv` hoặc `.parquet` hợp lệ.<br>3a3. Hệ thống đọc tệp, chuẩn hóa mốc thời gian, ẩn danh mã tàu và thông báo số dòng đã nạp thành công; Use Case tiếp tục bước 4.<br><br>**5a. Điều phối viên tắt biên an toàn 7 ngày hoặc bật Chế độ Kỹ thuật:**<br>5a1. Nếu bỏ chọn `Biên an toàn thực tế (7 ngày tới)`, hệ thống chuyển sang tính khung an toàn toàn cục (bao gồm cả tàu neo chờ dài ngày).<br>5a2. Nếu bật `Chế độ Kỹ thuật / Đối soát Báo cáo`, hệ thống hiển thị thêm thông tin mô hình cố định đang dùng, nguồn dữ liệu, trạng thái trọng số và mở các bảng đối soát học thuật ở Tab 2 và Tab 3. |
| **Exception Flow** | **2a. Không tìm thấy tệp dữ liệu mẫu mặc định:**<br>2a1. Hệ thống báo lỗi thiếu tệp dữ liệu mẫu (`FileNotFoundError`) và dừng luồng khởi tạo.<br><br>**3b. Điều phối viên chọn chế độ tải tệp nhưng chưa chọn tệp nào:**<br>3b1. Hệ thống hiển thị thông báo *"Chưa chọn tệp - đang dùng dữ liệu mẫu"* và giữ nguyên dữ liệu mẫu để không gián đoạn thao tác.<br><br>**2b. Thiếu tệp trọng số mô hình thật:**<br>2b1. Hệ thống tự động chuyển sang chế độ ước lượng dự phòng động học (`(Cự ly / Vận tốc) × 1.12 + 1.5`) và vẫn tiếp tục vận hành bình thường. |
| **Business Rules** | - **BR1.1-1:** Mã định danh tàu gốc (`mmsi`) bắt buộc được ẩn danh một chiều sang dạng `VSL-XXXXXXXX` trước khi hiển thị.<br>- **BR1.1-2:** Hệ thống sử dụng cố định tổ hợp 1-checkpoint tối ưu (`C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p)`), không cho phép điều phối viên tự đổi mô hình để tránh sai lệch vận hành.<br>- **BR1.1-3:** Danh sách `Tàu cần theo dõi` chỉ giữ mỗi tàu 1 bản ghi đại diện kèm loại tàu và cự ly tới bến. |
| **Non-Functional Requirement** | - **NFR1.1-1:** Kết quả suy luận toàn đội tàu được lưu đệm (`cache`) để thao tác đổi tàu hoặc đổi khu bến phản hồi dưới `2.0 giây`.<br>- **NFR1.1-2:** Ẩn danh `mmsi` bằng hàm băm một chiều `SHA-256`. |

---

## 2. UC-1.2: Kiểm tra dự báo cập bến của tàu đang chọn

| Thành phần | Nội dung đặc tả |
| :--- | :--- |
| **Use Case ID** | `UC-1.2` |
| **Use Case Name** | Kiểm tra dự báo cập bến của tàu đang chọn |
| **Description** | Là điều phối viên cầu bến, tôi muốn xem giờ cập bến dự kiến, khung giờ an toàn 90% và mức độ lệch lịch của một con tàu cụ thể để quyết định giữ lịch hay điều chỉnh cầu bến kịp thời. |
| **Actor(s)** | Điều phối viên cầu bến |
| **Priority** | Must Have |
| **Trigger** | Điều phối viên mở Tab **1. Điều độ & Lịch cầu bến** hoặc chọn một con tàu mới ở Sidebar (`UC-1.1`). |
| **Pre-Condition(s)** | - Use Case `UC-1.1` đã nạp thành công dữ liệu đội tàu và chọn hợp lệ `Tàu cần theo dõi` cùng `Khu bến quản lý`. |
| **Post-Condition(s)** | - Điều phối viên nắm được giờ dự kiến cập bến (ATA), khung giờ an toàn 90%, mức độ trễ/sớm, khuyến nghị hành động tại cầu bến và quỹ đạo tàu hướng về cảng đích. |
| **Basic Flow** | 1. Điều phối viên truy cập Tab **1. Điều độ & Lịch cầu bến**.<br>2. Hệ thống thực hiện tiền xử lý, chạy dự báo giờ còn lại và tính khoảng an toàn cho con tàu đang chọn.<br>3. Hệ thống xác định loại tàu (Tàu hàng hoặc Tàu dầu) để gán tên bến phù hợp trong khu bến đã chọn.<br>4. Hệ thống hiển thị thông tin tổng quan tàu (Mã tàu ẩn danh, Loại tàu, Vận tốc, Cự ly tới bến, Thời điểm cập nhật), 4 chỉ số chính (**Dự kiến cập bến**, **Biên an toàn**, **Lịch tàu đã đăng ký**, **Trạng thái lịch**) và hộp khuyến nghị điều độ.<br>5. Bên dưới, hệ thống hiển thị **Hồ sơ thông số & Hành trình tàu đang chọn** (so sánh trung vị đội tàu, diễn biến `Trip_Hash_ID`) và **Bản đồ vị trí tàu hướng về cảng đích**. |
| **Alternative Flow** | **5a. Tàu có trạng thái `🟢 ĐÚNG LỊCH` (lệch ≤ ±2 giờ):**<br>5a1. Hệ thống hiển thị thông báo xanh xác nhận giữ nguyên lịch tại bến đã gán.<br><br>**5b. Tàu có trạng thái `🟡 LƯU Ý` (lệch > ±2 giờ đến ≤ 6 giờ):**<br>5b1. Hệ thống hiển thị cảnh báo vàng nhắc điều phối viên báo hoa tiêu và tổ bốc xếp điều chỉnh theo độ lệch giờ.<br><br>**5c. Tàu có trạng thái `🔴 TRỄ NHIỀU` (trễ > 6 giờ):**<br>5c1. Hệ thống hiển thị cảnh báo đỏ đề xuất dời khung giờ bến sang mốc dự kiến mới và xếp tàu khác vào khung giờ cũ. |
| **Exception Flow** | **4a. Bản ghi tàu thiếu thời điểm quan trắc (`base_date_time`):**<br>4a1. Hệ thống hiển thị thời gian dự kiến dưới dạng số giờ còn lại (`+X.X giờ`) và khoảng biên độ giờ (`[min - max h]`) thay cho mốc ngày giờ cụ thể. |
| **Business Rules** | - **BR1.2-1:** Tàu dầu (`Is_Tanker = 1`) được gán vào bến chuyên dụng tàu dầu (`tanker_berths`); tàu hàng được gán vào bến tàu hàng (`cargo_berths`).<br>- **BR1.2-2:** Phân cấp cảnh báo: `🔴 TRỄ NHIỀU` khi trễ `> 6.0 giờ`; `🟡 LƯU Ý` khi `|độ lệch| > 2.0 giờ`; còn lại là `🟢 ĐÚNG LỊCH`. |
| **Non-Functional Requirement** | - **NFR1.2-1:** Thông tin tàu, chỉ số dự báo và mức cảnh báo phải hiển thị rõ ràng bằng màu sắc trực quan trong một màn hình nhìn đầu tiên (above-the-fold) mà không cần cuộn sâu. |

---

## 3. UC-1.3: Lập lịch cầu bến, cảnh báo trùng giờ & xuất kế hoạch

| Thành phần | Nội dung đặc tả |
| :--- | :--- |
| **Use Case ID** | `UC-1.3` |
| **Use Case Name** | Lập lịch cầu bến, cảnh báo trùng giờ & xuất kế hoạch |
| **Description** | Là điều phối viên cầu bến, tôi muốn xem lịch cập bến của nhóm tàu sắp vào theo khu bến, phát hiện các cặp tàu trùng giờ bến, ước tính thiệt hại và tải kế hoạch điều độ để triển khai cho ca trực. |
| **Actor(s)** | Điều phối viên cầu bến |
| **Priority** | Must Have |
| **Trigger** | Điều phối viên chuyển sang Tab **2. Hiệu quả điều phối & Rủi ro** và tương tác với bộ lọc khung thời gian, tham số chi phí, cột **Tổng hợp rủi ro & Cảnh báo trùng bến** hoặc bảng hành động bên dưới. |
| **Pre-Condition(s)** | - Hệ thống đã hoàn thành suy luận dự báo cho toàn đội tàu đang hoạt động (`UC-1.1`).<br>- Khu bến quản lý (`2 Bến` hoặc `4 Bến`) đã được chọn. |
| **Post-Condition(s)** | - Danh sách tàu sắp cập bến được phân bổ vào từng bến kèm cờ cảnh báo trùng bến (`< 4.0 giờ`).<br>- Thiệt hại rủi ro và mức tiết kiệm dự kiến được cập nhật theo tham số chi phí.<br>- Tệp kế hoạch điều độ (`ke_hoach_dieu_do_cau_ben.csv`) sẵn sàng tải về máy (nếu người dùng bấm tải). |
| **Basic Flow** | 1. Tại Tab **2. Hiệu quả điều phối & Rủi ro**, điều phối viên giữ bộ lọc mặc định `Tất cả 7 ngày tới`.<br>2. Hệ thống chọn các tàu đại diện sắp cập bến (bản tin mới nhất mỗi tàu trong phạm vi 7 ngày), phân bổ lần lượt vào các bến thuộc khu bến đang chọn và kiểm tra trùng lịch.<br>3. Tại cột trái (**Tổng hợp rủi ro & Cảnh báo trùng bến**), hệ thống hiển thị 3 thẻ KPI (**Hàng đợi**, **Chi phí rủi ro**, **Tiết kiệm**), cụm thẻ **Cảnh báo trùng cầu bến (`< 4.0 giờ`)**, biểu đồ tròn tỷ trọng cảnh báo và biểu đồ phân bổ khe giờ theo cầu bến.<br>4. Tại phần dưới (**Danh sách hành động điều độ chi tiết**), hệ thống hiển thị bảng khuyến nghị từng tàu kèm `Biên an toàn`, `Lệch giờ`, `Rủi ro USD`, `Hành động đề xuất`.<br>5. Điều phối viên nhấn nút tải xuống danh sách hành động điều độ (`.csv`) để lưu lịch điều độ về máy. |
| **Alternative Flow** | **1a. Điều phối viên lọc theo khung thời gian cụ thể:**<br>1a1. Điều phối viên chọn 1 trong 5 khung giờ (`Dưới 24 giờ`, `24 - 48 giờ`, `48 - 72 giờ`, `3 - 7 ngày`, `Trên 7 ngày`).<br>1a2. Hệ thống lọc lại danh sách tàu thuộc đúng khung giờ đó và cập nhật lại cảnh báo trùng bến, biểu đồ tỷ trọng và bảng hành động.<br><br>**1b. Điều phối viên điều chỉnh tham số chi phí lưu tàu & nhân công:**<br>1b1. Điều phối viên mở phần `Tham số tính phí lưu tàu & bốc xếp` và nhập lại *Phí lưu tàu (USD/ngày)*, *Giá bốc xếp (USD/giờ)* hoặc *Số công nhân / tổ*.<br>1b2. Hệ thống tính lại ngay chi phí rủi ro từng tàu và tổng mức tiết kiệm dự kiến ở cột trái và bảng hành động. |
| **Exception Flow** | **2a. Không có tàu nào thuộc khung thời gian đã lọc:**<br>2a1. Hệ thống hiển thị thông báo *"Không có tàu nào thuộc khung thời gian đã chọn"* và tạm ẩn biểu đồ cùng bảng hành động để tránh hiển thị rỗng. |
| **Business Rules** | - **BR1.3-1:** Hai tàu liên tiếp được gán cùng một cầu bến có chênh lệch giờ dự kiến nhỏ hơn `4.0 giờ` (`turnaround_buffer`) đều bị đánh dấu trùng bến (`⚠️`) và đề xuất chuyển bến dự phòng / dời lịch.<br>- **BR1.3-2:** Chi phí rủi ro ước tính của mỗi tàu được tính theo độ lệch giờ và đơn giá lưu tàu + nhân công bốc xếp: `|Lệch giờ| × ((Phí lưu tàu / 24) × 0.35 + Giá bốc xếp × Số công nhân)`.<br>- **BR1.3-3:** Mức tiết kiệm dự kiến được ước lượng bằng `42%` tổng chi phí rủi ro nhờ điều phối sớm. |
| **Non-Functional Requirement** | - **NFR1.3-1:** Tệp CSV tải xuống mã hóa `UTF-8-SIG` để mở trực tiếp trên Microsoft Excel không bị lỗi font tiếng Việt.<br>- **NFR1.3-2:** Biểu đồ Gantt chỉ hiển thị tối đa 9 tàu đại diện để giữ chữ rõ ràng, không bị chèn ép chiều dọc. |

---

## 4. UC-1.4: Đánh giá hiệu quả điều độ thực tế (4 chỉ số cảng)

| Thành phần | Nội dung đặc tả |
| :--- | :--- |
| **Use Case ID** | `UC-1.4` |
| **Use Case Name** | Đánh giá hiệu quả điều độ thực tế (4 chỉ số cảng) |
| **Description** | Là điều phối viên cầu bến, tôi muốn đối chiếu giờ dự báo của hệ thống với giờ cập bến thực tế thông qua 4 chỉ số vận hành cảng để kiểm chứng mức độ tin cậy của kế hoạch điều độ. |
| **Actor(s)** | Điều phối viên cầu bến |
| **Priority** | Should Have |
| **Trigger** | Điều phối viên xem cột phải (**Đánh giá hiệu quả điều phối thực tế**) tại Tab **2. Hiệu quả điều phối & Rủi ro** hoặc thay đổi các tham số ngưỡng đánh giá. |
| **Pre-Condition(s)** | - Tập dữ liệu đang nạp có đồng thời cột giờ dự báo (`Pred_Hours`) và cột giờ cập bến thực tế (`Target_Hours`). |
| **Post-Condition(s)** | - Hệ thống hiển thị 4 chỉ số vận hành cảng và 2 biểu đồ trực quan tương ứng với phạm vi và ngưỡng sai số điều phối viên đã chọn. |
| **Basic Flow** | 1. Tại cột phải (**Đánh giá hiệu quả điều phối thực tế**) của Tab **2**, điều phối viên giữ các thiết lập mặc định (*Tàu sắp vào `<= 24 giờ`*, sai số lịch bến `±2 giờ`, tầm gần bờ hoa tiêu `Còn <= 12 giờ`, sai số đón hoa tiêu `±1.0 giờ`).<br>2. Hệ thống tính và hiển thị 4 chỉ số vận hành: **1. Cảng chờ tàu (giờ)**, **2. Cập bến đúng lịch (%)**, **3. Đúng giờ đón hoa tiêu (%)**, **4. Tàu neo chờ bến (giờ)**.<br>3. Hệ thống hiển thị 2 biểu đồ cột so sánh: *Giờ chờ lãng phí* và *Tỷ lệ đúng hẹn*. |
| **Alternative Flow** | **1a. Điều phối viên thay đổi phạm vi tàu hoặc ngưỡng sai số:**<br>1a1. Điều phối viên chuyển nhóm đánh giá sang `Tất cả tàu (0 - 7 ngày)` hoặc thay đổi ngưỡng sai số (`±1/2/3 giờ`, tầm hoa tiêu `6/12 giờ`, sai số hoa tiêu `±0.5/1.0 giờ`).<br>1a2. Hệ thống tính lại toàn bộ 4 chỉ số và cập nhật 2 biểu đồ ngay lập tức.<br><br>**3a. Điều phối viên hoặc bộ phận kỹ thuật xem công thức quy đổi:**<br>3a1. Người dùng bấm mở khung `Công thức quy đổi từ MAE, RMSE, R²` (hoặc bật `Chế độ Kỹ thuật` để mở sẵn).<br>3a2. Hệ thống hiển thị bảng công thức quy đổi và các chỉ số `MAE`, `RMSE`, `R²` đo trực tiếp trên tập đang nạp. |
| **Exception Flow** | **1b. Tập dữ liệu tải lên không có cột giờ thực tế (`Target_Hours`):**<br>1b1. Hệ thống hiển thị thông báo *"Tệp vừa tải lên chưa có cột giờ cập bến thực tế (`Target_Hours`) để tính 4 chỉ số đối chiếu"* và không vẽ biểu đồ.<br><br>**1c. Không có bản ghi hợp lệ sau khi lọc giá trị rỗng:**<br>1c1. Hệ thống hiển thị thông báo chưa có dữ liệu giờ cập bến thực tế để tính 4 chỉ số. |
| **Business Rules** | - **BR1.4-1:** Thời gian cảng chờ tàu tính trung bình `max(0, Thực tế - Dự báo)` (tàu đến muộn); thời gian tàu neo chờ bến tính trung bình `max(0, Dự báo - Thực tế)` (tàu đến sớm).<br>- **BR1.4-2:** Tỷ lệ đúng lịch bến và đúng giờ đón hoa tiêu tính phần trăm số lượt có sai số tuyệt đối `|Thực tế - Dự báo| ≤ ngưỡng sai số đã chọn`. |
| **Non-Functional Requirement** | - **NFR1.4-1:** Nhãn chỉ số phải diễn giải bằng ngôn ngữ nghiệp vụ vận hành cảng (chờ công nhân/cẩu, tàu kéo, neo chờ ngoài luồng), chỉ hiển thị công thức toán học khi người dùng chủ động mở khung quy đổi. |

---

## 5. UC-2.1: Thống kê đội tàu theo 5 khung giờ & xem bản đồ cảng

| Thành phần | Nội dung đặc tả |
| :--- | :--- |
| **Use Case ID** | `UC-2.1` |
| **Use Case Name** | Thống kê đội tàu theo 5 khung giờ & xem bản đồ cảng |
| **Description** | Là điều phối viên cầu bến, tôi muốn nắm tổng số lượng tàu phân bổ theo 5 khung giờ chi tiết (gồm mốc 24h và 48h), quan sát vị trí đội tàu trên bản đồ tự động zoom vào khu vực cảng đích và biết các yếu tố ảnh hưởng đến giờ cập bến để chủ động điều phối nguồn lực dài hơn. |
| **Actor(s)** | Điều phối viên cầu bến |
| **Priority** | Must Have |
| **Trigger** | Điều phối viên chuyển sang Tab **3. Thống kê Đội tàu & Lưu lượng** hoặc bấm chọn chế độ xem trên bản đồ / nút nguồn phân loại khung giờ. |
| **Pre-Condition(s)** | - Hệ thống đã nạp dữ liệu đội tàu (`UC-1.1`) và hoàn tất suy luận dự báo ETA (`UC-1.2`). |
| **Post-Condition(s)** | - Điều phối viên nhìn thấy cơ cấu đội tàu, số tàu ở từng khung giờ trong 5 mốc chi tiết, bản đồ đội tàu quanh cảng đích và biểu đồ các yếu tố ảnh hưởng. |
| **Basic Flow** | 1. Điều phối viên chọn Tab **3. Thống kê Đội tàu & Lưu lượng**.<br>2. Tại **Tổng quan đội tàu & Lưu lượng 5 khung giờ**, hệ thống tổng hợp theo từng tàu duy nhất (bản tin mới nhất) và hiển thị 4 chỉ số tổng quan (*Tổng đội tàu theo dõi*, *Tàu hàng*, *Tàu dầu*, *Sắp cập bến `<= 24h`*).<br>3. Hệ thống mặc định chọn nút **`Dự báo cập bến`**, hiển thị 5 thẻ số lượng tàu + tỷ lệ `%`, biểu đồ cột **Lưu lượng 5 khung giờ** (`<= 24 giờ`, `24 - 48 giờ`, `48 - 72 giờ`, `3 - 7 ngày`, `> 7 ngày`) và **Cơ cấu Hàng & Dầu theo khung giờ**.<br>4. Tại **Bản đồ phân bố đội tàu & Cụm cảng đích**, hệ thống tự động đặt tâm bản đồ vào cụm cảng đích (`⚓ Cảng đích`), tự động zoom gần khu vực cảng, và vẽ vị trí mới nhất của từng tàu (phân biệt màu Tàu hàng / Tàu dầu) kèm tooltip chi tiết.<br>5. Tại **Yếu tố ảnh hưởng mạnh nhất đến giờ cập bến**, hệ thống hiển thị biểu đồ xếp hạng mức độ ảnh hưởng các thông số và biểu đồ phân tán Cự ly - Thời gian còn lại (kèm các mốc `24h`, `48h`, `168h`). |
| **Alternative Flow** | **3a. Điều phối viên chuyển sang xem phân bổ theo Thực tế hành trình:**<br>3a1. Điều phối viên bấm nút **`Thực tế hành trình`**.<br>3a2. Hệ thống cập nhật lại 5 thẻ số tàu, biểu đồ lưu lượng và cơ cấu Hàng/Dầu theo giờ cập bến thực tế trong dữ liệu AIS.<br><br>**4a. Điều phối viên thay đổi góc nhìn bản đồ:**<br>4a1. Điều phối viên chọn `🌊 Toàn tuyến ngoài khơi` (để mở rộng tầm nhìn ra xa cảng), chọn `📡 Toàn bộ tín hiệu (≤ 1,500)` (để xem lịch sử hải trình), hoặc lọc riêng `Tàu hàng (70-79)` / `Tàu dầu (80-89)`.<br>4a2. Hệ thống cập nhật lại tâm, mức zoom và các điểm tàu hiển thị trên bản đồ.<br><br>**5a. Người dùng bật Chế độ Kỹ thuật ở Sidebar:**<br>5a1. Hệ thống hiển thị thêm bảng kết quả thực nghiệm chính thức `3-Seed` (`experiment_log.csv`, `benchmark_5horizons`, `wilcoxon_summary`, `shap_3m`, `m7_plus`, `AccTEMPO`, `WAPE/MASE`) ở cuối Tab 3. |
| **Exception Flow** | **3b. Dữ liệu không có cột giờ thực tế (`Target_Hours`):**<br>3b1. Hệ thống chỉ hiển thị chế độ **`Dự báo cập bến`** (ẩn nút **`Thực tế hành trình`**).<br><br>**4b. Dữ liệu thiếu tọa độ vị trí tàu (`latitude`, `longitude`) hoặc không có tàu sau khi lọc:**<br>4b1. Hệ thống hiển thị thông báo *"Chưa có dữ liệu tọa độ kinh độ/vĩ độ để hiển thị bản đồ"*.<br><br>**4c. Dữ liệu thiếu tọa độ bến (`berth_lat`, `berth_lon`):**<br>4c1. Hệ thống tự động lấy trung vị tọa độ đội tàu làm tâm bản đồ và áp dụng mức zoom mặc định. |
| **Business Rules** | - **BR2.1-1:** Số tàu theo 5 khung giờ tại Bước 1 được đếm theo **số tàu duy nhất** (mỗi `Vessel_Hash_ID` chỉ tính bản tin mới nhất) để tránh đếm trùng một tàu qua nhiều mốc thời gian.<br>- **BR2.1-2:** Độ chi tiết khung giờ bắt buộc tách riêng mốc `24 - 48 giờ` và `48 - 72 giờ` bên cạnh `< 24 giờ`, `3 - 7 ngày`, `> 7 ngày`.<br>- **BR2.1-3:** Bản đồ mặc định tự động zoom vào cụm cảng đích (`zoom` trong khoảng `7.0 - 10.5`) dựa theo độ phân tán tàu quanh cảng. |
| **Non-Functional Requirement** | - **NFR2.1-1:** Bản đồ hiển thị kích thước lớn toàn chiều ngang (`height = 560px`) và giới hạn tối đa `1,500` điểm tín hiệu để đảm bảo tốc độ tương tác mượt trên trình duyệt.<br>- **NFR2.1-2:** Chỉ hiển thị bảng thông số kỹ thuật / thực nghiệm mô hình khi người dùng chủ động bật `Chế độ Kỹ thuật`. |

