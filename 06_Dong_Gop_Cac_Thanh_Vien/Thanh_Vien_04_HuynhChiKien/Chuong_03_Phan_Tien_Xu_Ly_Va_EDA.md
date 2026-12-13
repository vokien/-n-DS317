## 3.5. Tiền xử lý dữ liệu và kiểm soát rò rỉ thông tin

Mỗi bản tin AIS mô tả trạng thái của tàu tại một thời điểm. Để dự báo thời gian còn lại đến bến, nhóm cần xác định đúng lần cập bến tiếp theo và chỉ dùng thông tin đã có tại thời điểm quan sát. Kết quả kiểm kê ở các mục trước cho thấy cần xử lý riêng bản tin trùng, giá trị thiếu và khác biệt giữa các quý.

### 3.5.1. Tạo nhãn và chuẩn hóa dữ liệu theo quý

Ở lượt quét đầu, nhóm nhận diện các bản tin có trạng thái buộc bến (status = 5) và tốc độ trên mặt đất (SOG) dưới 0,5 hải lý/giờ. Nhóm gộp các bản tin thuộc cùng lần cập bến để tránh tách một lần dừng thành nhiều chuyến. Ở lượt thứ hai, nhóm dùng merge_asof để ghép bản tin với sự kiện cập bến kế tiếp của cùng tàu.

Nhãn Target_Hours bằng số giây từ thời điểm ghi nhận bản tin (base_date_time) đến thời điểm cập bến thực tế (ata_time), chia cho 3.600. Ví dụ, tàu phát bản tin lúc 08 giờ và cập bến lúc 14 giờ 30 cùng ngày thì nhãn bằng 6,5 giờ. Khi suy luận, mô hình không nhận ata_time, Target_Hours hay mã định danh chuyến làm biến đầu vào.

**Bảng 3.7. Các quyết định tiền xử lý theo vấn đề quan sát được**

| Phát hiện | Hành động | Lý do |
| --- | --- | --- |
| Bản tin lặp | Khử trùng theo mã tàu và thời điểm trong từng quý. | Tránh tăng trọng số của một lần quan sát. |
| Góc 359° và 1° gần nhau | Biểu diễn hướng di chuyển và hướng mũi bằng sin và cos. | Giữ tính liên tục khi góc đi qua 0°. |
| Q1 đã được điền khuyết trước khi chia tập | Bật RECOVER_Q1_RAW_NANS = True và dùng RAW_18 để phục hồi trạng thái thiếu ban đầu. | Tránh dùng thống kê tính trên cả Q1 để điền cho tập huấn luyện. |

### 3.5.2. Chia tập theo thời gian và theo chuyến

Ba lượt đánh giá mở rộng lần lượt dùng Q1 để dự báo Q2, Q1-Q2 để dự báo Q3 và Q1-Q3 để dự báo Q4. Trong phần lịch sử của mỗi lượt, nhóm sắp xếp các chuyến theo thời điểm cập bến. Khoảng 80% chuyến đầu dùng để huấn luyện, 10% tiếp theo để dừng sớm và 10% cuối để hiệu chỉnh khoảng dự báo. Các bản tin cùng trip_id thuộc cùng một tập con. Quý kế tiếp được giữ riêng để đánh giá.

## 3.6. Xử lý ngoại lai, điền khuyết và tạo đặc trưng

### 3.6.1. M1 - Kiểm tra tính hợp lý của hành trình

Một lần nhảy tọa độ có thể tạo ra tốc độ dịch chuyển rất lớn dù SOG thay đổi ít. M1-A đánh dấu bước dịch chuyển vượt 45 hải lý/giờ trong cửa sổ tối đa 60 phút. M1-B còn xét trường hợp tốc độ dịch chuyển vượt 30 hải lý/giờ và cao hơn SOG lớn nhất của hai bản tin trên 20 hải lý/giờ.

Bộ lọc chung giữ SOG từ 1 đến 40 hải lý/giờ, loại trạng thái 1 và 5, yêu cầu nhãn hữu hạn, dương và giới hạn khoảng cách đến bến ở 1.800 hải lý với tàu dầu, 2.300 hải lý với tàu hàng. Riêng tập huấn luyện và dừng sớm, nhóm yêu cầu tỷ số khoảng cách trên Target_Hours đạt ít nhất 1,62 hải lý/giờ. Áp ngưỡng này cho tập hiệu chỉnh hoặc đánh giá sẽ loại một số chuyến kéo dài dựa trên chính kết quả cần dự báo.

### 3.6.2. M2 - Điền khuyết theo thông tin sẵn có

M2 học tham số điền khuyết trên tập huấn luyện rồi áp dụng cho các tập còn lại. So với phương án cơ sở V0, V1 tận dụng thông tin giữa hai góc hướng, V2 điền theo thời gian và V3 ràng buộc chiều rộng thân tàu tối đa bằng 35% chiều dài. V4 kết hợp cả ba cách.

V2 và V4 sắp xếp bản tin theo thời gian trong từng chuyến. Phép ffill chuyển giá trị SOG hoặc thành phần sin, cos đã quan sát sang tối đa sáu bản tin thiếu liên tiếp. Nếu tàu giảm tốc sau đoạn mất tín hiệu, việc lấy tốc độ ở cuối đoạn để điền ngược sẽ đưa thông tin tương lai vào dự báo.

