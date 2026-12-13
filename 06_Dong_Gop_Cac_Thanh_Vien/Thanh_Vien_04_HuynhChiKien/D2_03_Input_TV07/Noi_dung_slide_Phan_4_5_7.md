# Nội dung thuyết trình của Huỳnh Chí Kiên

DS317.R11, nhóm 03 | TV04 bàn giao TV07

Các số phần 4, 5 và 7 theo phân công TV04. Khi ghép bộ 10 phần, đặt kiến trúc ở phương pháp và các kết quả ablation, SHAP ở phần kết quả. Dùng slide 2 và 5 làm phụ lục nếu cần rút gọn. Lời nói đủ năm trang dài khoảng hai phút.

## Phần 4 | Từ bản tin AIS đến lịch điều độ cảng

Vị trí ghép đề xuất: Dữ liệu và phương pháp.

![Từ bản tin AIS đến lịch điều độ cảng](PNG/architecture_7_components.png)

Nhóm ghép dữ liệu hành trình AIS với thời tiết RTMA. Qua hai lượt xử lý, hệ thống xác định thời điểm cập bến rồi tính thời gian còn lại cho từng bản tin. Từ đó, mô hình dự báo giờ đến để điều độ viên cân nhắc lịch cầu bến.

Nguồn: Kien_Truc_Du_Lieu_Lon_Va_BI.md, mục 1 và 2.

## Phần 4 | Mỗi dự báo gắn với một quan trắc và một cấu hình

Vị trí ghép đề xuất: Phương pháp hoặc phụ lục.

![Mỗi dự báo gắn với một quan trắc và một cấu hình](PNG/star_schema.png)

Mỗi dòng trong bảng trung tâm gắn một quan trắc của chuyến tàu với một cấu hình mô hình. Năm bảng chiều cho phép phân tích sai số theo thời gian, tàu, chuyến và bến, thời tiết hoặc mô hình. Một chuyến có thể tạo nhiều dòng.

Nguồn: Kien_Truc_Du_Lieu_Lon_Va_BI.md, mục 3.

## Phần 5 | M8 giảm sai số ở cả năm khoảng dự báo

Vị trí ghép đề xuất: Kết quả thực nghiệm.

![M8 giảm sai số ở cả năm khoảng dự báo](PNG/fig3.png)

Với CatBoost, số âm cho biết sai số giảm. M8 bổ sung đặc trưng chuỗi thời gian và giảm MAE ở cả năm khoảng. M6 giảm gần 14 giờ ở nhóm trên một tuần nhưng lại tăng sai số trong bốn khoảng đầu. Vì vậy, cần chọn cấu hình theo thời điểm điều độ.

Nguồn: benchmark_5horizons_mean_std.csv và fig3_delta.csv. Engine v2.1, 3 fold, seed 42, 100 và 999. H1 [0,24], H2a (24,48], H2b (48,72], H3 (72,168], H4 trên 168 giờ.

## Phần 7 | Khoảng cách đến bến đứng đầu ở cả hai mô hình

Vị trí ghép đề xuất: Kết quả thực nghiệm và giải thích mô hình.

![Khoảng cách đến bến đứng đầu ở cả hai mô hình](PNG/SHAP_C2_C3.png)

Nhóm dùng Tree SHAP để giải thích gần 3,48 triệu dự báo của quý IV. Khoảng cách đến bến đứng đầu ở cả hai mô hình. C2 dự báo theo giờ, còn C3 dùng thang logarit. Vì vậy, nhóm so sánh thứ hạng giữa hai mô hình và đọc độ lớn trong từng mô hình.

Nguồn: shap_stratified_horizons_C2_catboost.csv và shap_stratified_horizons_C3_xgboost.csv, All, Fold 3, seed 42.

## Phần 7 | Ở C3, đặc trưng đứng thứ hai thay đổi sau 48 giờ

Vị trí ghép đề xuất: Kết quả thực nghiệm hoặc phụ lục.

![Ở C3, đặc trưng đứng thứ hai thay đổi sau 48 giờ](PNG/SHAP_5_khoang.png)

Trong 48 giờ cuối, logarit khoảng cách đứng thứ hai ở C3. Khi còn hơn 48 giờ, vị trí này thuộc về thời gian ước tính từ chuyển động của tàu. Vì thế, để giải thích một dự báo xa bến, nhóm xem cả tốc độ lẫn quãng đường còn lại.

Nguồn: Kết quả Tree SHAP theo năm khoảng, Fold 3, seed 42. Màu sắc dùng thang riêng cho từng mô hình.
