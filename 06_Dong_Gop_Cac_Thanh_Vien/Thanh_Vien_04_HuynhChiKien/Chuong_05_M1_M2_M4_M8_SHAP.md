## 5.2. Tác động của lọc ngoại lai và điền khuyết

Với Bi-LSTM, bộ lọc M1-B giảm sai số ở giai đoạn cận bến, còn phương án điền khuyết kết hợp V4 lại làm tăng sai số ở giai đoạn này. Hai cấu hình đều giảm sai số trung bình toàn tập. Sự khác biệt cho thấy lựa chọn theo MAE toàn tập có thể không phù hợp với quyết định điều độ trong 24 giờ cuối.

Các bảng dưới đây dùng MAE tính bằng giờ, trung bình qua ba fold và ba seed 42, 100, 999 của Engine v2.1. Năm khoảng thời gian còn lại gồm H1 [0,24], H2a (24,48], H2b (48,72], H3 (72,168] và H4 trên 168 giờ. All bao gồm toàn bộ mẫu. LE_168h gộp bốn khoảng đầu, còn GT_168h trùng H4.

### 5.2.1. M1 và sai số do bước nhảy tọa độ

**Bảng 5.2. MAE của Bi-LSTM theo bộ lọc quỹ đạo (giờ)**

| Cấu hình | All | H1 | H2a | H2b | H3 | H4 |
| --- | --- | --- | --- | --- | --- | --- |
| B0 | 110,246 | 6,265 | 17,367 | 29,607 | 62,485 | 434,619 |
| M1-A | 109,759 | 6,144 | 17,805 | 30,459 | 62,853 | 431,427 |
| M1-B | 109,604 | 5,890 | 17,518 | 30,335 | 62,525 | 431,663 |

M1-A kiểm tra tốc độ suy từ hai vị trí liên tiếp. M1-B đối chiếu thêm tốc độ tàu báo qua AIS. Ở H1, M1-B giảm MAE từ 6,265 xuống 5,890 giờ, tương đương khoảng 22,5 phút. Ở H2b, MAE lại tăng 0,728 giờ. Cả hai bộ lọc đều giảm sai số tại H4, nơi MAE của B0 vượt 434 giờ.

M1-B giữ trung bình khoảng 3,481 triệu dòng mỗi lượt, trong khi B0 có 3,494 triệu dòng. Khi chỉ so sánh các bản ghi chung, mức giảm MAE trung bình của M1-B so với B0 là 0,617 giờ. Kiểm định Wilcoxon ở cấp chuyến đạt ý nghĩa sau hiệu chỉnh Holm trong 6/9 lượt với ngưỡng 0,05. Đây là bằng chứng về mức cải thiện có giới hạn giữa các lần chạy.

Kết quả còn phụ thuộc thuật toán. Với CatBoost, M1-B làm MAE toàn tập tăng từ 109,375 lên 109,569 giờ. Do đó, khi đánh giá một quy tắc lọc, nhóm cần theo dõi đồng thời số bản ghi giữ lại và sai số trên cùng tập quan sát.

*Nguồn: benchmark_5horizons_mean_std.csv và benchmark_5horizons_wilcoxon_holm.csv (mốc nguồn pre-RTMA 2026-12-10; M1 không dùng RTMA), chế độ MAE_abs_err.*

### 5.2.2. M2 và lựa chọn phương án điền khuyết

V0 là phương án cơ sở. V1 dùng thông tin chéo giữa góc hướng đi và hướng mũi tàu. V2 chuyển giá trị gần nhất về phía trước trong cùng chuyến, tối đa sáu bản tin liên tiếp. V3 ràng buộc hình học thân tàu. V4 kết hợp cả ba cơ chế.

**Bảng 5.3. MAE của Bi-LSTM theo phương án điền khuyết (giờ)**

| Cấu hình | All | H1 | H2a | H2b | H3 | H4 |
| --- | --- | --- | --- | --- | --- | --- |
| V0 | 110,246 | 6,265 | 17,367 | 29,607 | 62,485 | 434,619 |
| V1 | 110,283 | 6,446 | 17,680 | 29,071 | 62,030 | 434,912 |
| V2 | 110,030 | 6,453 | 17,371 | 29,342 | 62,103 | 433,731 |
| V3 | 110,632 | 6,379 | 17,553 | 30,188 | 62,823 | 435,588 |
| V4 | 109,801 | 6,693 | 17,855 | 29,531 | 62,147 | 431,682 |

