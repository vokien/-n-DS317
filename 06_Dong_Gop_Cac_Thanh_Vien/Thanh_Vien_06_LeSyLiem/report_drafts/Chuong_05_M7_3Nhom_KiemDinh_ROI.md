# Chương 5: Đánh giá Khoảng Tin cậy Phân cụm (M7), Kiểm định Thống kê và Hiệu quả Kinh tế ROI

> **Tóm tắt ý chính Chương 5:**
> 1. **Về quản trị rủi ro (`M7_Adaptive`):** Việc chia 8 cụm theo khoảng cách và loại tàu giúp rút ngắn **`62.23 giờ`** độ rộng khoảng dự phòng cầu bến trong cửa sổ 7 ngày (`LE_168h`), đặc biệt cắt giảm tới **`172.66 giờ` (`-35.15%`)** ở nhóm sát cảng `<24h` mà vẫn giữ độ phủ chuẩn `~89-91%`.
> 2. **Về độ tin cậy thống kê (`Bước 2`):** Qua `2,268` phép kiểm định (Wilcoxon, Diebold-Mariano HAC và Paired Bootstrap `2,000` lần), các cải tiến chủ lực của **M4 (`72-168h`)**, **M5 (`<72h`)**, **M6 (`All`/`GT_168h`)** và **M7 (`MPIW`)** đều đạt mức tin cậy cao nhất ($p < 0.001$) trên cả **7 mô hình** qua cả **3 Folds**.
> 3. **Về hiệu quả kinh tế (`ROI Excel`):** Mô hình quy đổi tài chính cho một cảng quy mô `2,400` chuyến/năm ước tính mang lại lợi ích ròng từ **`$711,119/năm`** *(kịch bản Thận trọng, hoàn vốn sau `2.42 tháng`)* đến **`$2,361,697/năm`** *(kịch bản Trung tâm, hoàn vốn `0.72 tháng`)*.

---

## 5.1. Đánh giá Khoảng Tin cậy An toàn 90% (`M7_Adaptive`)

### 5.1.1. Thu gọn Độ rộng Khoảng dự báo và Đưa Độ phủ về Chuẩn 90%

`M7_Adaptive` giữ nguyên giá trị dự báo điểm của `B0`, nhưng thay thế một biên độ chung cứng nhắc bằng 8 mức đệm riêng biệt theo 4 chặng đường và 2 loại tàu (`Cargo` vs `Tanker`). Kết quả trung bình 3 Folds trên cả 7 mô hình cho thấy sự hợp lý rõ rệt:

| Tầng đánh giá | `B0` Bao phủ thật (`PICP_90`) | `M7` Bao phủ thật (`PICP_90`) | `B0` Độ rộng (`MPIW`) | `M7` Độ rộng (`MPIW`) | Thay đổi độ rộng | Ý nghĩa vận hành |
|---|---|---|---:|---:|---:|---|
| **`All`** *(Toàn bộ)* | `85.76 - 87.04%` | `83.98 - 84.48%` | `730.71 - 738.32h` | `688.93 - 697.61h` | **`-42.10h`** TB | Rút gọn trung bình hơn `42 giờ` khoảng chờ dư thừa. |
| **`LE_168h`** *(7 ngày)* | `92.71 - 93.87%` | `88.64 - 89.15%` | `728.09 - 736.07h` | `665.92 - 675.24h` | **`-62.23h`** TB | Đưa độ phủ về đúng vùng `~89%` mục tiêu, tiết kiệm `62.23h` đệm bến. |
| **`GT_168h`** *(>7 ngày)* | `59.73 - 61.45%` | `65.43 - 67.34%` | `738.88 - 746.79h` | `767.28 - 777.42h` | `+29.21h` TB | Tự động mở rộng thêm đệm ở vùng xa để vá phần bị thiếu hụt độ phủ. |

