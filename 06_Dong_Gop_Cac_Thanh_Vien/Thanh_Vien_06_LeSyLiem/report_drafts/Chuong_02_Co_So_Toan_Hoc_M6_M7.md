# Chương 2: Cơ sở Toán học về Mô hình, Hàm Mất mát, Conformal Prediction và Kiểm định Thống kê

Chương 2 trình bày ngắn gọn nền tảng toán học đứng sau hệ thống dự báo thời gian tàu cập cảng của đề tài Nhóm 03 (lớp DS317.R11). Nội dung đi từ bài toán hồi quy và quy ước dấu sai số, bảng tóm tắt 7 mô hình học máy/học sâu cùng mô hình nền tuyến tính, biến đổi mục tiêu `log1p` và hàm phân vị, hàm mất mát bất đối xứng `M6`, khoảng dự báo an toàn 90% `M7` và `M7+ Safe Conformal`, đến các độ đo chuẩn hóa và kiểm định thống kê cấp chuyến. Các mã định danh tàu nhạy cảm đều được *bút danh hóa* ở mức dữ liệu trước khi đưa vào huấn luyện.

## 2.1. Bài toán Dự báo Thời gian Cập cảng và Quy ước Dấu Sai số

Hệ thống giải quyết bài toán hồi quy có giám sát từ dữ liệu *AIS* (Automatic Identification System - hệ thống nhận dạng tự động vị trí và hành trình tàu biển) kết hợp thời tiết bề mặt *RTMA* (Real-Time Mesoscale Analysis - dữ liệu khí tượng phân tích lưới thời gian thực). Cho tập dữ liệu gồm `N` quan sát `D = {(x_i, y_i)}` (`i = 1..N`), trong đó vector `x_i` gồm `p` đặc trưng ghi nhận tại thời điểm quan sát `t_obs` (cự ly tới cầu bến, vận tốc, hướng di chuyển, kích thước, loại tàu, gió sóng...) và biến mục tiêu `y_i` là *Target_Hours* - số giờ thực tế còn lại cho tới khi tàu cập bến *ATA* (Actual Time of Arrival):

```text
y_i = (t_ATA - t_obs) / 3600    (đơn vị: giờ, với y_i > 0)
```

Ký hiệu `y_hat_i = f(x_i)` là thời gian dự báo thay thế cho *ETA* (Estimated Time of Arrival - giờ đến dự kiến do tàu tự khai báo). Trọng tâm điều độ cầu bến nằm ở cửa sổ tác nghiệp 7 ngày `LE_168h` (`0 < y_i <= 168.0` giờ), trong khi toàn tập vẫn giữ nhóm viễn dương/neo lâu `GT_168h` (`y_i > 168.0` giờ) để kiểm tra khả năng chịu tải ở đuôi dữ liệu. Sai số có dấu được định nghĩa thống nhất trong toàn bộ báo cáo:

```text
e_i = y_hat_i - y_i
```

Quy ước dấu giúp đọc trực tiếp hậu quả vận hành tại cảng biển mà không bị nhầm lẫn:
- *Dự báo sớm (`e_i < 0`, tức `y_hat_i < y_i`):* mô hình hẹn tàu cập cảng sớm hơn giờ thực tế. Cảng đã bố trí sẵn cầu bến, cẩu bờ, hoa tiêu, tàu lai dắt và công nhân bốc xếp *ILWU* (nghiệp đoàn công nhân cảng bờ Tây Hoa Kỳ) ra chờ nhưng tàu chưa tới. Đây là hướng lỗi *cảng chờ hụt*, gây lãng phí nhân công trực tiếp và kẹt lịch bến.
- *Dự báo trễ (`e_i > 0`, tức `y_hat_i > y_i`):* tàu tới sớm hơn giờ mô hình hẹn nên phải thả neo chờ ngoài phao. Khi đó chi phí nhiên liệu phụ và phạt lưu tàu chủ yếu do hãng tàu gánh.

## 2.2. Tóm tắt Nguyên lý, Độ phức tạp và Ưu/Nhược điểm của 8 Mô hình

