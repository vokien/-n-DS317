# Nội Dung Slide Phần 6 & Phần 8 (Bàn Giao Cho TV07 - Trần Hồng Lĩnh)

- **Người soạn:** Lê Sỹ Liêm (TV06 - MSSV: `24520951`) | **Người dựng slide:** Trần Hồng Lĩnh (TV07)
- **Dự án:** `DS317.R11` - Nhóm 03 | **Chuẩn thực nghiệm:** `Engine v2.1` (`3 seeds [42, 100, 999]` x `3 Expanding Folds`, dữ liệu đã **bút danh hóa**)
- **Ghi chú ký hiệu nhanh:** `✓` đạt / nên giữ | `✗` loại / không bật | `↓` giảm (tốt hơn) | `↑` tăng (xấu hơn) | `⚠` cảnh báo giới hạn
- **Quy tắc nhãn ưu tiên:** `[Cốt lõi]` = bắt buộc giữ khi thuyết trình | `[Tùy chọn]` = giữ nếu dư thời gian hoặc để trả lời phản biện
- **Ranh giới dữ liệu:** Số liệu `C2/C3`, `WAPE/MASE`, `CV%`, Đợt `24`, Đợt `27` đã chạy lại **sau RTMA `q1..q4`**; số liệu 5 khoảng rời, `M7+`, `Wilcoxon-Holm` và đòn bẩy ROI 5 khoảng rời trích từ nguồn **`pre-RTMA 2026-12-10`** (không trộn chéo hai nguồn trong cùng một phép trừ).

---

## PHẦN 6: KẾT QUẢ THỰC NGHIỆM & KIỂM ĐỊNH (3 Slide Cốt Lõi + 1 Slide Tùy Chọn)

### Slide 6.1 `[Cốt lõi]` - Kết quả chính `C2/C3` sau RTMA `q1..q4` & Phân rã 5 khoảng rời

**Thông điệp 1 dòng:** *Tách chiến lược theo cự ly: `C3_Full_Log1p` thắng lớn trong `<= 168h`; `C2_Plus_M4_M8` bền hơn ở tàu viễn dương `> 168h`.*

- **Sau RTMA `q1..q4` (đơn vị: giờ, TB 3 seeds x 3 folds):**
  - `C2_Plus_M4_M8` dẫn đầu toàn tập (`All`): **`XGBoost 106.5993h`** (`WAPE 71.96%`, `MASE 0.8190`) | **`CatBoost 106.6108h`** (`WAPE 71.97%`, `MASE 0.8191`, `R2_All 0.0565`, `AsymCost 170,835.25`).
  - `C3_Full_Log1p` dẫn đầu cửa sổ tác nghiệp (`LE_168h`): **`XGBoost 20.9445h`** (`WAPE 47.50%`, `MASE 0.6647`, `R2_LE168 0.2211`, `All 107.1672h`) | `CatBoost 21.0378h` (`R2_LE168 0.2264`) | `LightGBM 21.1130h`.
- **Ý nghĩa chỉ số dễ hiểu:** `MAE` = lệch trung bình theo giờ | `WAPE` = tỷ lệ sai số so với tổng thời gian thực | `MASE < 1` = tốt hơn cách đoán trung vị ngây thơ | `Within_3h` = % lượt đoán đúng trong vòng 3 giờ.

| Khoảng thời gian (`Target_Hours`) | Tỷ trọng | `B0` tốt nhất (`MAE`) | Tốt nhất `C2 / C3` (`MAE` / `WAPE`) | Xu hướng | Gợi ý nghiệp vụ |
| :--- | :---: | :---: | :--- | :---: | :--- |
| **`H1_LE_24h` `[0, 24]h`** | `33.56%` | `PatchTST 5.9706h` | `C3 TFT 4.0604h` (`40.70%`, `Within_3h 59.16%`) | `↓ -31.99%` | Hoa tiêu, tàu lai, tổ công nhân ILWU |
| **`H2a_24_48h` `(24, 48]h`** | `17.36%` | `TFT 16.9027h` | `C3 XGBoost 14.2145h` (`40.59%`) | `↓ -15.90%` | Khóa ca trực cẩu bờ STS |
| **`H2b_48_72h` `(48, 72]h`** | `10.64%` | `Bi-LSTM 29.6070h` | `C3 XGBoost 25.8693h` (`43.88%`) | `↓ -12.62%` | Điều phối cầu bến & bãi container |
| **`H3_72_168h` `(72, 168]h`** | `17.49%` | `CatBoost 61.4839h` | `C3 CatBoost 56.5078h` (`51.58%`) | `↓ -8.09%` | Khuyến nghị tốc độ (`slow-steaming`) |
| **`H4_GT_168h` `> 168h`** | `20.95%` | `LightGBM 429.6579h` | `C2 ST-GNN 419.1441h` (`77.61%`) | `↓ -2.45%` | Lập lịch viễn dương (tránh `log1p`) |
| **`LE_168h` (`<= 7` ngày)** | `79.05%` | `Bi-LSTM 24.2674h` | `C3 XGBoost 20.9209h` (`47.45%`) | `↓ -13.79%` | Cửa sổ điều độ trực tiếp của cảng |