V4 đạt MAE toàn tập thấp nhất trong năm phương án. Tại H4, sai số giảm 2,937 giờ so với V0. Tuy nhiên, ở H1 và H2a, sai số tăng lần lượt 0,428 và 0,488 giờ. Phần cải thiện ở các chuyến còn xa bến có thể che khuất mức giảm độ chính xác trong hai ngày cuối.

![Hình 5.1. Mức thay đổi MAE của Bi-LSTM so với V0](Hinh/M2_BiLSTM.png)

**Hình 5.1. Mức thay đổi MAE của Bi-LSTM so với V0**

Nếu giới hạn bài toán trong 168 giờ, V2 đạt 24,230 giờ, thấp hơn V0 (24,267 giờ) và V4 (24,476 giờ). Chênh lệch V2 và V0 chỉ khoảng 2,2 phút. Với V4, kiểm định ghép cặp trên All đạt ý nghĩa trong 5/9 lượt sau Holm. Khi ưu tiên H1, V0 vẫn có MAE thấp nhất trong nhóm phương án M2 của Bi-LSTM.

*Nguồn: benchmark_5horizons_mean_std.csv và benchmark_5horizons_wilcoxon_holm.csv (mốc nguồn pre-RTMA 2026-12-10; M2 không dùng RTMA). Giá trị âm trên hình biểu thị MAE giảm.*

## 5.4. M4 và giá trị của dữ liệu khí tượng RTMA

Nhóm đánh giá lại M4 với dữ liệu khí tượng RTMA tách theo quý từ Q1 đến Q4. Bảng 5.4 giữ nguyên cấu hình RTMA_32 và so sánh hai phiên bản dữ liệu. Chênh lệch dương cho biết sai số tăng sau cập nhật.

**Bảng 5.4. MAE toàn tập của M4 trước và sau cập nhật RTMA (giờ)**

| Mô hình | Trước | Sau | Sau - trước |
| --- | --- | --- | --- |
| XGBoost | 109,250 | 109,496 | +0,246 |
| CatBoost | 109,220 | 109,375 | +0,154 |
| LightGBM | 108,886 | 109,434 | +0,548 |
| Bi-LSTM | 111,033 | 110,837 | -0,196 |
| TFT | 107,660 | 111,673 | +4,013 |
| PatchTST | 111,199 | 111,504 | +0,306 |
| ST-GNN | 109,580 | 111,507 | +1,928 |

MAE tăng ở 6/7 mô hình. TFT tăng mạnh nhất, từ 107,660 lên 111,673 giờ. Riêng Bi-LSTM giảm 0,196 giờ. Trong phạm vi 168 giờ, MAE của TFT tăng 0,207 giờ, từ 25,062 lên 25,269 giờ.

**Bảng 5.5. Kết quả M4, C2 và C3 sau cập nhật RTMA**

| Cấu hình | All | ≤168 h | >168 h | WAPE (%) | MASE | Biến |
| --- | --- | --- | --- | --- | --- | --- |
| CatBoost M4 | 109,375 | 24,243 | 430,566 | 73,837 | 0,840 | 32 |
| CatBoost C2 | 106,611 | 23,397 | 420,653 | 71,971 | 0,819 | 57 |
| CatBoost C3 | 107,005 | 21,038 | 431,411 | 72,237 | 0,822 | 57 |
| XGBoost C3 | 107,167 | 20,945 | 432,525 | 72,346 | 0,823 | 57 |

Ba cột đầu sau tên cấu hình là MAE theo giờ. WAPE và MASE dùng toàn tập, với MASE tính theo trung vị chung. Cột cuối ghi số biến đầu vào. Với CatBoost, C2 có MAE toàn tập thấp hơn C3, nhưng C3 giảm sai số từ 23,397 xuống 21,038 giờ trong 168 giờ cuối.

Trong cả bảy mô hình, C2 XGBoost có MAE toàn tập thấp nhất trong nhóm C2 (106,599 giờ). Ở nhóm C3, XGBoost đạt MAE thấp nhất trong 168 giờ cuối (20,945 giờ). Chênh lệch giữa các cấu hình kết hợp phản ánh nhiều thay đổi cùng lúc, nên không thể quy riêng cho thời tiết.

