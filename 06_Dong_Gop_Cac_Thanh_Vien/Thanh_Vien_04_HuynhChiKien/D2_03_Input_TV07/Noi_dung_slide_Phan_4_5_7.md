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

Nguồn: Bảng nhiệt 5 khoảng dùng `benchmark_5horizons_mean_std.csv` (mốc pre-RTMA 2026-12-10, không trộn bảng `09_/10_` mới); phần đối chiếu M4, C0-C3 sau RTMA Q1-Q4 đặt tách riêng ở đáy hình theo bảng `09_/10_` và `combined_3seed_mean_std.csv` (PR #40 / `0d54634`). Engine v2.1, 3 fold, seed 42, 100 và 999. H1 [0,24], H2a (24,48], H2b (48,72], H3 (72,168], H4 trên 168 giờ.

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

## Cập nhật RTMA Q1-Q4 cho Phần 4 và Phần 6

AccTEMPO V2_Enriched_M3_M4 đạt M1 trung bình 0,8188 +/- 0,0011, tăng 0,0494 so với bản cũ (0,7694) và cao hơn V1_Prep27_Clean (0,8144).

![AccTEMPO](PNG/fig8_acctempo_diagnostic_plane.png)

Với CatBoost, C2 đạt MAE toàn tập 106,611 giờ và WAPE 71,971%. C3 đạt MAE 21,038 giờ trong 168 giờ cuối (C3 XGBoost đạt 20,945 giờ). Thứ hạng SHAP Fold 3, seed 42 giữ nguyên (`max |delta mean_abs_shap| = 2,63e-11`).

Hình `fig3.png` giữ nguyên bảng nhiệt 5 khoảng từ `benchmark_5horizons_mean_std.csv` (mốc pre-RTMA 2026-12-10, đánh dấu `(*)` ở M4, C2, C3) và tách riêng phần đối chiếu sau RTMA Q1-Q4 ở đáy hình theo cùng nguồn `09_/10_` và `combined_3seed_mean_std.csv` (PR #40 / `0d54634`), tuyệt đối không trừ chéo hai nguồn tổng hợp khác nhau.

![Đợt 24](PNG/Dot24_C3_TPE.png)

Trong 78 cấu hình Đợt 24 sau cập nhật RTMA Q1-Q4, CatBoost trộn theo mức bất đồng dẫn đầu Fold 1 và 2 với MAE 19,840 và 18,788 giờ (Fold 3 đạt 19,702 giờ). XGBoost trộn hai checkpoint dẫn đầu Fold 3 với 19,679 giờ. Trong nhóm macro_hours, XGBoost sau TPE đạt 19,988, 19,384 và 19,989 giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Ở Đợt 27 sau cập nhật RTMA Q1-Q4, CatBoost quantile_log có MAE gộp trong 168 giờ cuối lần lượt là 20,869, 19,696 và 20,272 giờ theo thứ tự Fold 1, 2 và 3 (`0-24h`: 4,139, 3,383 và 3,295 giờ).

[Đối chiếu RTMA Q1-Q4 đầy đủ Đợt ưu tiên 1 & 2 (PR #40 / 0d54634 và PR #42 / f15adaa / 5bf548d)](../../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

Đợt ưu tiên 2 (PR #42 / `f15adaa`) đã hoàn tất chạy lại trên RTMA Q1-Q4 cho Đợt 16 (54/54 thư mục), Đợt 25 (87/87 notebook) và Đợt 26 (99/99 notebook + 1.836 dòng offline). Ở Đợt 25, `pooled_hours` tiệm cận `macro_hours`, lịch sử AIS 3 giờ (`hist3h`) cải thiện nhẹ `mae_log` cho GBDT (`CatBoost` 21,675 / 20,246 / 20,749 giờ; `LightGBM` 21,641 / 20,568 / 20,771 giờ), còn `physical` (25,078-29,739 giờ) và `ordinal` (20,704-24,631 giờ) đều tăng sai số. Ở Đợt 26 (đối chiếu mở rộng cho TV07), `quantile_log` vượt `c3_mae_log` trên cả 7 mô hình (`CatBoost` Fold 2 đạt 19,696 giờ, `LightGBM` 19,737 giờ, `TFT` 20,294 giờ) và `rf_blend_by_pred` cải thiện nhóm học sâu (`TFT` Fold 2 đạt 19,586 giờ), nhưng không cấu hình nào vượt cấu hình TPE dẫn đầu Đợt 24; các hướng `cal_*`, `weighted`, `soft_gate` và `ols_full` (100,851-152,607 giờ) đều kém hơn và đặt ở Phụ lục.