- *Ghi chú nguồn trên slide:* Dòng đầu (`C2/C3`, `WAPE/MASE`) là **sau RTMA `q1..q4`**; bảng phân rã 5 khoảng rời trích từ `benchmark_5horizons_mean_std.csv` (**`pre-RTMA 2026-12-10`**).
- **Lời dẫn gợi ý (Speaker note):** *Gần 80% dữ liệu rơi vào vòng 7 ngày tới - đây là lúc cảng thực sự phân công người và cẩu. Ở nhóm này, mô hình `C3 XGBoost` kéo sai số xuống còn ~20.94 giờ (giảm gần 32% ở chặng dưới 24 giờ so với mô hình thô). Riêng tàu còn cách hơn 1 tuần thường neo chờ khó lường, nên hệ thống dùng nhánh `C2` không lấy log để ổn định hơn.*

---

### Slide 6.2 `[Cốt lõi]` - Nâng cấp 7 Baseline (Đợt 24) & Bản Demo (Đợt 27)

**Thông điệp 1 dòng:** *Tối ưu tham số `Optuna TPE` + trộn checkpoint giúp 3 mô hình cây dẫn đầu rõ rệt; `CatBoost quantile_log` cực mạnh ở chặng gần cảng `0-24h`.*

- **Đợt 24 (sau RTMA `q1..q4`, cột `Gộp <= 168h`, đơn vị: giờ, TB 3 seeds/fold, `eval_sha256` khớp 100%):**

| Mô hình / Cấu hình đại diện Đợt 24 | Vai trò | `Fold 1` | `Fold 2` | `Fold 3` | TB 3 Fold | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`cat_tpe_disagreement_grouped_mix`** (`CatBoost`) | Đa ckpt | `19.840` | `18.788` | `19.702` | **`19.443`** | `✓` Tốt nhất toàn Đợt 24 |
| `lgb_c3_disagreement_grouped_mix` (`LightGBM`) | Đa ckpt | `19.895` | `18.951` | `19.769` | `19.538` | `✓` Top 2 nhóm cây |
| **`xgb_tpe_two_checkpoint`** (`XGBoost`) | Đa ckpt | `20.038` | `19.056` | `19.679` | `19.591` | `✓` Gọn 2 checkpoint |
| **`xgb_tpe_macro_hours`** (`XGBoost`) | 1 ckpt | `19.988` | `19.384` | `19.989` | `19.787` | `✓` Đơn mô hình tốt nhất |
| `tft_c3_disagreement_grouped_mix` (`TFT`) | Đa ckpt | `22.049` | `20.143` | `21.163` | `21.118` | Dẫn đầu nhóm học sâu |
| `bilstm_tpe_disagreement_grouped_mix` (`Bi-LSTM`) | Đa ckpt | `22.300` | `20.230` | `21.234` | `21.255` | Ổn định nhóm chuỗi |
| `patchtst_tpe_three_checkpoint` (`PatchTST`) | Đa ckpt | `22.036` | `20.219` | `21.528` | `21.261` | Tốt ở `Fold 1-2` |
| `stgnn_tpe_three_checkpoint` (`ST-GNN`) | Đa ckpt | `22.362` | `20.593` | `21.454` | `21.470` | Tận dụng đồ thị cảng |