Đề tài so sánh mô hình nền tuyến tính *Ridge* (hồi quy tuyến tính có chính quy hóa L2) với 7 mô hình phi tuyến thuộc hai họ chính: nhóm cây tăng cường độ dốc *GBDT* (Gradient Boosted Decision Trees - *XGBoost*, *LightGBM*, *CatBoost*) và nhóm mạng học sâu xử lý chuỗi thời gian (`12` bước quá khứ theo mã chuyến `trip_id`): *Bi-LSTM* (mạng bộ nhớ ngắn-dài hai chiều), *PatchTST* (Transformer nén chuỗi theo mảnh thời gian), *TFT* (Temporal Fusion Transformer - mạng chú ý chọn lọc biến) và *ST-GNN* (mạng nơ-ron đồ thị không gian-thời gian nhân quả). Ký hiệu `N` là số mẫu, `d` số đặc trưng, `K` số cây, `B_h` số thùng histogram, `T` độ dài chuỗi, `P` kích thước mảnh patch và `H` kích thước ẩn.

*Bảng 2.1. Tổng hợp nguyên lý, độ phức tạp và đặc tính thực nghiệm của 8 mô hình (nền Engine v2.1, cấu hình `B0` 20 đặc trưng, chuẩn 3 seeds).*

| Mô hình (năm gốc) | Nguyên lý cốt lõi | Độ phức tạp & thời gian `B0` | Ưu điểm nổi bật | Nhược điểm chính |
| :--- | :--- | :--- | :--- | :--- |
| **Ridge** (1970) | Hồi quy tuyến tính cộng phạt L2 trên hệ số trọng số. | `O(N*d^2 + d^3)`; cực nhanh trên CPU. | Dễ diễn giải, tái lập tuyệt đối, làm mốc kiểm chứng phi tuyến. | Không học được quan hệ phi tuyến phức tạp của gió, dòng chảy và luồng cảng. |
| **XGBoost** (2016) | *GBDT* dựng cây theo chiều sâu (`max_depth = 6`), histogram tăng tốc. | `O(K*N*d*log(B_h))`; `12.08 s`. | Độ chính xác cao trên dữ liệu bảng, tự xử lý giá trị thiếu `NaN`, chạy nhanh. | Cần lưu ý độ chính xác số thực `float32` trên GPU khi tính *SHAP* ở đuôi rất lớn. |
| **LightGBM** (2017) | *GBDT* phát triển cây theo lá tốt nhất (`num_leaves = 63`). | `O(K*B_h*d)` mỗi tầng; `58.67 s`. | Tiết kiệm bộ nhớ với bảng lớn, linh hoạt tích hợp hàm mất mát tùy biến. | Chậm hơn XGBoost và CatBoost trên CPU ở cùng cấu hình `B0`. |
| **CatBoost** (2018) | *GBDT* cây đối xứng (mọi nút cùng tầng dùng chung điều kiện tách). | `O(K*N*d*depth)`; `11.54 s`. | Bền vững trước nhiễu, rất nhanh ở `B0`, hỗ trợ sẵn *Expectile* và *MultiQuantile*. | Chế độ *Expectile* tùy biến trên CPU tốn thời gian hơn nhiều so với *RMSE*. |
| **Bi-LSTM** (1997) | 2 tầng LSTM đọc xuôi-ngược chuỗi `12` bước rồi chiếu qua *MLP*. | `O(N*T*H^2)`; `45.10 s`. | Nắm tốt động học quán tính dọc hành trình, sai khác CPU/GPU cực nhỏ. | Huấn luyện chậm hơn gần 4 lần so với CatBoost `B0`. |
| **PatchTST** (2023) | Chia chuỗi `T = 12` thành các mảnh `P = 4`, đưa qua Transformer. | `O(N*(T/P)^2*H)`; `51.23 s`. | Nhạy với biến động chuỗi ngắn, giảm mạnh chi phí chú ý so với Transformer gốc. | Tỷ lệ dự báo sớm trên cấu hình `B0` còn khá cao. |
| **TFT** (2021) | Chọn biến động qua *VSN*, kết hợp LSTM và chú ý nhiều đầu. | `O(N*(T^2*H + T*H^2))`; `56.92 s`. | Diễn giải trọng số biến tốt, cạnh tranh ở nhóm tàu sắp cập bến trong 7 ngày. | Chậm nhất nhóm học sâu, nhạy nhiễu khi thêm riêng dữ liệu thời tiết thô. |
| **ST-GNN** (2018-2019) | Tự xây đồ thị nhân quả `[T, T]` bên trong từng hành trình tàu. | `O(N*T^2*H)`; `25.84 s`. | Nhanh nhất nhóm học sâu, không trộn thông tin chéo giữa các chuyến trong batch. | Nhạy cảm hơn khi lọc quá chặt mẫu huấn luyện ở cửa sổ gần cảng. |