Nguồn dữ liệu gồm So_Sanh_Truoc_Sau_RTMA_q1_q4.md (mục 3.1, đã đồng bộ sau RTMA q1-q4 tại PR #40 / 0d54634 và PR #42 / 5bf548d) và wape_mase_summary_3seeds.csv. Nhóm tính chênh lệch trước khi làm tròn.

## 5.8. M8 và đóng góp của đặc trưng làm giàu

Nhóm dùng CatBoost để so sánh năm cấu hình trên cùng quy trình thực nghiệm làm giàu. EXP0 sử dụng 20 biến gốc. EXP1 bổ sung kết quả gom cụm và phát hiện ngoại lai (C8). EXP2 thêm năm biến chuỗi thời gian (C10). EXP3 kết hợp các nhóm đặc trưng, còn EXP4 áp dụng thêm bước làm sạch trên tập huấn luyện.

**Bảng 5.6. Kết quả CatBoost trong thực nghiệm làm giàu**

| Cấu hình | Số biến | MAE All | ≤168 giờ | >168 giờ | Lệch ≤3 giờ |
| --- | --- | --- | --- | --- | --- |
| EXP0 | 20 | 109,179 | 24,432 | 428,856 | 14,575% |
| EXP1 | 36 | 109,336 | 24,397 | 429,767 | 14,393% |
| EXP2 | 25 | 107,265 | 23,616 | 422,841 | 14,985% |
| EXP3 | 50 | 107,544 | 23,725 | 423,786 | 14,917% |
| EXP4 | 50 | 107,392 | 23,614 | 423,468 | 14,932% |

EXP2 giảm MAE toàn tập 1,914 giờ so với EXP0 và tăng tỷ lệ dự báo lệch tối đa ba giờ từ 14,575% lên 14,985%. EXP4 có MAE thấp nhất ở nhóm ≤168 giờ, nhưng chỉ thấp hơn EXP2 khoảng 9 giây. EXP2 dùng 25 biến, bằng một nửa số biến của EXP4.

**Bảng 5.7. MAE ghép cặp của CatBoost trên benchmark (giờ)**

| Khoảng | B0 | EXP2 | Giảm MAE | Lượt giảm | Holm |
| --- | --- | --- | --- | --- | --- |
| All | 109,375 | 107,287 | 2,088 | 9/9 | 9/9 |
| H1 | 6,956 | 6,730 | 0,226 | 8/9 | 7/9 |
| H2a | 17,261 | 16,995 | 0,265 | 7/9 | 7/9 |
| H2b | 30,060 | 29,104 | 0,956 | 9/9 | 7/9 |
| H3 | 61,484 | 59,516 | 1,968 | 9/9 | 9/9 |
| H4 | 430,081 | 422,780 | 7,301 | 9/9 | 9/9 |

Bảng 5.7 so sánh CatBoost trên các bản ghi chung của B0 và EXP2. Trên All, MAE giảm 1,91%. Tại H2b, MAE giảm cả 9 lượt nhưng chỉ 7 lượt đạt ý nghĩa sau Holm. Tại H4, MAE giảm 7,301 giờ nhưng vẫn còn 422,780 giờ.

Kiểm định Wilcoxon hai phía cho biết hai cấu hình có khác biệt. Để xác định chiều thay đổi, nhóm tính Delta_Mean bằng giá trị trung bình của EXP2 trừ B0. Trên All, 5/7 mô hình có MAE khác biệt có ý nghĩa cả 9 lượt và cả 5 đều giảm trung bình. Với Winkler_90 tại H4, 5/7 mô hình đạt ý nghĩa cả 9 lượt nhưng chỉ 3 trong số đó có điểm trung bình thấp hơn. Để đếm lượt giảm, nhóm xét dấu Delta của từng lượt.

*Nguồn: Bảng 5.6 dùng enrichment_3seed_mean_std.csv của nhánh 10. Bảng 5.7 dùng benchmark_5horizons_wilcoxon_runs.csv và benchmark_5horizons_wilcoxon_holm.csv (mốc nguồn pre-RTMA 2026-12-10; M8 không dùng RTMA). Cột Holm đếm số lượt có p hiệu chỉnh dưới 0,05 ở cấp chuyến.*

## 5.9. Giải thích dự báo bằng Tree SHAP

### 5.9.1. Xếp hạng đặc trưng trên toàn bộ quý IV

Nhóm phân tích C2 CatBoost và C3 XGBoost trên 3.477.993 bản ghi Q4 của Fold 3, seed 42. Với mỗi bản ghi, tổng các giá trị SHAP cộng với giá trị cơ sở tái tạo đầu ra của mô hình. Sai lệch cộng tính tối đa lần lượt là 2,16 × 10⁻¹² và 1,15 × 10⁻⁵ trên thang đo tương ứng.

Nhóm xếp hạng đặc trưng theo trung bình trị tuyệt đối của giá trị SHAP. C2 dự báo trực tiếp theo giờ, còn C3 dự báo trên thang log1p của thời gian. Vì vậy, khi đối chiếu hai mô hình, nhóm xét thứ hạng và chiều tác động trong từng mô hình.

![Hình 5.2. Năm đặc trưng có đóng góp tuyệt đối lớn nhất ở mỗi mô hình](Hinh/SHAP_C2_C3.png)

**Hình 5.2. Năm đặc trưng có đóng góp tuyệt đối lớn nhất ở mỗi mô hình**

Khoảng cách đến bến đứng đầu ở cả hai mô hình. Với C2, mức đóng góp tuyệt đối trung bình của Dist_To_Berth_NM là 22,016 giờ. Ở C3, eta_kinematic_prior xếp thứ hai, vượt log_dist_to_berth. Cả ba biến đều liên quan đến quãng đường, nên thứ hạng phản ánh cách mô hình phân bổ đóng góp giữa các biến có liên hệ với nhau.

Ở Fold 3, seed 42, bảng time_group_4horizons_fold3_seed42.csv ghi nhận C3 XGBoost đạt MAE 102,563 giờ trên toàn tập và 20,798 giờ trong 168 giờ cuối. Đây là kết quả riêng của quý IV.

Theo mục 4.2 của báo cáo đối chiếu RTMA, thứ hạng SHAP không đổi ở Fold 3, seed 42. Chênh lệch tuyệt đối lớn nhất của mean_abs_shap là 2,63 × 10⁻¹¹.

### 5.9.2. Đóng góp của khoảng cách theo thời gian còn lại

Khoảng cách đến bến đứng đầu cả năm khoảng theo trung bình trị tuyệt đối của SHAP. Bảng 5.8 trình bày thêm trung bình có dấu để xác định đặc trưng này đẩy dự báo lên hay xuống so với giá trị cơ sở của mỗi mô hình.

**Bảng 5.8. SHAP của Dist_To_Berth_NM theo thời gian còn lại**

| Khoảng | Số bản ghi | C2 Độ lớn | C2 Có dấu | C3 Độ lớn | C3 Có dấu |
| --- | --- | --- | --- | --- | --- |
| H1 | 1.178.974 | 20,156 | -20,105 | 0,462 | -0,437 |
| H2a | 581.521 | 13,120 | -7,049 | 0,256 | -0,010 |
| H2b | 376.401 | 18,100 | 0,663 | 0,317 | 0,079 |
| H3 | 654.869 | 26,644 | 9,036 | 0,386 | 0,144 |
| H4 | 686.228 | 30,483 | 7,429 | 0,403 | 0,105 |

*Nguồn: Độ lớn là trung bình |SHAP|. Cột có dấu là trung bình SHAP. C2 dùng giờ, C3 dùng log1p(giờ). Mỗi dòng dữ liệu thuộc đúng một khoảng.*

Từ H2a sang H2b, đóng góp trung bình có dấu của khoảng cách thay đổi từ -7,049 lên +0,663 giờ ở C2 và từ -0,010 lên +0,079 ở C3. Tại H2b, độ lớn trung bình ở C2 vẫn đạt 18,100 giờ. Các đóng góp trái dấu bù trừ nhau khi lấy trung bình, nên giá trị gần 0 có thể đi cùng ảnh hưởng lớn trên từng bản tin.

![Hình 5.3. Độ lớn SHAP trung bình của bốn đặc trưng theo từng khoảng](Hinh/SHAP_5_khoang.png)

**Hình 5.3. Độ lớn SHAP trung bình của bốn đặc trưng theo từng khoảng**

Màu đậm chỉ mức đóng góp lớn hơn trong từng biểu đồ. Với C3, logarit khoảng cách đứng thứ hai ở H1 và H2a. Từ H2b đến H4, ước tính thời gian theo động học (eta_kinematic_prior) thay thế vị trí này. Do đó, khi giải thích dự báo từ trên 48 giờ, cần xem cả tốc độ và khoảng cách đến bến.

*Nguồn: Hai bảng shap_stratified_horizons_C2_catboost.csv và shap_stratified_horizons_C3_xgboost.csv của lần chạy phân tầng Q4.*