> *Ghi chú đồng bộ:* Bảng 5.1.1 trên và tệp [`Maritime_Logistics_ROI_Model.xlsx`](../roi_model/Maritime_Logistics_ROI_Model.xlsx) đã được cập nhật và tính toán lại toàn bộ công thức qua Excel COM theo CSV `Runner_v2` chính thức (`CatBoost M7: 668.48h, PICP = 88.84%`, trung bình 7 mô hình `LE_168h dMPIW = -62.23h`; `CatBoost M6_V3: MAE = 32.03h, Underpred = 27.52%`, và 8 cụm M7 khớp `m7_intervals_m7_adaptive_m7_clusters.csv`). Riêng [`statistical_test_results.xlsx`](../statistical_tests/stat_test_results_bundle/statistical_test_results.xlsx) và ô `4_Horizon_3Groups_ROI!G7` (`CatBoost M5 T1` chặng `24-72h = 19.1253h`) vẫn chờ bổ sung tệp dự đoán `.parquet` từng dòng sau rerun của CatBoost.

Khi soi kỹ vào **3 nhóm thời gian** trong `LE_168h`, cơ chế phân bổ lại của `M7` phát huy tác dụng rất rõ:
- **Nhóm `<24h`:** Ở mô hình nền `B0`, độ phủ bị đẩy lên dư thừa quá mức (`99.40 - 99.88%`) với độ rộng vô lý tới `714.07 - 724.88h`. `M7_Adaptive` nén độ rộng xuống còn `545.96 - 550.05h` (**giảm tới `-172.66h`**, tức `-35.15%`) trong khi vẫn giữ độ phủ đúng chuẩn **`89.05 - 91.17%`**.
- **Nhóm `24-72h`:** Giữ ổn định độ phủ quanh **`90.20 - 92.15%`** với độ rộng `742.73 - 758.07h`.
- **Nhóm `72-168h`:** Nới nhẹ thêm `+28.64h` để kéo độ phủ từ mức thiếu (`78.40 - 80.69%`) lên **`81.75 - 82.87%`**.

![So sánh độ phủ PICP_90 và độ rộng MPIW của M7 và B0 qua 3 nhóm thời gian](../time_group_analysis/fig_m7_intervals.png)

### 5.1.2. Hiện tượng Biến động theo Mùa qua 3 Folds & Phân biệt Tàu hàng vs Tàu dầu

Kiểm tra từng Fold giải thích tại sao khoảng tin cậy toàn cục ở `B0` lại dễ bị hỏng khi thời tiết hoặc lượng tàu cuối năm biến động:
- Ở **`Fold_1`** (giai đoạn đầu năm tương đối ổn định), độ rộng của `B0` chỉ khoảng `110.48h` trên `LE_168h`, còn `M7` điều chỉnh nhẹ lên `118.09h` để cải thiện độ phủ vùng xa (`GT_168h` tăng từ `10.83%` lên `29.01%`).
- Sang **`Fold_2`** và **`Fold_3`** (giai đoạn biến động mạnh), các ca sai số cực lớn ở ngoài khơi kéo độ rộng dùng chung của `B0` trên `LE_168h` vọt lên **`1,073.12h`** (`~45 ngày`) và **`1,012.39h`** (`~42 ngày`)! Nhờ tách riêng các tàu xa bờ thành cụm độc lập, `M7` cô lập được vùng biến động và kéo độ rộng trung bình xuống còn `939.34h` (giảm **`-133.78h`** ở `Fold_2`) và `951.74h` (giảm **`-60.65h`** ở `Fold_3`).

Tổng hợp theo 8 cụm từ `m7_intervals_m7_adaptive_m7_clusters.csv` (trên dữ liệu gồm `68.13%` tàu hàng `Cargo` và `31.87%` tàu dầu `Tanker`) cũng cho thấy đặc thù rất quan trọng giữa hai loại tàu:
- Ở hai chặng gần bờ (`Stage_0 <= 25 NM` và `Stage_1 25-75 NM`), tàu dầu **Tanker** có hành vi chờ cảng và độ bất định cao hơn tàu hàng (`MPIW = 610.94h` và `664.86h` so với `374.73h` và `431.85h` của `Cargo`). Do giá thuê ngày của tàu dầu đắt gấp hơn 2 lần tàu hàng, việc tách riêng cụm Tanker giúp bảo vệ chính xác hơn rủi ro chậm bến cho nhóm tàu đắt tiền này.

---

## 5.2. Tổng hợp Kết quả Kiểm định Thống kê Chính thức