*(Ghi chú: thời gian `B0` là `Train_Sec_Mean` trung bình 9 lượt Fold x Seed trích từ khung 5 tiêu chí chuẩn của TV01; mô hình *MLP* là mạng nơ-ron truyền thẳng nhiều lớp, *RMSE* là căn bậc hai sai số bình phương trung bình, *VSN* là mạng chọn biến, *SHAP* là phương pháp lượng hóa đóng góp đặc trưng.)*

## 2.3. Biến đổi Mục tiêu `log1p` và Hàm Mất mát Phân vị `Quantile (alpha = 0.5)`

Phân phối `Target_Hours` lệch phải rất mạnh: đa số bản tin tàu chỉ còn vài giờ đến vài ngày nữa cập cảng, nhưng một số chuyến neo đậu dài ngày vọt lên hàng nghìn giờ. Nếu huấn luyện trực tiếp bằng *MSE* (sai số bình phương trung bình) trên đơn vị giờ thô, sai số ở nhóm neo lâu sẽ lấn át hoàn toàn tàu gần cảng.

Đề tài khảo sát hai công cụ xử lý đuôi nặng:
1. *Biến đổi mục tiêu `log1p` và nghịch lý Jensen:* hàm `z = log1p(y) = ln(1 + y)` nén mạnh các giá trị lớn và phóng đại tương đối độ phân giải ở vùng gần cảng (`<= 168` giờ), đồng thời phép biến đổi ngược `y_hat = expm1(z_hat) = exp(z_hat) - 1` luôn đảm bảo dự báo không âm. Tuy nhiên, khi huấn luyện *MSE* trong không gian log, mô hình ước lượng kỳ vọng có điều kiện `E[ln(1 + Y) | X]`. Vì hàm `exp(.)` là hàm lồi chặt, theo *bất đẳng thức Jensen*:

```text
expm1( E[ln(1 + Y) | X] )  <=  E[Y | X]
```

Độ hụt này tỷ lệ thuận với phương sai sai số dư. Với tàu gần cảng có sai số nhỏ, độ hụt không đáng kể nên `log1p` giúp cải thiện rõ rệt. Ngược lại, với tàu viễn dương hoặc neo chờ dài ngày (`> 168` giờ) có phương sai rất lớn, nghịch lý Jensen kéo giá trị dự báo ngược *tụt thấp hơn thực tế*, làm tăng dự báo sớm (`e < 0`) và khiến sai số tổng thể `All` xấu đi.

2. *Hàm mất mát phân vị `Quantile` (`Pinball Loss`, tại `alpha = 0.5`):* thay vì nhắm tới trung bình có điều kiện, hồi quy phân vị mức `q` (ký hiệu theo đề tài là `alpha = 0.5` cho dự báo trung vị) tối ưu hàm kiểm tra bất đối xứng theo sai số thực `y - y_hat`:

```text
L_q(y, y_hat) = max( q * (y - y_hat),  (1 - q) * (y_hat - y) )
```

Tại `q = 0.5`, công thức rút gọn thành `0.5 * |y - y_hat|` (tỷ lệ với *MAE* - sai số tuyệt đối trung bình). Hàm này có hai ưu điểm then chốt cho dữ liệu hàng hải: (i) ít bị kéo lệch bởi các chuyến neo lâu ngoại lai, và (ii) *bảo toàn thứ tự qua phép biến đổi đơn điệu* (`expm1(Median(log1p(Y))) = Median(Y)`), nhờ đó triệt tiêu nghịch lý Jensen khi kết hợp với `log1p`. Về tối ưu hóa, `L_q` lồi nhưng không có đạo hàm tại `y = y_hat`, nên *GBDT* dùng đạo hàm suy rộng (`-q` nếu `y > y_hat`, `1 - q` nếu `y < y_hat`) và xấp xỉ đạo hàm bậc 2 (Hessian) bằng hằng số dương `1.0`. Khi thay `q = 0.05, 0.95` (hoặc `0.03, 0.93`), cùng công thức này tạo thành các đường biên phân vị cho mô-đun khoảng an toàn ở Mục 2.5.

## 2.4. Hàm Mất mát Bất đối xứng (Mô-đun `M6`)

Để mô hình tự động tránh lỗi *cảng chờ hụt* (`e_i < 0`), đề tài tách biệt rõ hai vai trò thường dễ bị nhầm lẫn giữa *chỉ số đánh giá cố định* và *hàm mất mát dùng lúc huấn luyện* (Bảng 2.2).