### 3.6.3. M3 - Biểu diễn chuyển động hướng về bến

**Bảng 3.8. Năm nhóm đặc trưng hàng hải của M3**

| Nhóm | Đặc trưng và ý nghĩa |
| --- | --- |
| G1. Hướng tiếp cận | Tách SOG thành vận tốc hướng về bến và vận tốc ngang để phân biệt đi thẳng với đi lệch hướng. |
| G2. Hình học tàu | Kết hợp chiều dài, chiều rộng và mớn nước để mô tả hình dáng thân tàu và diện tích tiếp nước ước tính. |
| G3. Thời gian động học | Chia khoảng cách (hải lý) cho SOG với mẫu số tối thiểu 0,5. Giới hạn kết quả trong khoảng 0 đến 1.000 giờ. |
| G4. Sai phân | Đo biến thiên tốc độ, góc quay và tốc độ giảm khoảng cách giữa hai bản tin liên tiếp cùng chuyến. |
| G5. Thống kê trượt | Tính trung bình và độ lệch chuẩn của SOG qua bản tin hiện tại và tối đa hai bản tin trước trong chuyến. |

## 3.7. Phân tích khám phá dữ liệu

### 3.7.1. Mật độ quan sát và khoảng cách đến bến

![Số bản ghi AIS theo tháng trước và sau xử lý](EDA/eda01.png)

**Hình 3.1. Số bản ghi AIS theo tháng trước và sau xử lý**

Trong PREP_27, tháng 5 có 10,72 triệu bản ghi, gần gấp đôi tháng 2 với 5,48 triệu. Nếu tính MAE trên từng bản tin, tháng 5 có trọng số lớn hơn. Vì vậy, nhóm cần đối chiếu thêm kết quả theo quý và theo chuyến khi đánh giá độ ổn định.

![Thời gian còn lại theo khoảng cách đến bến](EDA/eda02.png)

**Hình 3.2. Thời gian còn lại theo khoảng cách đến bến**

Trong mẫu 320.000 bản ghi PREP_27, nhóm cách bến dưới 25 hải lý có trung vị 2,92 giờ nhưng trung bình tới 58,45 giờ. Một số quan sát kéo dài làm tăng trung bình. Khi điều phối tàu gần cảng, cần xét thêm hướng tiếp cận và diễn biến tốc độ thay vì chỉ quy đổi khoảng cách thành thời gian.

### 3.7.2. Cơ cấu loại tàu và trạng thái hành hải

![Tỷ trọng bản ghi theo mã loại tàu](EDA/eda03.png)

**Hình 3.3. Tỷ trọng bản ghi theo mã loại tàu**

Hai mã 70 và 80 chiếm 73,64% bản ghi PREP_27. Riêng mã 70 giảm từ 50,55% xuống 47,84% sau xử lý. Tỷ trọng này phản ánh số bản tin, nên một tàu phát tin thường xuyên có thể đóng góp nhiều lần. Cần kiểm tra sai số riêng ở những mã ít gặp trước khi áp dụng cùng một mức đệm thời gian cho mọi loại tàu.

![Cơ cấu trạng thái AIS trong RAW_18 và PREP_27](EDA/eda04.png)

**Hình 3.4. Cơ cấu trạng thái AIS trong RAW_18 và PREP_27**

Tỷ lệ bản ghi mang mã 0 tăng từ 58,98% lên 98,67%. Hai mã 1 và 5 lần lượt chiếm 15,57% và 23,63% ở RAW_18 rồi về 0% ở PREP_27. Kết quả này phù hợp với quy tắc loại bản tin neo và buộc bến. Hiệu năng trên PREP_27 vì thế chủ yếu phản ánh giai đoạn tàu đang di chuyển.

### 3.7.3. Thời gian dự báo và mức độ đầy đủ theo quý

![Phân bố Target_Hours theo năm khoảng thời gian](EDA/eda05.png)

**Hình 3.5. Phân bố Target_Hours theo năm khoảng thời gian**

Trong 96.998.859 bản ghi PREP_27, nhóm H1 chiếm 35,9% và H4 chiếm 18,8%. Riêng H4 tăng từ 8,88% ở Q1 lên 21,62% ở Q2. Với cơ cấu này, MAE chung có thể thay đổi ngay cả khi sai số trong từng khoảng giữ nguyên. Chương 5 vì vậy cần trình bày riêng H1, H2a, H2b, H3 và H4 bên cạnh các tầng All, LE_168h và GT_168h.

![Tỷ lệ bản ghi thiếu ít nhất một trường theo quý](EDA/eda06.png)

**Hình 3.6. Tỷ lệ bản ghi thiếu ít nhất một trường theo quý**

Tỷ lệ thiếu bằng 100% trừ độ đầy đủ cấp bản ghi theo DAMA. Q1 giảm từ 4,65% xuống 0,46%, còn Q3 có tỷ lệ sau xử lý cao nhất (3,90%). Hai phiên bản khác nhau về số dòng và số trường. Chênh lệch phản ánh cả quá trình lọc và biến đổi dữ liệu, nên cần đánh giá riêng tác động của M2 bằng thực nghiệm đối chứng.

Nguồn hình 3.1-3.4 là các bảng thống kê tháng, khoảng cách, loại tàu và trạng thái của DS317_02. Hình 3.5-3.6 dùng kết quả CPU01_EDA trên PREP_27 và bảng DAMA theo quý năm 2025.
