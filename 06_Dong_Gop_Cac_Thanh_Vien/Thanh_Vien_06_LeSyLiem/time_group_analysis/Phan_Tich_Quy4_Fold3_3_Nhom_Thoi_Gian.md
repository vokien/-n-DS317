# Phân tích 3 Nhóm Thời gian trên Riêng Quý 4 (`Fold_3`) & Ảnh hưởng của Lượng Dữ liệu Train

- **Nguồn dữ liệu đối soát:** [time_group_metrics_by_fold.csv](time_group_metrics_by_fold.csv), `runner1_master_horizons.csv`, `runner2_master_horizons.csv` và `bang_chi_so_troi_du_lieu_psi.csv`.

> **Kết luận trả lời nhanh cho câu hỏi: "Sai số có phải do thiếu dữ liệu train hay không?"**
> 1. **Ở chặng gần & vừa (`<24h` và `24-72h`), tăng dữ liệu train giúp giảm sai số rõ rệt:** Khi lượng dữ liệu train tăng gấp `3.43` lần từ `Fold_1` (`Q1`, `1.83 triệu` dòng) lên `Fold_3` (`Q1+Q2+Q3`, `6.28 triệu` dòng) đánh giá trên Quý 4, `MAE` trung bình toàn bộ `26 x 7` mô hình ở `<24h` giảm đều từ **`8.72h -> 7.12h -> 6.35h`**, và ở `24-72h` giảm từ **`23.81h -> 22.19h -> 21.70h`**.
> 2. **Ở chặng ngoài khơi (`72-168h`), sai số lớn (`~58.5h` ở Quý 4) KHÔNG phải chủ yếu do thiếu dữ liệu train:** Dù `Fold_3` có nhiều dữ liệu train nhất (`6.28 triệu` dòng), sai số `72-168h` vẫn ở mức cao `58.50h` và tỷ lệ dự báo sớm nhầm còn tăng lên `69.46%` (`69.58%` ở `B0`). Ngược lại ở `Fold_2` (tập train gấp `2.2x` `Fold_1`), `MAE` lại tăng vọt từ `60.85h` lên `64.36h`, cho thấy chặng ngoài khơi bị chi phối bởi **biến động thời tiết/mùa vụ và nhiễu hành trình dài** chứ không chỉ do thiếu số dòng huấn luyện.
> 3. **Giới hạn cần nói rõ khi so sánh "Train Quý 3 vs Train Quý 2":** Bộ thí nghiệm gốc chạy theo **cửa sổ mở rộng (`Expanding Window`)** chứ chưa chạy thực nghiệm tách riêng "chỉ train Q2" và "chỉ train Q3" trên cùng một tập test Q4. Vì vậy từ số liệu sẵn có ta chỉ kiểm chứng được **hiệu quả cộng dồn thêm dữ liệu tới hết Q3**, chưa tách biệt hoàn toàn ảnh hưởng của riêng Q3 so với sự thay đổi độ khó tự nhiên giữa tập test Q3 và tập test Q4.

---

## 1. Cấu trúc Các Tập Train / Test trong Kết quả Hiện có

Theo `runner1_master_horizons.csv` và `runner2_master_horizons.csv`, 3 Fold kiểm chứng được chia nối tiếp như sau:

| Fold | Tập huấn luyện (`Train_Q`) | Số dòng Fit chuẩn | Tập đánh giá (`Eval_Q`) | Tổng mẫu Eval `All` | Số mẫu trong `LE_168h` (Quý đó) |
|---|---|---:|---|---:|---:|
| **`Fold_1`** | `Q1` | `1,832,455` | **`Q2`** | `3,543,951` | `2,799,536` |
| **`Fold_2`** | `Q1 + Q2` *(gấp 2.21x)* | `4,046,198` | **`Q3`** | `3,632,498` | `2,781,585` |
| **`Fold_3`** | `Q1 + Q2 + Q3` *(gấp 3.43x)* | `6,282,714` | **`Q4` (Quý 4)** | `3,482,238` | `2,794,859` |

*(Trong Quý 4 `Fold_3`, `2,794,859` bản ghi trong `LE_168h` chia thành: `<24h` = `1,180,163` [`42.23%`], `24-72h` = `958,968` [`34.31%`], `72-168h` = `655,728` [`23.46%`]).*

---

## 2. Kết quả 3 Nhóm Thời gian tại Riêng Quý 4 (`Fold_3`)

### 2.1. Đối chiếu Baseline `B0` vs Mô hình Tốt nhất trong Riêng Quý 4