*Bảng 2.2. Phân biệt độ đo đánh giá cố định `AsymCost` và trọng số huấn luyện `M6`.*

| Thành phần | Ký hiệu & phạm vi | Trọng số phạt báo sớm (`e < 0`) | Trọng số báo đúng/trễ (`e >= 0`) | Vai trò |
| :--- | :--- | :--- | :--- | :--- |
| **Độ đo đánh giá cố định** | `AsymCost_w2_5` (áp cho mọi mô hình) | `w_eval = 2.5` | `1.0` | Thước đo chấm điểm chung, giữ cố định để so sánh công bằng. |
| **Trọng số huấn luyện `M6`** | `loss_type = quad`, tham số `alpha` | `w_early = 1 + alpha` | `1.0` | Đưa vào hàm mục tiêu khi học để đẩy dự báo tránh vùng `e < 0`. |
| **Biến thể chính `M6 V3_a2.5`** | `alpha = 2.5` | `w_early = 1 + 2.5 = 3.5` | `1.0` | Phạt sớm nặng hơn thước đo đánh giá để kéo giảm tỷ lệ hụt bến. |

Dạng hàm bình phương có trọng số cho mỗi quan sát `i` với `e_i = y_hat_i - y_i` là:

```text
L_asym(y_i, y_hat_i) = w(e_i) * e_i^2
trong đó: w(e_i) = w_early nếu e_i < 0;  w(e_i) = 1.0 nếu e_i >= 0
```

Với biến thể `V0c` (`alpha = 0.0`), `w_early = 1.0` trở về *MSE* đối xứng; `V1` (`alpha = 1.0`) đặt `w_early = 2.0`; `V2` (`alpha = 1.5`) đặt `w_early = 2.5` trùng tỷ lệ đánh giá; còn `V3_a2.5` (`alpha = 2.5`) nâng lên `w_early = 3.5`.

Để huấn luyện *XGBoost* và *LightGBM*, ta cung cấp đạo hàm bậc 1 (Gradient `g_i`, hướng điều chỉnh) và bậc 2 (Hessian `h_i`, độ cong) theo `y_hat_i`:

```text
Tổng quát:   g_i = 2 * w(e_i) * e_i        |   h_i = 2 * w(e_i)
V3_a2.5:     g_i = 7.0 * e_i (khi e_i < 0) |   h_i = 7.0 (khi e_i < 0)
             g_i = 2.0 * e_i (khi e_i >= 0)|   h_i = 2.0 (khi e_i >= 0)
```

Vì `h_i` luôn dương chặt (`2.0` hoặc `7.0`), hàm mục tiêu lồi nghiêm ngặt với một điểm cực tiểu duy nhất, giúp thuật toán cây hội tụ ổn định. Ngoài chế độ `quad`, mã nguồn còn hỗ trợ nhánh tùy chọn `huber` và `logcosh` cho các thí nghiệm giảm nhạy ngoại lai. Riêng với *CatBoost*, thuật toán dùng hàm có sẵn *Expectile* với tham số `tau = (1 + alpha) / (2 + alpha)` (tại `alpha = 2.5`, `tau = 3.5 / 4.5 = 0.7778`), cho đúng cùng điểm dừng kỳ vọng với bài toán bình phương lệch trọng số.

## 2.5. Khoảng Dự báo An toàn 90% (`M7`) và Nâng cấp `M7+ Safe Conformal`

Trong vận hành thực tế, một con số giờ đến đơn lẻ không thể hiện mức rủi ro. *Conformal Prediction* (hiệu chuẩn bảo toàn không phụ thuộc phân phối) là lớp hậu xử lý bọc bên ngoài mô hình dự báo điểm sẵn có để tạo khoảng an toàn `[L_i, U_i]` đạt xác suất bao phủ mục tiêu `1 - alpha_cov = 90%` (`alpha_cov = 0.10`), mà *không làm thay đổi sai số điểm* của mô hình gốc. Với tập hiệu chuẩn `ValCal` tách độc lập gồm `n` mẫu thỏa tính khả hoán, khoảng dự báo có bảo chứng mẫu hữu hạn:

```text
1 - alpha_cov  <=  P( y_new trong [L, U] )  <=  1 - alpha_cov + 1 / (n + 1)
```