- **Đợt 27 Demo (`CatBoost | quantile_log` - sau RTMA `q1..q4`, 3 seeds/fold):**
  - Sai số `0-24h`: **`4.139 / 3.383 / 3.295h`** (`Fold 1 / 2 / 3`, TB `3.606h`) | Gộp `<= 168h`: `20.869 / 19.696 / 20.272h` (TB `20.279h`).
  - Kiểm chứng trực tiếp `demo_sample_3000.parquet` (`Seed 42 - Fold 3`): `0-24h MAE = 0.26h`, `<= 168h MAE = 22.27h`, `M7+ E4` phủ `99.33%` (`MPIW = 330.63h`).
- **Tóm tắt Đợt 25-26:** `hist3h` và `quantile_log` thua nhóm `TPE` đa checkpoint ở `MAE` gộp `<= 168h` (riêng `quantile_log` nổi bật ở `0-24h` và `rf_blend_by_pred` hữu ích cho DL); loại bỏ `physical`, `ordinal` và `ols_full` do sai số phân kỳ (`ols_full`: `100.9-152.6h`).
- **Lời dẫn gợi ý (Speaker note):** *Khi tối ưu thêm bằng Optuna TPE và phối hợp nhiều mốc huấn luyện (disagreement mix), cả 3 mô hình dạng cây (CatBoost, LightGBM, XGBoost) đều vượt xa nhóm học sâu khoảng 1.5 đến 2 giờ. Nếu chỉ muốn chạy 1 mô hình nhẹ thì chọn `xgb_tpe_macro_hours`; còn cho màn hình Demo tàu cận cảng dưới 24 giờ, `CatBoost quantile_log` chỉ lệch trung bình khoảng 3.3 đến 4.1 giờ.*

---

### Slide 6.3 `[Cốt lõi]` - Kiểm định `Wilcoxon-Holm` hai phía & Độ ổn định `CV%`

**Thông điệp 1 dòng:** *Cải thiện của `C3` và `M7+` là thật về mặt thống kê, không phải ăn may - nhưng bắt buộc tách rõ chiều giảm/tăng để tránh bẫy kết luận.*

- **Phương pháp:** Kiểm định cặp `Wilcoxon` hai phía theo từng chuyến (`trip_id`) trên `9` lượt (`3 seeds x 3 folds`), hiệu chỉnh `Holm-Bonferroni (alpha = 0.05)`. Luôn tách **"có ý nghĩa 9/9"** khỏi **"giảm (tốt hơn) hay tăng (xấu hơn)"**.

| Cặp đối chứng (nguồn `pre-RTMA 2026-12-10`) | Ý nghĩa `9/9` | `↓` Giảm (tốt) | `↑` Tăng (xấu) | Kết luận ngắn gọn |
| :--- | :---: | :---: | :---: | :--- |
| **`C3_Full_Log1p` vs `B0`** (`All` & `LE_168h`, `MAE`) | `7 / 7` | **`7 / 7`** | `0 / 7` | `✓` Toàn bộ 7 mô hình giảm chắc chắn |
| **`M6 V3_a2.5` vs `B0`** (`H1_LE_24h`, `MAE / AsymCost`) | `7 / 7` | `0 / 7` | **`7 / 7`** | `⚠` Phạt trễ nặng làm `H1` báo quá dư (`Winkler ↓ 7/7`) |
| **`M6 V3_a2.5` vs `B0`** (`H4_GT_168h`, `MAE / AsymCost`) | `7 / 7` | **`7 / 7`** | `0 / 7` | `✓` Giảm mạnh `-37,632.84` chi phí lệch ở tàu xa |
| **`M7+` (5 biến thể) vs `E0_M7_Adaptive`** (`735` tổ hợp) | `663 / 735` | **`570 / 735`** | **`93 / 735`** | `⚠` Phần tăng tập trung ở tầng `H4_GT_168h` |

- **Độ ổn định `CV%` sau RTMA `q1..q4` (`C3_Full_Log1p`, 9 lượt `Fold x Seed`):**
  - **Cửa sổ `LE_168h`:** **`5 / 7` mô hình đạt `CV < 5%`** (`LightGBM 3.16%`, `XGBoost 3.22%`, `ST-GNN 3.63%`, `CatBoost 3.72%`, `PatchTST 4.32%`) `✓`; `2` mô hình DL dao động hơn (`Bi-LSTM 6.14%`, `TFT 7.05%`).
  - **Toàn tập `All`:** **`7 / 7` mô hình đều có `CV > 5%`** (`5.33%-6.07%`) do biến động mùa vụ giữa các quý (`Q2/Q3/Q4`), không phải do bất ổn seed.