| Nhóm thời gian (Quý 4) | `B0` TB 7 mô hình `MAE` | `B0` tốt nhất ở Q4 | Cấu hình tốt nhất toàn Q4 (`MAE`) | Sát trong 3h (`Within_3h`) | Điểm đặc biệt tại Quý 4 |
|---|---:|---|---|---:|---|
| **`<24h`** (`1.18M` dòng) | `5.7130h` | `PatchTST` (`4.6834h`) | **`TFT M5 (T1_all20_log1p)` = `3.7416h`** | `58.92%` (`ST2` đạt `61.04%`) | `XGBoost M5_ST1` đạt `3.9425h`; cả 7 mô hình `M5_T1` TB chỉ còn `4.0856h`. |
| **`24-72h`** (`0.96M` dòng) | `21.4235h` | `PatchTST` (`20.5961h`) | **`CatBoost M5 (ST2_mi12_log1p)` = `18.7009h`** | `11.60%` (`XGBoost` `12.35%`) | `CatBoost M5_T1` sát nút (`18.7161h`); TB 7 mô hình `M5_T1` đạt `19.4389h`. |
| **`72-168h`** (`0.66M` dòng) | `58.4001h` | `Bi-LSTM` (`55.9435h`) | **`ST-GNN M5 (S2_mi12_raw)` = `53.4508h`** | `3.60%` (`Bi-LSTM G3` `3.93%`) | **`TFT M4 (RTMA_32)` ở riêng Q4 tăng lên `60.0102h`** (kém hơn `B0` `59.1821h`), trong khi `M3 EXP1_G1` giảm đều cả 7 mô hình (`55.92h`). |

**Phát hiện quan trọng riêng của Quý 4 (`72-168h`):**
- Trên trung bình cả 3 quý, `TFT M4 (RTMA_32)` đứng đầu nhờ thắng rất đậm ở Q2 và Q3. Nhưng **khi xét riêng Quý 4 (`Fold_3`)**, dữ liệu thời tiết RTMA không giúp `TFT` tốt hơn `B0` (`60.01h` vs `59.18h`), thay vào đó **`M3 EXP1_G1`** (nhóm đặc trưng động học & khoảng cách cốt lõi) và **`ST-GNN S2_mi12_raw` (`53.45h`)** lại là các cấu hình tốt nhất ở Quý 4.

---

## 3. So sánh Xu hướng `Fold_1 (Q2)` -> `Fold_2 (Q3)` -> `Fold_3 (Q4)`: Có phải Do Thiếu Dữ liệu Train?

Bảng tổng hợp trung bình toàn bộ **26 biến thể x 7 mô hình (`182` cấu hình)** và riêng **Baseline `B0`**, **`M5 (T1_all20_log1p)`** qua 3 Folds:

| Nhóm thời gian | Fold (Train -> Eval) | TB `26 x 7` `MAE` (h) | `B0` `MAE` (h) | `M5_T1` `MAE` (h) | TB `26 x 7` `RMSE` (h) | `B0` Báo sớm (`Under %`) | TB `26 x 7` Sát 3h (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`<24h`** | `Fold_1` (`Q1 -> Q2`) | `8.7195` | `8.6639` | `5.4410` | `12.6157` | `20.38%` | `27.65%` |
| **`<24h`** | `Fold_2` (`Q1+Q2 -> Q3`) | `7.1152` | `6.7468` | `4.5123` | `10.9474` | `26.05%` | `34.36%` |
| **`<24h`** | `Fold_3` (`Q1+Q2+Q3 -> Q4`) | **`6.3536`** | **`5.7130`** | **`4.0856`** | **`8.9552`** | `31.98%` | **`38.21%`** |
| **`24-72h`** | `Fold_1` (`Q1 -> Q2`) | `23.8120` | `23.0269` | `21.0228` | `32.4399` | `44.22%` | `8.77%` |
| **`24-72h`** | `Fold_2` (`Q1+Q2 -> Q3`) | `22.1859` | `21.7563` | `19.4111` | `30.2803` | `45.05%` | `9.18%` |
| **`24-72h`** | `Fold_3` (`Q1+Q2+Q3 -> Q4`) | **`21.6969`** | **`21.4235`** | `19.4389` | **`27.9761`** | `51.83%` | `9.11%` |
| **`72-168h`** | `Fold_1` (`Q1 -> Q2`) | `60.8488` | `60.8587` | `60.5605` | `75.8021` | `66.67%` | `2.95%` |
| **`72-168h`** | `Fold_2` (`Q1+Q2 -> Q3`) | **`64.3649`** | **`63.5748`** | `61.9627` | **`80.7499`** | `64.80%` | `3.01%` |
| **`72-168h`** | `Fold_3` (`Q1+Q2+Q3 -> Q4`) | **`58.4975`** | **`58.4001`** | `58.2088` | **`73.6838`** | **`69.58%`** | **`3.23%`** |

### Diễn giải trực tiếp cho giả thuyết "Thiếu dữ liệu train":

1. **Dữ liệu không bị trôi nặng về phân phối đầu vào (`PSI = 0.01752 < 0.1`):** Chỉ số ổn định quần thể `PSI` từ `bang_chi_so_troi_du_lieu_psi.csv` xác nhận cấu trúc đặc trưng đầu vào giữa các giai đoạn ổn định.
2. **Tại `<24h` và `24-72h`, thêm dữ liệu train giúp mô hình học tốt hơn rõ rệt rồi bắt đầu bão hòa:**
   - Từ `Q1` (`1.83M`) lên `Q1+Q2` (`4.05M`), `MAE` vùng `<24h` giảm mạnh `-1.60h` (`-18.4%`), từ `Q1+Q2` lên `Q1+Q2+Q3` (`6.28M`) giảm tiếp `-0.76h` (`-10.7%`).
   - Ở vùng `24-72h`, bước nhảy `Fold_1 -> Fold_2` giảm `-1.63h`, nhưng sang `Fold_2 -> Fold_3` chỉ còn giảm `-0.49h` (riêng `M5_T1` đi ngang `19.41h -> 19.44h`), chứng tỏ mô hình đã **chạm ngưỡng bão hòa dữ liệu** quanh mức `4-6 triệu` dòng cho chặng duyên hải.
3. **Tại `72-168h`, sai số `~58.5h` ở Quý 4 KHÔNG giải quyết được bằng việc tăng số lượng dòng train:**
   - Nếu chỉ do thiếu dữ liệu train, `Fold_2` (`4.05M` dòng) phải tốt hơn `Fold_1` (`1.83M` dòng), nhưng thực tế `Fold_2` lại **tệ hơn rõ rệt** (`MAE` tăng từ `60.85h` lên `64.36h`, `RMSE` tăng từ `75.80h` lên `80.75h`).
   - Dù lên `Fold_3` (`6.28M` dòng, test Quý 4) sai số hạ về `58.50h` và `RMSE` giảm còn `73.68h`, tỷ lệ dự báo sớm nhầm (`Underprediction_pct`) tại Q4 lại tăng lên đỉnh **`69.58%`** (`B0`) và **`72.19%`** (`M5_T1`). Điều này khẳng định nút thắt ở chặng 3-7 ngày là **thiếu thông tin biến cố dọc tuyến (cập nhật AIS thời gian thực, tắc cảng đích, đổi hành trình giữa biển)** chứ không phải thiếu dữ liệu lịch sử để train.

---

## 4. Kết luận về Câu hỏi "Train Quý 3 có tốt hơn Train Quý 2 khi test trên Quý 4 không?"

- **Từ dữ liệu đã có (không chạy train lại trên Kaggle):** So sánh giữa `Fold_2` (`Train Q1+Q2`) và `Fold_3` (`Train Q1+Q2+Q3`, tức có bổ sung dữ liệu Q3) cho thấy `Fold_3` đạt `MAE` thấp hơn ở cả 3 nhóm thời gian (`6.35h < 7.12h`, `21.70h < 22.19h`, `58.50h < 64.36h`) và `RMSE` giảm mạnh nhất (`8.96h`, `27.98h`, `73.68h`).
- **Lưu ý phương pháp khoa học (cần ghi nhận trung thực nếu đưa vào báo cáo):** Vì bộ dữ liệu chuẩn đánh giá `Fold_2` trên `Q3` còn `Fold_3` trên `Q4`, ta **chưa thể tách biệt tuyệt đối** phần cải thiện của `Fold_3` là do *"có thêm dữ liệu train Q3"* hay do *"chuyển động tàu trong Quý 4 ổn định hơn Quý 3"*. Để trả lời dứt điểm câu hỏi so sánh trực tiếp `Train Q2` vs `Train Q3` trên cùng một tập kiểm thử cố định, cần thiết kế thêm 1 thí nghiệm phụ trên Kaggle giữ cố định `Eval = Q4` và thay đổi duy nhất tập train (`Only Q2` vs `Only Q3` vs `Q1+Q2+Q3`).
