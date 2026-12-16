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

Với CatBoost, M8 giảm MAE trung bình ở cả năm khoảng. Tại H2b, MAE giảm cả 9 lượt nhưng chỉ 7 lượt đạt ý nghĩa sau Holm. Xét cả 7 mô hình trên toàn tập, 5 mô hình đạt ý nghĩa cả 9 lượt và cả 5 có MAE trung bình giảm. Kiểm định Wilcoxon hai phía cho biết có khác biệt, còn dấu của chênh lệch cho biết chiều thay đổi. M6 giảm gần 14 giờ ở nhóm trên một tuần nhưng tăng sai số trong bốn khoảng đầu.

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

## Phần 6 bổ sung cho TV07 · Đợt 24 và 25
[PowerPoint](Dot24_C3_TPE.pptx) · [PDF](Dot24_C3_TPE.pdf)

![MAE Đợt 24](PNG/Dot24_C3_TPE.png)

**Hình Đợt 24. Sai số dự báo thời gian cập cảng của bảy mô hình C3 trong 168 giờ cuối.** Mỗi ô là MAE gộp theo giờ trên tập Eval của một fold, tổng hợp ba seed 42, 100 và 999. Giá trị nhỏ hơn cho biết sai số thấp hơn. F1–F3 là ba fold. Màu xanh đậm đánh dấu MAE thấp nhất trong từng fold.

Với một checkpoint chọn theo `macro_hours`, XGBoost sau TPE dẫn đầu cả ba fold với MAE lần lượt là 20,022, 19,382 và 19,989 giờ. Khi trộn theo mức bất đồng giữa các checkpoint, CatBoost đạt MAE thấp nhất ở Fold 1 và 2 với 19,840 và 18,671 giờ. Ở Fold 3, XGBoost trộn hai checkpoint đạt 19,646 giờ, thấp hơn CatBoost trộn theo bất đồng 0,044 giờ. Các chênh lệch này mô tả kết quả Eval. TV01 và TV02 sẽ chốt cấu hình triển khai.

Đợt 25 cho kết quả gần nhau giữa `pooled_hours` và `macro_hours`. Khi chọn mốc theo `mae_log`, lịch sử AIS ba giờ giúp CatBoost giảm MAE ở Fold 3 từ 20,998 xuống 20,749 giờ và LightGBM từ 20,923 xuống 20,771 giờ. Hai hướng `physical` và `ordinal` chưa cho thấy lợi ích đủ rõ để ưu tiên triển khai.

Nguồn gồm [Đợt 24](https://github.com/vokien/-n-DS317/blob/3e5e06c5e467f3365dc7cf8874002545481cfe02/02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md), [TPE](https://github.com/vokien/-n-DS317/blob/3e5e06c5e467f3365dc7cf8874002545481cfe02/02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/stage2_tpe/tong_hop_best_params.md) và [Đợt 25](https://github.com/vokien/-n-DS317/blob/3e5e06c5e467f3365dc7cf8874002545481cfe02/02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md). Mốc XGBoost mặc định lấy từ Đợt 25.