*Thiết kế `M7` cơ sở (`E0_M7_Global` và `E0_M7_Adaptive`):* bản `Global` lấy chung một phân vị thứ 90 của sai số tuyệt đối `|y_j - y_hat_j|` trên toàn tập hiệu chuẩn, khiến tàu cách cảng vài hải lý vẫn bị gán vùng đệm rộng như tàu ngoài khơi. Bản `Adaptive` cải tiến bằng cách chia *8 cụm* (*4 chặng cự ly* `<= 25`, `25-75`, `75-250`, `> 250` hải lý nhân *2 loại tàu* hàng / dầu `Is_Tanker`), song vẫn trộn lẫn tàu đang chạy vào bến với tàu neo chờ dài ngày nên khoảng an toàn bị thổi phồng.

*5 nâng cấp cốt lõi của `M7+ Safe Conformal`:*
1. *Tách chế độ tàu (`Regime Gating`, `p_dwell`):* bộ phân loại phụ học hoàn toàn trên tập huấn luyện `df_fit` (không rò rỉ sang `ValCal`) dự đoán xác suất `p_dwell(x) = P(Y > 168h | X)`, phân tàu vào nhóm *chạy thật vào bến* (`Regime_Active`) hoặc *nguy cơ neo lâu* (`Regime_DwellRisk`) theo ngưỡng tối ưu Youden's J trong `[0.15, 0.55]`.
2. *Chuẩn hóa theo độ khó (`Normalized Mondrian`, `E1`):* mô hình phụ ước lượng độ phân tán sai số cục bộ `sigma(x) >= 1.5` giờ (trên thang `log1p`), rồi hiệu chuẩn phần dư chuẩn hóa `|y - y_hat| / sigma(x)` riêng cho từng nhóm *(Chặng x Chế độ)* để tàu dễ dự báo có khung hẹp hơn.
3. *Trọng số nghịch đảo theo chuyến & `CQR` (`E3`):* mỗi dòng AIS trong `ValCal` nhận trọng số `1 / n_trip(i)` để mọi chuyến tàu có tổng trọng số bằng `1`, tránh vài chuyến neo lâu lấn át kết quả. Kết hợp *CQR* (Conformalized Quantile Regression) lấy hai biên phân vị `q_low`, `q_high` và tính điểm không phù hợp `E_i = max(q_low(x_i) - y_i, y_i - q_high(x_i))` nhằm sửa lỗi thiếu bao phủ hoặc giao cắt phân vị.
4. *Biên rủi ro bất đối xứng (`Asymmetric`, `E4` `0.030/0.070`):* thay vì chia đều `0.05/0.05`, tổng rủi ro `0.10` được tách thành `alpha_low = 0.030` (bảo vệ biên dưới, giảm nguy cơ tàu đến sớm hơn khung `L`) và `alpha_high = 0.070` (biên trên), bám sát bất đối xứng chi phí thực tế.
5. *Tự thích nghi có phản hồi trễ (`Delayed ACI`, `E5`):* cập nhật mức rủi ro trực tuyến `alpha_t = clip(alpha_t + gamma * (alpha_target - err_done), 0.002, 0.45)` *chỉ sau khi các chuyến trước đã thực sự cập bến* (`t_ATA <= t_now`), vừa giữ chặt nguyên tắc không rò rỉ tương lai vừa chống trôi dạt phân phối theo mùa.

*4 độ đo chất lượng khoảng dự báo* (kèm ràng buộc vật lý `L_i >= 0`, `U_i >= L_i`):
- *PICP_90* (%): tỷ lệ chuyến có giờ đến thật rơi trong `[L_i, U_i]` (mục tiêu `>= 90%`).
- *MPIW* (giờ): độ rộng trung bình `mean(U_i - L_i)`; cùng đạt 90% thì càng hẹp càng dễ xếp lịch bến.
- *Winkler_90* (giờ): điểm phạt tổng hợp ở `alpha_cov = 0.10` (hệ số phạt `2 / 0.10 = 20`):

```text
W_i = (U_i - L_i) + 20 * max(0, L_i - y_i) + 20 * max(0, y_i - U_i)
```

- *Exp_Berth_Cost_USD* (USD/mẫu): chi phí giữ cầu bến và phạt trượt khung kỳ vọng quy đổi theo đơn giá nghiệp vụ (`ILWU = 56.85 USD/giờ`, ca `12` người = `682.20 USD/giờ`, phí lưu tàu = `22,500 USD/ngày = 937.50 USD/giờ`):

```text
Cost_i = 136.44 * (U_i - L_i) + 937.50 * max(0, L_i - y_i) + 1,010.33 * max(0, y_i - U_i)
```

