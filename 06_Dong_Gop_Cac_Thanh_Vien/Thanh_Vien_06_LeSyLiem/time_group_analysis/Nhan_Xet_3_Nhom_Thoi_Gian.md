# Tóm tắt Kết quả Phân tích 3 Nhóm Thời gian (`<24h`, `24-72h`, `72-168h`)

- **Thành viên thực hiện:** Lê Sỹ Liêm (MSSV: `24520951`)
- **Dữ liệu nguồn:** Dự báo từng chuyến từ Runner 1 (`B0, M1, M2, M3`) và Runner 2 (`M4, M5, M6, M7`) chạy trên Kaggle.
- **Tệp số liệu đi kèm:** [time_group_metrics_by_fold.csv](time_group_metrics_by_fold.csv) (`1,638` dòng) và [time_group_metrics_summary.csv](time_group_metrics_summary.csv) (`546` dòng trung bình 3 Folds).

> **Tóm tắt nhanh cho thành viên nhóm & giảng viên:**
> - Nếu chỉ nhìn một con số sai số trung bình chung cả tuần (`~24h`) sẽ dễ hiểu nhầm độ chính xác thực tế: ở nhóm **cận cảng (`<24h`)** mô hình tốt nhất chỉ lệch **`4.05h`**, nhóm **duyên hải (`24-72h`)** lệch **`19.13h`**, còn nhóm **ngoài khơi (`72-168h`)** lệch **`52.98h`**.
> - **Biến đổi `log1p` (M5)** tốt nhất khi tàu sắp cập cảng (`<72h`), còn **dữ liệu thời tiết (M4 RTMA)** giúp giảm mạnh sai số khi tàu còn ở ngoài khơi (`72-168h`).
> - **Khoảng tin cậy phân cụm (`M7_Adaptive`)** cắt giảm tới **`168-175 giờ`** độ rộng dư thừa ở nhóm `<24h` mà vẫn giữ đúng độ phủ mục tiêu `~90%`.

---

## 1. Kiểm Chứng Độ Toàn Vẹn & Tỷ Trọng Dữ Liệu

Tổng số mẫu cộng lại từ 3 nhóm (`<24h`, `24-72h`, `72-168h`) khớp **100% (`546/546` cấu hình)** với tầng `LE_168h` trong hai tệp tổng hợp `runner1_master_horizons.csv` và `runner2_master_horizons.csv`:

| Nhóm thời gian | Cách lọc dữ liệu (`y_true`) | Việc điều độ tương ứng ở cảng biển | Số mẫu TB / Fold (`N`) | Tỷ trọng trong `LE_168h` |
|---|---|---|---:|---:|
| **`<24h`** *(Sát cảng)* | `< 24.0 giờ` | Gọi hoa tiêu, điều tàu lai dắt, chuẩn bị cầu bến ngay lập tức | `1,173,599.0` | **42.0341%** |
| **`24-72h`** *(Duyên hải)* | `24.0 <= y_true < 72.0` | Chia ca nhân công cảng (`ILWU`), xếp lịch cẩu giàn, giải phóng bãi | `996,077.3` | **35.6778%** |
| **`72-168h`** *(Ngoài khơi)* | `72.0 <= y_true <= 168.0` | Xếp lịch đón tàu dài ngày, điều chỉnh tốc độ tàu từ xa | `622,317.0` | **22.2881%** |
| **Tổng `LE_168h`** | `<= 168.0 giờ (7 ngày)` | Toàn bộ cửa sổ lập kế hoạch 1 tuần của cảng | **`2,791,993.3`** | **100.0000%** |

*(Ghi chú: Khi kiểm tra lại trung bình có trọng số `MAE` của 3 nhóm với bảng tổng hợp gốc, độ lệch tối đa chỉ là `0.0057h` do làm tròn hiển thị CSV).*

---

## 2. Kết Quả Mô Hình Nền (`Baseline B0`) trên 7 Mô Hình

Bảng trung bình qua 3 Folds tại cấu hình nền `00_Baseline (B0)`:

| Mô hình | `<24h` MAE (h) | `<24h` Dự báo sớm (%) | `<24h` Sát trong 3h (%) | `24-72h` MAE (h) | `24-72h` Dự báo sớm (%) | `72-168h` MAE (h) | `72-168h` Độ lệch TB (h) | `72-168h` Dự báo sớm (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bi-LSTM** | 5.9774 | 32.1112 | 44.8467 | 22.3677 | 50.1570 | 60.2395 | -29.7988 | 71.5615 |
| **CatBoost** | 8.1765 | 20.0112 | 26.2488 | **21.5923** | **43.2484** | 61.7973 | **-22.9383** | **63.9732** |
| **LightGBM** | 7.8389 | **16.6130** | 27.8945 | 21.8496 | 43.3039 | 61.1489 | -25.4055 | 64.9711 |
| **PatchTST** | **5.3809** | 42.7405 | **46.1298** | 22.0574 | 54.5975 | 61.2605 | -32.0906 | 69.6583 |
| **ST-GNN** | 8.1548 | 23.4786 | 29.2244 | 22.9179 | 44.7786 | **59.8313** | -25.7761 | 65.4998 |
| **TFT** | 6.8905 | 26.6135 | 32.9311 | 21.7364 | 49.4623 | 61.0500 | -29.6919 | 68.7737 |
| **XGBoost** | 6.8697 | 21.3936 | 35.2902 | 21.9610 | 43.6672 | 61.2846 | -23.6300 | 64.6695 |

![Baseline B0 7 models](fig_baseline_b0_7models.png)

**Điểm đáng chú ý từ mô hình nền `B0`:**
1. **Sai số tăng mạnh theo khoảng cách thời gian:** Nhóm `<24h` chỉ lệch `5.38h - 8.18h`, nhóm `24-72h` lệch `21.59h - 22.92h`, còn nhóm `72-168h` lệch tới `59.83h - 61.80h`.
2. **Xu hướng dự báo non ở chặng xa bờ (`72-168h`):** Ở vùng `<24h`, các mô hình ít khi báo sớm nhầm (`16.61% - 42.74%`). Nhưng ra ngoài khơi `72-168h`, cả 7 mô hình đều dự báo thời gian ngắn hơn thực tế (`-22.94h` đến `-32.09h`), khiến **tới `63.97% - 71.56%` chuyến tàu đến trễ hơn giờ hẹn**, dễ làm cảng sắp xếp công nhân chờ bị hụt.

---

## 3. Tác Động của Các Cải Tiến (`M1 - M7`) Theo Từng Nhóm Thời Gian

![Ablation XGBoost](fig_ablation_xgboost.png)

### 3.1. Nhóm `<24h` (Sát cảng)
- **Đóng góp lớn nhất đến từ `M5 (biến đổi log1p)`:** Khi đưa biến mục tiêu về thang logarit, mô hình tập trung học chi tiết các mốc thời gian ngắn rất tốt:
  - **`TFT ST1_mi16_log1p`** đạt sai số thấp nhất: **`4.0486h`** (`RMSE = 6.6742h`, tỷ lệ dự báo sát trong vòng 3 giờ đạt **`59.2139%`**).
  - **`XGBoost T1_all20_log1p`** giảm sai số từ `6.8697h` (`B0`) xuống **`4.5072h`** (`-34.39%`), tỷ lệ sát trong 3h tăng từ `35.29%` lên **`54.5281%`**.
  - **`CatBoost ST2_mi12_log1p`** giảm từ `8.1765h` (`B0`) xuống **`4.6151h`** (`-43.56%`), tỷ lệ sát trong 3h đạt **`52.8914%`**.
- **Đặc trưng hình học & động học (`M3 EXP1_G1 / EXP6_ALL`):** Giúp giảm sai số ổn định trên mô hình cây và đồ thị (`XGBoost EXP6_ALL`: `6.1679h`, `ST-GNN EXP1_G1`: `6.0576h`).

### 3.2. Nhóm `24-72h` (Duyên hải)
- **`M5 (T1_all20_log1p / ST2_mi12_log1p)` tiếp tục dẫn đầu:** Hạ sai số TB xuống vùng `19.1h - 19.4h` (`CatBoost T1`: **`19.1253h`**, `XGBoost T1`: **`19.1948h`**, `CatBoost ST2`: **`19.2322h`**) và nâng tỷ lệ khớp trong 3h từ `~8.3%` lên **`10.96% - 11.90%`**.
- *(Ghi chú về `CatBoost M6`):* Các biến thể `A2.0`/`V2`/`V3` của CatBoost tuy có `MAE` `18.02h - 18.30h` ở nhóm này nhưng lại tăng tỷ lệ dự báo sớm lên `57.8% - 61.7%`, đi ngược mục tiêu tránh gọi công nhân chờ hụt.

### 3.3. Nhóm `72-168h` (Ngoài khơi)
- **Thời tiết biển (`M4_RTMA`) trên mô hình `TFT` vượt trội rõ rệt:** Nhờ bổ sung 12 biến gió, sóng, áp suất từ NOAA RTMA, **`TFT RTMA_32`** giảm sai số ở chặng ngoài khơi từ `61.0500h` (`B0`) xuống còn **`52.9819h`** (**giảm `-8.0681h`**, tức `-13.22%`; `AsymCost` giảm từ `11,959.93` xuống **`9,322.62`**). Dữ liệu thời tiết phát huy tác dụng mạnh nhất khi tàu còn đi ngoài biển từ 3 đến 7 ngày.
- Tiếp theo là **`TFT M3 EXP1_G1`** (**`56.3928h`**), **`Bi-LSTM EXP1_G1`** (**`57.5347h`**) và **`CatBoost ST2_mi12_log1p`** (**`57.7898h`**).

### 3.4. Đánh Đổi của Hàm Phạt Bất Đối Xứng (`M6`)
- Khi phạt nặng việc báo tàu đến sớm hơn thực tế (`V2`, `V3`), tỷ lệ báo sớm (`Underprediction_pct`) giảm rất mạnh:
  - Trên **`XGBoost`** (`B0 -> V2 -> V3`): `<24h` giảm `21.39% -> 13.73% -> 13.10%`; `24-72h` giảm `43.67% -> 34.93% -> 32.65%`; `72-168h` giảm `64.67% -> 57.98% -> 55.85%`.
  - Trên **`ST-GNN`** (`B0 -> V3`): `<24h` giảm từ `23.48%` xuống **`7.85%`**; `24-72h` giảm `44.78% -> 30.79%`; `72-168h` giảm `65.50% -> 55.02%`.
- **Cái giá đánh đổi:** Sai số tuyệt đối `MAE` tăng nhẹ trên cả 3 nhóm (ví dụ `XGBoost V2`: `<24h` lên `9.56h`, `24-72h` lên `27.06h`, `72-168h` lên `65.10h`). Điều này cho thấy cần cân đối giữa chi phí gọi công nhân sớm và thời gian tàu chờ vào bến.

### 3.5. Hiệu Quả Khoảng An Toàn Phân Cụm (`M7_Adaptive`)

![M7 Intervals 3 groups](fig_m7_intervals.png)

So với cách tạo khoảng tin cậy 90% dùng chung một độ rộng cho mọi tàu (`B0`), cách chia cụm theo chặng hải trình và loại tàu (`M7_Adaptive`) mang lại sự cân bằng hợp lý hơn hẳn:
- **Nhóm `<24h`:** `B0` tạo ra khoảng an toàn thừa thãi (độ rộng `714.07h - 724.88h`, phủ tới `99.40% - 99.88%`). **`M7_Adaptive`** thu gọn lại còn **`546.04h - 550.05h`** (**giảm `~168h - 175h`**) mà vẫn đạt độ phủ chuẩn **`89.05% - 90.94%`**.
- **Nhóm `24-72h`:** Giữ ổn định độ phủ **`90.83% - 92.00%`** (`MPIW = 745.73h - 758.07h`).
- **Nhóm `72-168h`:** Chủ động nới nhẹ khoảng an toàn (`MPIW = 768.53h - 777.95h`) để cải thiện độ phủ từ `78.40% - 80.69%` lên **`81.75% - 82.24%`**.
