# Chương 4: Hệ thống Độ đo Đánh giá và Phân tích Thực nghiệm theo 3 Nhóm Thời gian

> **Tóm tắt ý chính Chương 4:**
> - Thay vì đánh giá bằng một con số `MAE` trung bình duy nhất (~24 giờ trên toàn cửa sổ 7 ngày), nhóm tách tập dữ liệu thành **3 chặng thời gian gắn trực tiếp với công việc thực tế tại cảng biển**: `<24h` *(hoa tiêu, tàu lai)*, `24-72h` *(chia ca nhân công ILWU)* và `72-168h` *(lịch đón tàu ngoài khơi)*.
> - Kết quả thực nghiệm trên toàn bộ **26 cấu hình x 7 mô hình** chứng minh: **không có một mô hình đơn lẻ nào thắng ở mọi cự ly**. Biến đổi `log1p` (Module M5) đạt sai số thấp nhất khi tàu cách cảng dưới 72 giờ (`4.05h` ở `<24h`, `19.13h` ở `24-72h`), trong khi dữ liệu thời tiết biển (Module M4 RTMA) giúp giảm mạnh sai số khi tàu còn ở ngoài khơi `72-168h` (`52.98h`, giảm `8.07h` so với baseline).

---

## 4.1. Bộ Độ đo Đánh giá Chung của Nhóm (Engine v2)

Mỗi thử nghiệm đều được đánh giá qua **3 chu kỳ thời gian mở rộng (`Folds`)**: `Fold_1 (Train Q1 -> Eval Q2)`, `Fold_2 (Train Q1+Q2 -> Eval Q3)`, `Fold_3 (Train Q1+Q2+Q3 -> Eval Q4)`, rồi lấy trung bình để bảo đảm mô hình không bị "học tủ" theo một mùa. Bộ độ đo chung gồm 3 nhóm chính:

| Nhóm đánh giá | Độ đo chính | Giải thích đơn giản và ý nghĩa thực tế |
|---|---|---|
| **Độ chính xác dự báo điểm** | `MAE`, `RMSE`, `MedAE`, $R^2$ | `MAE` cho biết trung bình dự báo lệch bao nhiêu giờ; `RMSE` phóng đại các lỗi lệch quá lớn; `MedAE` là độ lệch ở mức giữa (ít bị nhiễu bởi ca cá biệt). |
| **Hướng lệch & Tỷ lệ đạt chuẩn** | `MBE`, `Underpred %`, `Overpred %`, `Within_3h %` | `Underpred %` là tỷ lệ mô hình **báo tàu đến sớm hơn thực tế** (cảng gọi công nhân chờ hụt); `Within_3h %` là tỷ lệ dự báo chính xác trong vòng 3 giờ (đủ tiêu chuẩn điều độ cầu bến). |
| **Chi phí & Khoảng an toàn** | `AsymCost`, `PICP_90 %`, `MPIW` | `AsymCost` tính điểm phạt nặng gấp 2.5 lần lỗi báo sớm; `PICP_90` đo xem bao nhiêu % tàu cập bến lọt vào khoảng dự báo `90%`; `MPIW` là độ rộng (giờ) của khoảng đó. |

Toàn bộ dự báo ở các module đều được ghép khớp chính xác từng dòng theo mã `row_id` với tệp chuẩn `eval_meta_fold{1,2,3}.parquet`.

---

## 4.2. Vì sao Phải Chia Tầng `LE_168h` thành 3 Nhóm Thời gian?

Trong toàn tập dữ liệu kiểm thử (`3,552,895.7` dòng/Fold), nhóm chuyến tàu nằm trong cửa sổ lập lịch 7 ngày (`y_true <= 168h`, gọi là `LE_168h`) chiếm **`2,791,993.3` dòng/Fold** (`78.58%`). Tuy nhiên, nhu cầu sử dụng kết quả dự báo ở thời điểm tàu sắp vào luồng khác hoàn toàn với thời điểm tàu còn ngoài biển một tuần.