- *Ghi chú nguồn trên slide:* Bảng kiểm định `Wilcoxon-Holm` là **`pre-RTMA 2026-12-10`**; chỉ số `CV%` là **sau RTMA `q1..q4`**.
- **Lời dẫn gợi ý (Speaker note):** *Chúng tôi không chỉ báo điểm trung bình mà còn kiểm chứng từng chuyến tàu qua 9 lần chạy. Trên nhóm tàu trong 7 ngày, cả 7/7 mô hình C3 đều tốt hơn rõ rệt và 5/7 mô hình rất ổn định (sai lệch dưới 5%). Đặc biệt, nhờ tách rõ chiều tăng/giảm, nhóm phát hiện sớm rằng M6 và M7+ đều phát sinh tác dụng phụ ở nhóm tàu trên 7 ngày - nhờ đó thiết kế được công tắc an toàn ở Phần 8.*

---

### Slide 6.4 `[Tùy chọn]` - Chi tiết độ ổn định `CV%` & Tỷ lệ thắng `9/9` (`C3_Full_Log1p`)

**Thông điệp 1 dòng:** *Các mô hình cây vừa chính xác nhất vừa ít dao động nhất trong cửa sổ điều độ trực tiếp `<= 168h`.*

| Mô hình (`C3_Full_Log1p` sau RTMA `q1..q4`) | `LE_168h MAE` (h) | `CV% LE_168h` | Đạt `< 5%`? | `Win / 9` (`LE_168h`) | `All MAE` (h) | `CV% All` | `Win / 9` (`All`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`XGBoost`** | **`20.9445`** | `3.22%` | `✓` | `9 / 9` | `107.1672` | `5.69%` | `9 / 9` |
| **`CatBoost`** | `21.0378` | `3.72%` | `✓` | `9 / 9` | **`107.0053`** | `5.78%` | `9 / 9` |
| **`LightGBM`** | `21.1130` | **`3.16%`** | `✓` | `9 / 9` | `107.0757` | `5.87%` | `9 / 9` |
| `ST-GNN` | `22.1004` | `3.63%` | `✓` | `9 / 9` | `107.7994` | `5.33%` | `9 / 9` |
| `PatchTST` | `22.2309` | `4.32%` | `✓` | `9 / 9` | `107.9403` | **`5.33%`** | `9 / 9` |
| `Bi-LSTM` | `21.8521` | `6.14%` | `✗` | `8 / 9` | `108.1455` | `6.07%` | `9 / 9` |
| `TFT` | `21.5108` | `7.05%` | `✗` | `9 / 9` | `108.9628` | `5.87%` | `8 / 9` |

- **Lời dẫn gợi ý (Speaker note):** *Slide này dành cho câu hỏi phản biện về độ tin cậy: `CV%` toàn tập cao hơn 5% là do mùa bão/cao điểm khác nhau giữa các quý đánh giá. Trong cửa sổ tác nghiệp 7 ngày, ba mô hình cây đều thắng 9/9 lượt so với baseline thô với độ dao động chỉ 3.2% đến 3.7%.*

---

## PHẦN 8: GIÁ TRỊ NGHIỆP VỤ, `M7+` & MÔ HÌNH ROI (2 Slide Cốt Lõi)

### Slide 8.1 `[Cốt lõi]` - `M7+ Safe Conformal`: Cắt `-65.90%` chi phí bến bãi kỳ vọng

**Thông điệp 1 dòng:** *Bật `E4_Asym_Norm` trong `<= 168h` giúp thu hẹp khung dự phòng gấp 3 lần và vẫn phủ `93.75%` thực tế; `⚠` không bật cho tàu `> 168h`.*

- **Khái niệm ngắn cho người nghe phi kỹ thuật:**
  - `PICP`: % lượt tàu rơi đúng vào khung thời gian an toàn dự báo (mục tiêu `90%`).
  - `MPIW`: độ rộng trung bình của khung dự báo (giờ) - càng gọn càng dễ xếp lịch cầu bến.
  - `Exp_Berth_Cost_USD`: chi phí bến bãi kỳ vọng theo độ rộng khung và phạt khi trễ khung.
- **Biểu đồ gợi ý chèn:** [`fig9_m7_plus_3seeds_7models.png`](../Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/fig9_m7_plus_3seeds_7models.png) *(hoặc bản trong `06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/charts/`)*

| Tầng thời gian (`pre-RTMA 2026-12-10`, TB 7 mô hình) | `E0_M7_Adaptive` (`PICP` / `MPIW` / `ExpCost`) | `M7+ E4_Asym_Norm` (`PICP` / `MPIW` / `ExpCost`) | Biến động `ExpCost` | Quyết định bật |
| :--- | :---: | :---: | :---: | :---: |
| **`H1_LE_24h`** | `91.23%` / `785.55h` / `107,641.63 USD` | `95.62%` / `134.52h` / **`18,587.27 USD`** | `↓ -82.73%` | `✓` Bật `E4` |
| **`H2a_24_48h`** | `95.64%` / `995.56h` / `136,349.09 USD` | `96.28%` / `270.22h` / **`37,296.07 USD`** | `↓ -72.65%` | `✓` Bật `E4` |
| **`H2b_48_72h`** | `96.45%` / `1,058.39h` / `145,478.79 USD` | `94.76%` / `394.95h` / **`55,004.99 USD`** | `↓ -62.19%` | `✓` Bật `E4` |
| **`H3_72_168h`** | `93.56%` / `1,054.04h` / `147,383.29 USD` | `87.05%` / `629.98h` / **`90,943.70 USD`** | `↓ -38.29%` | `✓` Bật `E4` |
| **`LE_168h` (Gộp `<= 7` ngày)** | `93.42%` / `928.36h` / **`127,905.82 USD`** | **`93.75%`** / **`309.10h`** / **`43,619.82 USD`** | **`↓ -65.90%`** | **`✓` Khuyến nghị** |
| **`H4_GT_168h` (`> 7` ngày)** | **`83.48%`** / `1,041.12h` / **`190,289.59 USD`** | `68.89%` / `1,194.16h` / `276,640.18 USD` | `↑ +45.38%` | `✗` **Giữ `E0`** |

- **`⚠` Quy tắc an toàn triển khai:** `E4_Asym_Norm` chỉ kích hoạt ở tầng `<= 168h` (`H1..H3`); với `H4 > 168h` bắt buộc giữ nguyên **`E0_M7_Adaptive`** (`190,289.59 USD`).
- **Lời dẫn gợi ý (Speaker note):** *Hệ thống khung an toàn cũ gán một khoảng đệm khổng lồ gần 800 giờ cho cả tàu sắp vào bến trong ngày, khiến chi phí đặt bến đội lên rất cao. Bản nâng cấp M7+ giúp co gọn khung này 3 lần trên toàn bộ 7 ngày tới, cắt giảm 65.9% chi phí bến bãi kỳ vọng - và tự động quay về chế độ cũ với tàu còn xa hơn 1 tuần để tránh bị thiếu độ phủ.*

---

### Slide 8.2 `[Cốt lõi]` - Giá trị kinh tế & ROI 5 khoảng rời (`Base: 2,400` lượt tàu/năm)

**Thông điệp 1 dòng:** *Kịch bản trung tâm đạt lợi ích ròng **`2,539,154.95 USD/năm`**, `ROI = 1,692.77%`, hoàn vốn trong **`0.67` tháng** (chưa tính trùng `M7+`).*

- **4 chỉ số nổi bật (Banner KPI trên slide - kịch bản `Base`, MLOps `150,000 USD/năm`):**
  - Tổng giá trị gộp (`Gross`): **`2,689,154.95 USD/năm`**
  - Lợi ích ròng (`Net`): **`2,539,154.95 USD/năm`**
  - Tỷ suất hoàn vốn (`ROI`): **`1,692.77%`**
  - Thời gian hoàn vốn: **`0.67` tháng** *(~`20` ngày)*

| Nhóm đòn bẩy giá trị (nguồn `pre-RTMA 2026-12-10`) | Phạm vi áp dụng | Giá trị gộp (`USD/năm`) | Tỷ trọng |
| :--- | :---: | :---: | :---: |
| `1a-1b.` Giảm chờ công nhân ILWU + hoa tiêu/tàu lai (`C3 XGBoost`) | `H1_LE_24h` | `507,488.39` | `18.87%` |
| `1c-1d.` Khóa ca cẩu STS + điều phối bến bãi (`C3 XGBoost`) | `H2a` & `H2b` | `301,494.87` | `11.21%` |
| `1e.` Slow-steaming giảm phạt lưu tàu (`C3 XGBoost`) | `H3_72_168h` | `314,624.17` | `11.70%` |
| `1f.` Lập lịch viễn dương (`C2 XGBoost`) | `H4_GT_168h` | `199,277.45` | `7.41%` |
| `2.` Giảm sự cố trễ cầu bến (`M6 V3_a2.5 CatBoost`) | Toàn tập (`All`) | `198,344.88` | `7.38%` |
| `3.` Thu hẹp đệm tin cậy PI90 (`M7_Adaptive CatBoost`, `-102.5947h`) | `LE_168h` | **`1,167,925.19`** | **`43.43%`** |
| **Tổng `Gross` / Chi phí MLOps / `Net`** | **Đủ 5 khoảng** | **`2,689,154.95` / `150,000.00` / `2,539,154.95`** | **`100.00%`** |

- **Độ nhạy quy mô cảng:** Ngay cả khi cảng chỉ có `1,200` lượt/năm và giảm thêm `35%` lợi ích gộp (kịch bản thận trọng), dự án vẫn **dương ròng `723,975 USD/năm`** (ở `4,000` lượt/năm: `4,331,925 USD/năm` `Base`).
- **`⚠` Giả định & Chống tính trùng (`No Double-Counting`):**
  1. Dùng **tỷ trọng bản ghi (`Share_pct_mean`)** làm đại diện (proxy) để phân bổ `2,400` lượt cập cảng/năm vào 5 khoảng rời - kết quả là **ước tính theo kịch bản**, không phải số hạch toán thực tế.
  2. **Không cộng dồn `M7` và `M7+`:** Đòn bẩy số `3` (`M7_Adaptive CatBoost = 1,167,925.19 USD/năm`) và mức cắt giảm `Exp_Berth_Cost_USD` của `M7+ E4_Asym_Norm` (`127,905.82 -> 43,619.82 USD`, `-65.90%` ở Slide 8.1) đều phản ánh lợi ích thu hẹp khung bất định cầu bến ở hai góc đo khác nhau -> **tuyệt đối không cộng hai khoản này vào tổng ROI năm**.
- **Lời dẫn gợi ý (Speaker note):** *Với quy mô giả định 2,400 lượt tàu mỗi năm và chi phí vận hành AI 150,000 USD, mô hình dự kiến mang lại hơn 2.5 triệu USD giá trị ròng - kể cả khi thử thách ở kịch bản cực thận trọng vẫn dư hơn 720,000 USD. Chúng tôi cũng minh bạch hai điều: dùng tỷ trọng dữ liệu làm ước tính phân bổ lượt tàu, và không cộng chồng lợi ích giữa hai phiên bản khung an toàn M7 và M7+.*

---

## Phụ Lục Bàn Giao Nhanh Cho TV07

- **Tệp dữ liệu Excel ROI:** [`roi_model/Maritime_Logistics_ROI_Model_3Seeds.xlsx`](roi_model/Maritime_Logistics_ROI_Model_3Seeds.xlsx) | Hướng dẫn: [`roi_model/Huong_Dan_Doc_Mo_Hinh_ROI.md`](roi_model/Huong_Dan_Doc_Mo_Hinh_ROI.md)
- **Tệp phân tích gốc:** [`Phan_Tich_5_Khoang_Roi_Va_M7Plus_3Seeds.md`](time_group_analysis/Phan_Tich_5_Khoang_Roi_Va_M7Plus_3Seeds.md) | [`Tong_Hop_Kiem_Dinh_Wilcoxon_Holm_5KhoangRoi_M7Plus.md`](statistical_tests/Tong_Hop_Kiem_Dinh_Wilcoxon_Holm_5KhoangRoi_M7Plus.md)
- **Kiểm tra nhanh trước khi xuất PPTX/PDF:** Chỉ dùng dấu gạch nối ASCII `-`; ghi rõ `pre-RTMA 2026-12-10` trên bảng 5 khoảng / `M7+` / `Wilcoxon-Holm` / đòn bẩy ROI; giữ nguyên dòng `No Double-Counting` ở Slide 8.2.