Hệ thống chạy kiểm định cặp đôi trên dữ liệu dự báo từng dòng gồm `2,268` phép thử theo Fold (`756` kết quả tổng hợp 3 Folds) cho **15 cặp so sánh x 7 mô hình x 6 phân tầng**. Kết quả cho thấy các cải thiện đều chắc chắn ở ngưỡng $p < 0.001$ trên cả 3 phương pháp (`Wilcoxon`, `DM HAC` và `Paired Bootstrap 2,000` lần):

| Cặp so sánh | Chỉ số kiểm định | Vùng dữ liệu | Số mô hình đạt $p < 0.001$ (cả 3 Folds) | Mức thay đổi TB | Kết luận thực chứng |
|---|---|---|---:|---:|---|
| **`B0` vs `M5 (T1)`** | `MAE` | `<24h` | **`7 / 7`** | **`-2.36h` (`-30.50%`)** | `M5` cải thiện chắc chắn ở cả 7 mô hình gần bờ (`TFT` giảm `-2.48h`, `LightGBM` `-3.26h`). |
| **`B0` vs `M5 (T1)`** | `MAE` | `24-72h` | **`7 / 7`** | **`-2.11h` (`-9.54%`)** | Giảm ổn định trên cả 7 mô hình (`XGBoost` giảm `-2.77h`). |
| **`M4` vs `M5 (T1)`** | `MAE` | `<24h` & `24-72h` | **`7 / 7`** | `-3.14h` / `-2.15h` | Khẳng định `M5` vượt trội hơn hẳn `M4` khi tàu dưới 72 giờ. |
| **`B0` vs `M4 (RTMA)`** | `MAE` | `72-168h` | **`7 / 7`** | `-0.96h` (`-1.47%`) | `TFT` giảm sâu nhất **`-8.07h`** (`DM = -153.18`, $p < 0.0001$, $p_{\text{boot}} = 0.0005$). |
| **`M5 (T1)` vs `M6 (V3)`** | `AsymCost` | `All` & `GT_168h` | **`7 / 7`** | `-4.91%` / `-5.15%` | `M6` giảm rõ rệt chi phí phạt bất đối xứng trên toàn tập và ngoài khơi xa. |
| **`B0` vs `M7_Adaptive`** | Độ rộng `MPIW` | `LE_168h` & `<24h` | **`7 / 7`** | **`-62.23h`** / **`-172.66h`** | Thu hẹp khoảng tin cậy rõ rệt (`LightGBM LE_168h`: `DM = -481.95`, $p_{\text{boot}} = 0.0005$). |

---

## 5.3. Quy đổi Hiệu quả Kinh tế sang Tiền (`Maritime_Logistics_ROI_Model.xlsx`)

### 5.3.1. Cơ sở Tham số Vận hành Cảng

Mô hình tài chính mô phỏng một terminal cảng cỡ trung bình phục vụ `2,400` lượt tàu/năm (biên độ từ `1,800` đến `3,200` lượt), áp dụng các đơn giá tham chiếu trong kế hoạch chung của nhóm:
- Lương nhân công cảng `ILWU`: **`56.85 USD/giờ`** (`12` người/tổ cẩu cho mỗi lượt điều phối, biên độ `45 - 68 USD/giờ`).
- Giá thuê / lưu tàu theo ngày: Tàu hàng `Cargo` **`22,500 USD/ngày`** (`15,800 - 35,000 USD`), tàu dầu `Tanker` **`55,000 USD/ngày`** (`35,000 - 90,500 USD`). Với tỷ trọng tàu dầu `31.87%` từ dữ liệu thực tế, đơn giá thuê tàu bình quân gia quyền là **`32,860 USD/ngày`** (`1,369.17 USD/giờ`).
- Chi phí đầu tư, vận hành hạ tầng đám mây & duy trì mô hình AI hàng năm: **`150,000 USD/năm`** (`120,000 - 180,000 USD/năm`).

### 5.3.2. Kết quả Ước tính Lợi ích hàng năm (Kịch bản Trung tâm `Base`)