Do đó, nhóm đã phân rã toàn bộ dữ liệu thực nghiệm của **26 biến thể x 7 mô hình x 3 Folds** thành 3 nhóm thời gian rõ ràng (đã kiểm chứng tổng số mẫu 3 nhóm cộng lại khớp **100% trên 546/546 tổ hợp** với bảng tổng hợp gốc):

| Nhóm thời gian | Khoảng thời gian còn lại (`y_true`) | Số mẫu TB / Fold | Tỷ trọng trong 7 ngày | Đội ngũ & Quyết định cần con số dự báo |
|---|---|---:|---:|---|
| **`<24h` *(Cận cảng)*** | Dưới 24 giờ | `1,173,599.0` | `42.03%` | Đội hoa tiêu, tàu lai dắt, điều hành cổng bãi chuẩn bị đón tàu vào luồng tức thời. |
| **`24-72h` *(Duyên hải)*** | Từ 24 đến dưới 72 giờ | `996,077.3` | `35.68%` | Quản lý ca làm việc công nhân cảng (`ILWU`), phân bổ cẩu giàn và giải phóng bãi chứa. |
| **`72-168h` *(Ngoài khơi)*** | Từ 72 đến 168 giờ | `622,317.0` | `22.29%` | Bộ phận sắp xếp cầu bến dài ngày, điều chỉnh tốc độ tàu và giảm phí neo chờ tàu. |

---

## 4.3. Phân tích Kết quả Thực nghiệm qua 3 Nhóm

### 4.3.1. Mô hình Nền (`Baseline B0`) Thể hiện Như thế nào?

Bảng trung bình 3 Folds của cấu hình chuẩn `B0` trên 7 mô hình cho thấy bức tranh sai số phân tầng rất rõ:

| Mô hình (`B0`) | `<24h` MAE (h) | `<24h` Sát trong 3h (%) | `24-72h` MAE (h) | `72-168h` MAE (h) | `72-168h` Độ lệch TB (h) | `72-168h` Báo sớm (%) |
|---|---:|---:|---:|---:|---:|---:|
| **LightGBM** | `7.8389` | `27.89%` | `21.8496` | `61.1489` | `-25.4055` | `64.97%` |
| **XGBoost** | `6.8697` | `35.29%` | `21.9610` | `61.2846` | `-23.6300` | `64.67%` |
| **CatBoost** | `8.1765` | `26.25%` | **`21.5923`** | `61.7973` | `-22.9383` | `63.97%` |
| **Bi-LSTM** | `5.9774` | `44.85%` | `22.3677` | `60.2395` | `-29.7988` | `71.56%` |
| **PatchTST** | **`5.3809`** | **`46.13%`** | `22.0574` | `61.2605` | `-32.0906` | `69.66%` |
| **TFT** | `6.8905` | `32.93%` | `21.7364` | `61.0500` | `-29.6919` | `68.77%` |
| **ST-GNN** | `8.1548` | `29.22%` | `22.9179` | **`59.8313`** | `-25.7761` | `65.50%` |

![Baseline B0 trên 7 mô hình theo 3 nhóm thời gian](../time_group_analysis/fig_baseline_b0_7models.png)

Từ bảng trên rút ra 3 điểm cốt lõi ở mức nền `B0`:
1. **Sát cảng (`<24h`):** Hai mô hình chuỗi thời gian sâu (`PatchTST` `5.38h`, `Bi-LSTM` `5.98h`) dự báo sát hơn nhóm mô hình cây (`7.84-8.18h`), đạt gần nửa số chuyến sai lệch không quá 3 giờ (`44.8-46.1%`).
2. **Duyên hải (`24-72h`):** Cả 7 mô hình khá tương đồng nhau, sai số quanh `21.6-22.9h`, chỉ khoảng `8-11%` chuyến lọt ngưỡng 3 giờ.
3. **Ngoài khơi (`72-168h`):** Mọi mô hình đều mắc một bệnh chung là **đoán thời gian ngắn hơn thực tế từ 23 đến 32 giờ (`MBE` âm)**. Điều này khiến **`64% - 72%` số chuyến bị báo sớm hơn giờ tàu tới thật**, đẩy chi phí phạt `AsymCost` lên rất cao ở vùng ngoài khơi.