*(Trong đó `136.44 = 0.20 * 682.20` là chi phí giữ cầu bến dự phòng và `1,010.33 = 682.20 + 0.35 * 937.50` kết hợp công nhân chờ hụt với phần phạt lưu tàu; lưu ý không cộng trùng `Exp_Berth_Cost_USD` với đòn bẩy `M7_Adaptive` trong mô hình ROI ở Chương 5.)*

## 2.6. Độ đo Chuẩn hóa (`WAPE`, `MASE`) và Kiểm định Thống kê `Wilcoxon-Holm`

Khi so sánh sai số giữa các chặng cự ly rất khác nhau (tàu dưới 24 giờ so với tàu trên 168 giờ), dùng `MAE` theo giờ dễ gây thiên lệch quy mô, còn `MAPE` dễ nổ mẫu số khi `y_i` gần `0`. Vì vậy đề tài bổ sung hai độ đo chuẩn hóa không thứ nguyên:

```text
WAPE (%) = ( sum |y_hat_i - y_i| / sum y_i ) * 100%
MASE     = MAE_model / MAE_naive_med,   với MAE_naive_med = mean |y_i - median(y)|
```

*WAPE* (sai số tuyệt đối phần trăm có trọng số) ổn định kể cả khi có chuyến sắp cập cầu; *MASE* (sai số tuyệt đối chuẩn hóa theo mốc trung vị) cho đọc nhanh hiệu quả: *`MASE < 1.0`* nghĩa là mô hình thắng cách đoán thô bằng giá trị trung vị của chính tầng dữ liệu đó, còn `MASE >= 1.0` là chưa mang lại lợi ích dự báo.

Để khẳng định chênh lệch giữa mô hình đề xuất và mô hình nền là thực chất chứ không do ngẫu nhiên, đề tài dùng kiểm định phi tham số *Wilcoxon Signed-Rank hai phía* ở *cấp chuyến (`trip_id`)* thay vì cấp từng dòng AIS. Lý do là các bản tin liên tiếp của cùng một tàu bị *tự tương quan*, nếu gộp trực tiếp từng dòng sẽ thổi phồng độ tự tin giả tạo. Với mỗi chuyến `j`, ta tính hiệu số cặp `d_j = loss_cand(j) - loss_base(j)` (trên `MAE`, `AsymCost_w2_5`, `Winkler_90`, `MPIW` hoặc `Exp_Berth_Cost_USD`), xếp hạng `|d_j|` cho các chuyến có `d_j != 0`, và kiểm định giả thuyết gốc `H0: median(d) = 0`.

Vì mỗi tổ hợp *(Mô hình x Cặp so sánh x Tầng x Độ đo)* được lặp trên `m = 9` lượt *(3 Folds x 3 Seeds)*, giá trị p thô được hiệu chỉnh bước xuống *Holm-Bonferroni* để kiểm soát xác suất báo động giả toàn họ (`<= 0.05`): sắp tăng dần `p_(1) <= ... <= p_(m)`, rồi tính `p_holm_(k) = max_{j <= k} min(1, (m - j + 1) * p_(j))`.

*Quy tắc bắt buộc tách biệt ý nghĩa thống kê khỏi hướng thay đổi:* kết quả `p_holm < 0.05` chỉ chứng minh hai phương án *khác nhau có hệ thống*, hoàn toàn chưa nói phương án mới tốt hơn hay kém hơn. Do đó mọi bảng kết luận trong Chương 5 đều ghi tách riêng hai cột:
- *Ý nghĩa thống kê:* có đạt `p_holm < 0.05` (trên cả `9/9` lượt hay một phần).
- *Hướng thay đổi:* với các độ đo sai số và chi phí (càng nhỏ càng tốt), `d < 0` mới kết luận là *giảm (cải thiện)*, còn `d > 0` phải kết luận trung thực là *tăng (kém hơn)*.

---

*Tóm lại*, Chương 2 chốt lại hệ thống công cụ toán học nhất quán dùng cho toàn bộ quy trình thực nghiệm ở Chương 4 và phân tích kết quả ở Chương 5: từ quy ước dấu `e = y_hat - y`, ưu thế `Quantile` khi kết hợp `log1p`, sự tách bạch `AsymCost (w = 2.5)` với trọng số học `w_early = 3.5` của `M6`, cơ chế bao phủ bảo toàn `M7+ Safe Conformal`, đến quy tắc đọc kiểm định `Wilcoxon-Holm` hai phía cấp chuyến `trip_id`.
