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

*Nguồn: benchmark_5horizons_mean_std.csv và benchmark_5horizons_wilcoxon_holm.csv, chế độ MAE_abs_err.*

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

*Nguồn: benchmark_5horizons_mean_std.csv và benchmark_5horizons_wilcoxon_holm.csv. Giá trị âm trên hình biểu thị MAE giảm.*

## 5.4. M4 và giá trị của dữ liệu khí tượng RTMA

Cấu hình RTMA_32 kết hợp dữ liệu AIS với nhiệt độ, áp suất, tầm nhìn, gió và các thành phần gió theo hướng chuyển động. Nhóm so sánh RTMA_32 với B0 trên cùng thuật toán để tách ảnh hưởng của việc bổ sung thông tin khí tượng.

**Bảng 5.4. MAE toàn tập khi bổ sung RTMA (giờ)**

| Mô hình | B0 | RTMA_32 | Chênh lệch |
| --- | --- | --- | --- |
| Bi-LSTM | 110,246 | 111,033 | 0,787 |
| CatBoost | 109,375 | 109,002 | -0,373 |
| LightGBM | 109,206 | 108,886 | -0,320 |
| PatchTST | 110,816 | 111,199 | 0,383 |
| ST-GNN | 110,379 | 109,580 | -0,799 |
| TFT | 110,833 | 107,660 | -3,173 |
| XGBoost | 109,324 | 109,243 | -0,081 |

MAE toàn tập giảm ở 5/7 mô hình. TFT có mức giảm lớn nhất, 3,173 giờ. Độ lệch chuẩn MAE giữa các lượt của TFT cũng giảm từ 3,765 xuống 0,733 giờ. Trong khi đó, Bi-LSTM và PatchTST có MAE cao hơn khi thêm RTMA.

**Bảng 5.5. Hiệu quả của RTMA theo thời gian còn lại (giờ)**

| Cấu hình | All | H1 | H2a | H2b | H3 | H4 |
| --- | --- | --- | --- | --- | --- | --- |
| TFT B0 | 110,833 | 6,488 | 16,903 | 30,706 | 62,475 | 436,842 |
| TFT M4 | 107,660 | 9,882 | 17,892 | 30,083 | 58,223 | 419,995 |
| CatBoost B0 | 109,375 | 6,956 | 17,261 | 30,060 | 61,484 | 430,081 |
| CatBoost M4 | 109,002 | 7,075 | 16,944 | 29,688 | 60,804 | 429,107 |

Ở TFT, mức giảm 16,847 giờ tại H4 tương phản với mức tăng 3,394 giờ tại H1. Khi chỉ xét LE_168h, MAE tăng từ 24,411 lên 25,062 giờ. Do đó, mức giảm MAE toàn tập của TFT chủ yếu gắn với các chuyến còn trên một tuần.

Ở CatBoost, RTMA giúp giảm sai số từ H2a đến H4 nhưng làm tăng khoảng 7 phút tại H1. Hai kết quả cùng cho thấy lợi ích của dữ liệu khí tượng phụ thuộc vào thời điểm ra quyết định. Với kế hoạch điều tàu lai trong ngày, nên ưu tiên chỉ số H1 khi lựa chọn cấu hình.

*Nguồn: benchmark_5horizons_mean_std.csv, các cột MAE_hours_mean và MAE_hours_std. Chênh lệch bằng MAE của RTMA_32 trừ MAE của B0.*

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

*Nguồn: Bảng 5.6 dùng enrichment_3seed_mean_std.csv của nhánh 10. Bảng 5.7 dùng benchmark_5horizons_wilcoxon_runs.csv và benchmark_5horizons_wilcoxon_holm.csv. Cột Holm đếm số lượt có p hiệu chỉnh dưới 0,05 ở cấp chuyến.*

## 5.9. Giải thích dự báo bằng Tree SHAP

### 5.9.1. Xếp hạng đặc trưng trên toàn bộ quý IV

Nhóm phân tích C2 CatBoost và C3 XGBoost trên 3.477.993 bản ghi Q4 của Fold 3, seed 42. Với mỗi bản ghi, tổng các giá trị SHAP cộng với giá trị cơ sở tái tạo đầu ra của mô hình. Sai lệch cộng tính tối đa lần lượt là 2,16 × 10⁻¹² và 1,15 × 10⁻⁵ trên thang đo tương ứng.

Nhóm xếp hạng đặc trưng theo trung bình trị tuyệt đối của giá trị SHAP. C2 dự báo trực tiếp theo giờ, còn C3 dự báo trên thang log1p của thời gian. Vì vậy, khi đối chiếu hai mô hình, nhóm xét thứ hạng và chiều tác động trong từng mô hình.

![Hình 5.2. Năm đặc trưng có đóng góp tuyệt đối lớn nhất ở mỗi mô hình](Hinh/SHAP_C2_C3.png)

**Hình 5.2. Năm đặc trưng có đóng góp tuyệt đối lớn nhất ở mỗi mô hình**

Khoảng cách đến bến đứng đầu ở cả hai mô hình. Với C2, mức đóng góp tuyệt đối trung bình của Dist_To_Berth_NM là 22,016 giờ. Ở C3, eta_kinematic_prior xếp thứ hai, vượt log_dist_to_berth. Cả ba biến đều liên quan đến quãng đường, nên thứ hạng phản ánh cách mô hình phân bổ đóng góp giữa các biến có liên hệ với nhau.

Khi chạy lại trên Q4, MAE của C2 là 101,644 giờ trên toàn tập và 22,351 giờ trong phạm vi 168 giờ. C3 đạt lần lượt 102,562 và 20,798 giờ. C2 có lợi thế trên toàn tập, còn C3 có sai số thấp hơn trong tuần cuối trước khi tàu cập bến.

*Nguồn: Kết quả Tree SHAP của C2 CatBoost và C3 XGBoost, Fold 3, seed 42. MAE khi chạy lại lệch lần lượt 0,0202 và 0,0015 giờ so với giá trị lưu cùng mô hình.*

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
