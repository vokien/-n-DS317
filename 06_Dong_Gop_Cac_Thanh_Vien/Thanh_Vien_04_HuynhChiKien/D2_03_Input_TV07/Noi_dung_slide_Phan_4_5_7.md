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

Nguồn gồm benchmark_5horizons_mean_std.csv và fig3_delta.csv sau cập nhật RTMA Q1–Q4. Engine v2.1, 3 fold, seed 42, 100 và 999. H1 [0,24], H2a (24,48], H2b (48,72], H3 (72,168], H4 trên 168 giờ.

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

## Cập nhật RTMA Q1–Q4 cho Phần 4 và Phần 6

AccTEMPO V2_Enriched_M3_M4 đạt M1 trung bình 0,8188 ± 0,0011, tăng 0,0494 so với bản cũ và cao hơn V1_Prep27_Clean (0,8144).

![AccTEMPO](PNG/fig8_acctempo_diagnostic_plane.png)

Với CatBoost, C2 đạt MAE toàn tập 106,611 giờ và WAPE 71,971%. C3 đạt MAE 21,038 giờ trong 168 giờ cuối. Thứ hạng SHAP Fold 3, seed 42 giữ nguyên.

Hình 3 dùng MAE CatBoost. Với M4, C2 và C3, bốn khoảng đầu lấy trung bình đều các bảng theo fold ở mục 3.2 rồi trừ B0 của benchmark năm khoảng. Riêng H4 dùng GT168_MAE_Mean của cả hai phía trong wape_mase_summary_3seeds.csv. Đây là đối chiếu mô tả giữa các bảng tổng hợp. Các dòng còn lại giữ nguồn benchmark cũ.

![Đợt 24](PNG/Dot24_C3_TPE.png)

Trong 78 cấu hình sau cập nhật RTMA, CatBoost trộn theo mức bất đồng dẫn đầu Fold 1 và 2 với MAE 19,840 và 18,788 giờ. XGBoost trộn hai checkpoint dẫn đầu Fold 3 với 19,679 giờ. Trong nhóm macro_hours, XGBoost sau TPE đạt 19,988, 19,384 và 19,989 giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Ở Đợt 27, CatBoost quantile_log có MAE gộp trong 168 giờ cuối lần lượt là 20,869, 19,696 và 20,272 giờ theo thứ tự Fold 1, 2 và 3.

[Đối chiếu RTMA Q1–Q4](https://github.com/vokien/-n-DS317/blob/0d5463420a625d2da3fa909895362c6f3ae7f066/03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

Đợt 25 là đối chứng trước khi cập nhật RTMA. Lịch sử AIS ba giờ cải thiện nhẹ kết quả CatBoost và LightGBM theo mae_log. Chi tiết physical và ordinal đặt ở phụ lục.