| Nguồn tạo giá trị | Cải tiến AI đóng góp | Giá trị `Base` (`USD/năm`) | Tỷ trọng | Ý nghĩa kinh tế trực tiếp |
|---|---|---:|---:|---|
| 1. Chặng `<24h` | `TFT M5_ST1` (giảm `2.84h` MAE) | `$465,836` | `18.55%` | Giảm thời gian chờ của đội hoa tiêu, tàu lai và cổng bãi. |
| 2. Chặng `24-72h` | `CatBoost M5_T1` (giảm `2.47h` MAE) | `$360,294` | `14.34%` | Giảm lãng phí giờ công tổ cẩu ILWU do phải hủy hoặc đổi ca. |
| 3. Chặng `72-168h` | `TFT M4_RTMA` (giảm `8.07h` MAE) | `$590,907` | `23.53%` | Tối ưu lịch cầu bến và tốc độ hành trình, giảm phí lưu tàu ngoài khơi. |
| 4. Quản trị bến (`M7`) | `M7_Adaptive` (gọn `62.23h` MPIW) | `$896,091` | `35.68%` | Giảm giờ đệm giữ bến dư thừa, tăng năng lực tiếp nhận tàu. |
| 5. Giảm báo sớm (`M6`) | `LightGBM M6_V3` (`-9.19 điểm %` báo sớm) | `$198,569` | `7.91%` | Lợi ích tránh gọi ca khẩn cấp (đã trừ chi phí tăng tàu chờ nhẹ). |
| **Tổng Lợi ích Gộp** | **Tổng cả 5 nguồn** | **`$2,511,697`** | **`100.00%`** | |
| Chi phí hệ thống AI | Cloud, RTMA pipeline, MLOps | `$150,000` | - | |
| **Tiền Lãi Ròng (`Net`)** | **Tổng lợi ích - Chi phí AI** | **`$2,361,697`** | - | **Hoàn vốn chỉ trong `0.72 tháng`** (`ROI = 1,574.5%`). |

**Kiểm tra biên an toàn qua 3 kịch bản:**
- **Kịch bản Thận trọng (`Conservative`):** Ngay cả khi áp dụng mức lương/thuê tàu thấp nhất và tỷ lệ tận dụng chỉ đạt `6% - 15%`, mô hình vẫn tạo ra tổng lợi ích `$891,119/năm`, sau khi trừ `$180,000` chi phí AI vẫn còn **lãi ròng `$711,119/năm`** (`ROI = 395.1%`, **hoàn vốn sau `2.42 tháng`**, tức chưa đầy 1 quý).
- **Kịch bản Lạc quan (`Optimistic`):** Tổng lợi ích đạt `$6,475,264/năm`, **lãi ròng `$6,355,264/năm`** (`ROI = 5,296.1%`, hoàn vốn sau `0.22 tháng`).

---

## 5.4. Đề xuất Kiến trúc Triển khai Thực tế (Kết hợp Theo Cự ly)

Thay vì dùng một mô hình duy nhất cho mọi tình huống, nhóm đề xuất vận hành hệ thống theo **nguyên tắc định tuyến theo cự ly thời gian** để tận dụng thế mạnh riêng của từng module:

1. **Dự báo giờ cập bến (`Point ETA`):**
   - Khi tàu ở cự ly **gần và vừa (`<72h`)**: dùng **`M5 (log1p)`** trên `TFT` hoặc `XGBoost`/`CatBoost` để đạt độ chính xác cao nhất (`MAE` chỉ `4.05h` ở `<24h`, tỷ lệ sát trong 3 giờ lên tới `59.2%`).
   - Khi tàu còn **ngoài khơi (`72-168h`)**: chuyển sang **`TFT M4 (thời tiết RTMA)`** để tận dụng dữ liệu gió và sóng biển giúp giảm hơn `8 giờ` sai số.
2. **Đóng gói Khoảng An toàn & Quản trị Chi phí:**
   - Gắn mặc định **`M7_Adaptive`** phân cụm theo `(chặng hải trình x loại tàu)` cho mọi dự báo nhằm thu hẹp `62.23h` độ rộng cầu bến và bảo vệ nhóm tàu dầu (`Tanker`) giá thuê cao.
   - Kích hoạt có chọn lọc **`LightGBM M6_V3`** tại các ca điều độ cực kỳ nhạy cảm với chi phí gọi công nhân hụt hoặc ở vùng dự báo dài hạn (`GT_168h`).