### 4.3.2. Mô hình nào Tốt nhất ở Từng Giai đoạn sau khi Thêm Các Module Cải tiến?

Tổng hợp toàn bộ 26 biến thể thí nghiệm chỉ ra điểm mạnh riêng biệt của từng kỹ thuật:

| Giai đoạn | Mô hình tốt nhất (theo `MAE`) | Sai số `MAE` | Cải thiện so với `B0` | Nguyên nhân kỹ thuật |
|---|---|---:|---:|---|
| **`<24h`** | **TFT + M5 (`ST1_mi16_log1p`)** | **`4.0486h`** | **Giảm `-2.8419h` (`-41.24%`)** | Chuyển biến mục tiêu sang thang `log1p` giúp mô hình học kỹ hơn ở các khoảng giờ ngắn, đưa tỷ lệ khớp trong 3h lên **`59.21%`**. |
| **`<24h`** *(Nhóm cây)* | **XGBoost + M5 (`T1_all20_log1p`)** | **`4.5072h`** | **Giảm `-2.3625h` (`-34.39%`)** | Tỷ lệ khớp trong 3h tăng từ `35.29%` lên **`54.53%`**, đồng thời tốc độ tính toán nhanh. |
| **`24-72h`** | **CatBoost + M5 (`T1_all20_log1p`)** | **`19.1253h`** | **Giảm `-2.4670h` (`-11.43%`)** | Chọn lọc đặc trưng kết hợp `log1p` giúp đồng loạt các mô hình cây và `TFT` hạ sai số xuống mức `19.1-19.3h`. |
| **`72-168h`** | **TFT + M4 (`RTMA_32`)** | **`52.9819h`** | **Giảm `-8.0681h` (`-13.22%`)** | Khi tàu còn đi ngoài biển 3-7 ngày, thông tin gió, áp suất và sóng từ dữ liệu thời tiết RTMA quyết định trực tiếp tốc độ tàu. |

![Ablation XGBoost qua 26 cấu hình trên 3 nhóm thời gian](../time_group_analysis/fig_ablation_xgboost.png)

Tóm gọn quy luật ảnh hưởng của các module trên 3 nhóm thời gian:
- **M1 (lọc điểm bất thường) và M2 (điền dữ liệu thiếu):** Chỉ làm sạch dữ liệu đầu vào, ít thay đổi trực tiếp `MAE` (`< 0.3h`) nhưng là nền tảng cho các bước sau.
- **M3 (`EXP1_G1`) và M5 (`log1p`):** `M5` giúp cải thiện vượt bậc cho các chuyến **dưới 72 giờ** (`<24h` giảm `30.5-41.2%` và `24-72h` giảm `9.5-11.4%`). Tuy nhiên ở các chuyến đi dài trên 7 ngày (`GT_168h`), việc biến đổi ngược hàm mũ làm khuếch đại sai số ở phần đuôi nên M5 không còn giữ được ưu thế.
- **M4 (`RTMA_32` - Thời tiết):** Rất mạnh cho **`72-168h`** (đặc biệt trên `TFT` giảm hơn `8 giờ` sai số), nhưng ở vùng sát cảng (`<24h`) lại gây nhiễu nhẹ vì lúc tàu đã vào luồng cảng thì vận tốc bị chi phối bởi hoa tiêu chứ không phải gió biển.
- **M6 (Phạt nặng báo sớm):** Giúp cắt mạnh tỷ lệ báo sớm nhầm (ví dụ ở `LightGBM` từ `36.90%` xuống `27.71%`, ở `ST-GNN` từ `40.41%` xuống `26.51%`). Đổi lại, mô hình chủ động cộng thêm thời gian an toàn nên làm `MAE` tăng nhẹ (`+1.9h` đến `+8.4h`). Vì thế M6 thích hợp dùng có chọn lọc hơn là bật mặc định ở mọi chặng.
