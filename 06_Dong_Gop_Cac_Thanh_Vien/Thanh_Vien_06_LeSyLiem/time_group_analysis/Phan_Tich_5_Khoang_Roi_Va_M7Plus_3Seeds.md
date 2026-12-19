# Phân Tích Thực Nghiệm Theo 5 Khoảng Rời Và Safe Conformal `M7+` (Engine v2.1 - 3 Seeds)

- **Người thực hiện:** Lê Sỹ Liêm (TV06 - MSSV: `24520951`)
- **Phạm vi dữ liệu:** `Engine v2.1 (Zero Leakage)` - `3 Seeds [42, 100, 999]` × `3 Expanding Folds` (`Q1 -> Q2`, `Q1-Q2 -> Q3`, `Q1-Q3 -> Q4`), đánh giá trên `~3.49M` bản ghi/Fold.
- **Nguồn chân lý sử dụng:**
  - `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv` (`2,408` dòng = `43` biến thể × `7` mô hình × `8` tầng thời gian)
  - `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/m7_plus_summary_12strata.csv` (`588` dòng = `7` biến thể `M7+` × `7` mô hình × `12` tầng)
  - `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wape_mase_summary_3seeds.csv` & `stability_9runs_fold_seed_3seeds.csv`
- **Tệp bảng CSV đã xuất kèm:**
  - [summary_5horizons_best_by_module.csv](summary_5horizons_best_by_module.csv) (`344` dòng)
  - [summary_5horizons_b0_vs_c3_7models.csv](summary_5horizons_b0_vs_c3_7models.csv) (`168` dòng)
  - [summary_m7_plus_12strata_7models.csv](summary_m7_plus_12strata_7models.csv) (`77` dòng = `11` tầng xuất từ `12` tầng nguồn sau khi lọc bỏ tầng gộp cũ, giữ nguyên `H2a` và `H2b`, lấy trung bình `7` mô hình)
  - [summary_wape_mase_stability_9runs.csv](summary_wape_mase_stability_9runs.csv) (`303` dòng)

> **Lưu ý ranh giới nguồn số liệu (`pre-RTMA 2026-12-10`):** Các tệp nguồn `benchmark_5horizons_mean_std.csv` và `m7_plus_summary_12strata.csv` được sinh ngày **`pre-RTMA 2026-12-10`** (trước đợt chạy lại thời tiết NOAA RTMA `q1..q4`), trong khi `wape_mase_summary_3seeds.csv` và `stability_9runs_fold_seed_3seeds.csv` đã cập nhật sau RTMA `q1..q4` (`summary_wape_mase_stability_9runs.csv`). Do đó, kết quả GBDT trên `benchmark_5horizons_mean_std.csv` có chênh lệch nhỏ so với bản tổng hợp `09_.../10_...` sau RTMA `q1..q4` (ví dụ `B0 LightGBM MAE All = 109.2057h` trên `benchmark_5horizons` so với `XGBoost 109.1404h` trên `00_Baseline`; `C3 XGBoost LE_168h = 20.9209h` trên `benchmark_5horizons` so với **`20.9445h`** trên `10_...` sau RTMA `q1..q4`). Toàn bộ phân tích theo 5 khoảng rời dưới đây trích trực tiếp từ `benchmark_5horizons_mean_std.csv` và `m7_plus_summary_12strata.csv` (`pre-RTMA 2026-12-10`) để đảm bảo đối khớp nội tại 100%, không trộn chéo số liệu.
>
> **Lưu ý không cộng dồn (`No Double-Counting`):** Giá trị quy đổi của Đòn bẩy số 3 (`M7_Adaptive CatBoost = 1,167,925.19 USD/năm` trên `LE_168h`) và mức cắt giảm `Exp_Berth_Cost_USD` của `M7+ E4_Asym_Norm` đều đo hiệu quả thu hẹp khoảng bất định cầu bến ở hai góc nhìn khác nhau; tuyệt đối không cộng dồn hai khoản này vào tổng ROI năm.

---

## 1. Hệ Phân Tầng Thời Gian Chuẩn: 5 Khoảng Rời + 3 Tầng Tổng

| Nhóm tầng | Ký hiệu chuẩn | Khoảng giá trị `Target_Hours` | Tỷ trọng Eval (`B0`) | Ý nghĩa điều độ cảng biển |
| :--- | :--- | :---: | :---: | :--- |
| **Tầng tổng** | `All` | Toàn bộ `(0, +inf)` | `100.00%` | Đánh giá tổng thể toàn hệ thống |
| **Tầng tổng** | `LE_168h` | `<= 168h` (`<= 7` ngày) | `79.05%` | Cửa sổ tác nghiệp trực tiếp của cầu bến, nhân công, hoa tiêu |
| **Tầng tổng** | `GT_168h` | `> 168h` (`> 7` ngày) | `20.95%` | Tàu viễn dương hoặc tàu neo đậu dài ngày ngoài phao |
| **Khoảng 1** | `H1_LE_24h` | `[0, 24]h` | `33.56%` | Tàu cận cảng: điều động hoa tiêu, tàu lai, tổ đội bốc dỡ ILWU |
| **Khoảng 2** | `H2a_24_48h` | `(24, 48]h` | `17.36%` | Dự báo trung hạn gần: khóa ca trực cẩu bờ STS |
| **Khoảng 3** | `H2b_48_72h` | `(48, 72]h` | `10.64%` | Dự báo trung hạn xa: điều phối kế hoạch cầu bến và bãi container |
| **Khoảng 4** | `H3_72_168h` | `(72, 168]h` | `17.49%` | Vùng ngoài khơi 3-7 ngày: khuyến nghị tốc độ hành trình (`slow-steaming`) |
| **Khoảng 5** | `H4_GT_168h` | `> 168h` | `20.95%` | Trùng phạm vi `GT_168h`: đánh giá độ bền dự báo đường dài và tàu chờ neo |

---

## 2. Kết Quả So Sánh Mô Hình Tốt Nhất Theo 5 Khoảng Rời (`B0` vs `C2_Plus_M4_M8` vs `C3_Full_Log1p`)

| Tầng / Khoảng | Tỷ trọng (`B0`) | `B0` tốt nhất (`MAE` / `WAPE` / `Within_3h`) | `C2_Plus_M4_M8` tốt nhất (`MAE` / `WAPE`) | `C3_Full_Log1p` tốt nhất (`MAE` / `WAPE` / `Within_3h`) | Mức cải thiện (`B0` -> `C3/C2`) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`All`** | `100.00%` | `LightGBM`: `109.2057h` / `73.71%` / `15.62%` | **`XGBoost`: `106.2176h` / `71.73%`** | `PatchTST`: `106.5742h` / `71.99%` / `22.82%` | `C2` giảm `-2.9881h` (`-2.74%`) |
| **`LE_168h`** | `79.05%` | `Bi-LSTM`: `24.2674h` / `55.03%` / `21.64%` | `XGBoost`: `22.9350h` / `52.02%` | **`XGBoost`: `20.9209h` / `47.45%` / `28.76%`** | `C3` giảm **`-3.3465h` (`-13.79%`)** |
| **`H1_LE_24h`** | `33.56%` | `PatchTST`: `5.9706h` / `59.87%` / `40.26%` | `PatchTST`: `5.6375h` / `56.52%` | **`TFT`: `4.0604h` / `40.70%` / `59.16%`** | `C3` giảm **`-1.9102h` (`-31.99%`)** |
| **`H2a_24_48h`** | `17.36%` | `TFT`: `16.9027h` / `48.27%` / `10.54%` | `XGBoost`: `16.5388h` / `47.22%` | **`XGBoost`: `14.2145h` / `40.59%` / `13.72%`** | `C3` giảm **`-2.6882h` (`-15.90%`)** |
| **`H2b_48_72h`** | `10.64%` | `Bi-LSTM`: `29.6070h` / `50.22%` / `7.22%` | `XGBoost`: `28.1140h` / `47.68%` | **`XGBoost`: `25.8693h` / `43.88%` / `7.75%`** | `C3` giảm **`-3.7377h` (`-12.62%`)** |
| **`H3_72_168h`** | `17.49%` | `CatBoost`: `61.4839h` / `56.12%` / `2.56%` | `XGBoost`: `58.1747h` / `53.10%` | **`CatBoost`: `56.5078h` / `51.58%` / `3.31%`** | `C3` giảm **`-4.9761h` (`-8.09%`)** |
| **`H4_GT_168h`** | `20.95%` | `LightGBM`: `429.6579h` / `79.52%` / `0.44%` | **`ST-GNN`: `419.1441h` / `77.61%`** | `PatchTST`: `425.1990h` / `78.73%` / `0.40%` | `C2` giảm **`-10.5138h` (`-2.45%`)** |

### So sánh trực tiếp 1-1 `XGBoost` (`B0` vs `C3_Full_Log1p` vs `C2_Plus_M4_M8` cho mô hình ROI)

| Khoảng thời gian | `B0 XGBoost MAE (h)` | `C3 XGBoost MAE (h)` | Giảm `MAE` (`B0 -> C3`) | `B0 Within_3h (%)` | `C3 Within_3h (%)` | `C2 XGBoost MAE (h)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`H1_LE_24h`** | `6.6445` | `4.2937` | `-2.3508h` (`-35.38%`) | `38.51%` | `56.25%` | `6.2555` |
| **`H2a_24_48h`** | `17.2808` | `14.2145` | `-3.0663h` (`-17.74%`) | `10.51%` | `13.72%` | `16.5388` |
| **`H2b_48_72h`** | `29.7068` | `25.8693` | `-3.8375h` (`-12.92%`) | `6.10%` | `7.75%` | `28.1140` |
| **`H3_72_168h`** | `61.9647` | `56.5203` | `-5.4444h` (`-8.79%`) | `2.79%` | `3.63%` | `58.1747` |
| **`H4_GT_168h`** | `430.1197` | `431.2155` | `+1.0958h` (`+0.25%`) | `0.39%` | `0.44%` | `420.5189` |
| **`LE_168h`** | `24.3093` | `20.9209` | `-3.3884h` (`-13.94%`) | `20.10%` | `28.76%` | `22.9350` |
| **`All`** | `109.3237` | `106.8709` | `-2.4528h` (`-2.24%`) | `15.98%` | `22.84%` | `106.2176` |

**Nhận định cốt lõi từ bảng 5 khoảng rời:**
1. **Tác dụng cực mạnh của `C3_Full_Log1p` trong cửa sổ tác nghiệp `<= 168h`:** Ở cận cảng (`H1`), `TFT C3` đạt `4.0604h` (`Within_3h = 59.16%`) và `XGBoost C3` đạt `4.2937h` (`Within_3h = 56.25%`, giảm `35.38%` MAE so với `B0`). Ở hai chặng trung hạn mới tách (`H2a` và `H2b`), `XGBoost C3` đều dẫn đầu toàn hệ thống (`14.2145h` và `25.8693h`).
2. **Phân vai rõ ràng với chặng viễn dương `H4_GT_168h` (`> 168h`):** Trên tầng `H4`, biến đổi `log1p` gây thiên lệch Jensen nhẹ cho một số mô hình cây (`XGBoost C3` tăng nhẹ `+1.0958h`), trong khi kiến trúc đồ thị/chuỗi kết hợp thời tiết + cụm hành trình không `log1p` là **`C2_Plus_M4_M8 ST-GNN` (`419.1441h`)** và **`C2 XGBoost` (`420.5189h`)** cho hiệu quả tốt nhất.

---

## 3. Phân Tích Safe Conformal `M7+` Trên 5 Khoảng Rời & 12 Tầng (`E0` vs `E4_Asym_Norm` vs `E3_CQR`)

Nguồn: `m7_plus_summary_12strata.csv` (trung bình trên `7` mô hình Engine v2.1, mức bao phủ mục tiêu `90%`).

| Tầng đánh giá | `E0_M7_Global` (`PICP` / `MPIW` / `ExpCost`) | `E0_M7_Adaptive` (`PICP` / `MPIW` / `ExpCost`) | `E4_Asym_Norm_0.030_0.070` (`PICP` / `MPIW` / `ExpCost`) | `E3_CQR_Mondrian_TripWt` (`PICP` / `MPIW` / `ExpCost`) | Giảm `MPIW` & `ExpCost` (`E0_Adapt -> E4_Norm`) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`H1_LE_24h`** | `99.60%` / `1,022.12h` / `139,527.13 USD` | `91.23%` / `785.55h` / `107,641.63 USD` | **`95.62%` / `134.52h` / `18,587.27 USD`** | `99.69%` / `131.15h` / `17,906.84 USD` | `MPIW -82.88%` \| `ExpCost -82.73%` |
| **`H2a_24_48h`** | `95.84%` / `1,039.70h` / `142,549.41 USD` | `95.64%` / `995.56h` / `136,349.09 USD` | **`96.28%` / `270.22h` / `37,296.07 USD`** | `98.12%` / `248.68h` / `34,064.91 USD` | `MPIW -72.86%` \| `ExpCost -72.65%` |
| **`H2b_48_72h`** | `88.94%` / `1,042.75h` / `145,195.97 USD` | `96.45%` / `1,058.39h` / `145,478.79 USD` | **`94.76%` / `394.95h` / `55,004.99 USD`** | `95.20%` / `385.07h` / `53,270.05 USD` | `MPIW -62.68%` \| `ExpCost -62.19%` |
| **`H3_72_168h`** | `86.17%` / `1,042.91h` / `149,065.27 USD` | `93.56%` / `1,054.04h` / `147,383.29 USD` | **`87.05%` / `629.98h` / `90,943.70 USD`** | `83.93%` / `689.86h` / `101,074.72 USD` | `MPIW -40.23%` \| `ExpCost -38.29%` |
| **`LE_168h`** | `94.36%` / `1,033.35h` / `143,058.27 USD` | `93.42%` / `928.36h` / `127,905.82 USD` | **`93.75%` / `309.10h` / `43,619.82 USD`** | `95.25%` / `314.81h` / `44,626.12 USD` | `MPIW -66.70%` \| **`ExpCost -65.90%`** |
| **`H4_GT_168h`** | `85.08%` / `1,042.35h` / `175,310.71 USD` | **`83.48%` / `1,041.12h` / `190,289.59 USD`** | `68.89%` / `1,194.16h` / `276,640.18 USD` | `64.52%` / `1,084.50h` / `283,001.30 USD` | **Cảnh báo:** `ExpCost` tăng `+45.38%` ở `H4` |
| **`Regime_Active_LE168`** | `98.14%` / `1,030.49h` / `140,949.80 USD` | `94.73%` / `896.13h` / `122,649.76 USD` | `93.62%` / `131.77h` / `19,369.67 USD` | **`93.78%` / `102.27h` / `16,142.87 USD`** | Co gọn `MPIW` `6.8x - 8.8x` cho tàu chạy thật |
| **`All`** | `92.42%` / `1,035.22h` / `149,819.56 USD` | `91.33%` / `952.23h` / `141,063.53 USD` | **`88.56%` / `496.06h` / `92,573.01 USD`** | `88.81%` / `477.28h` / `94,698.98 USD` | `MPIW -47.91%` \| `ExpCost -34.37%` |

**Kết luận triển khai vận hành cho `M7+`:**
- Hệ thống hiệu chuẩn **`M7+ E4_Asym_Norm_0.030_0.070`** giải quyết dứt điểm khuyết điểm của `M7` cũ (vốn gán đệm an toàn ~`785h` cho tàu sắp vào bến `<24h`), cắt giảm chi phí bến bãi kỳ vọng `Exp_Berth_Cost_USD` xuống còn **`18,587 USD`** (`H1`), **`37,296 USD`** (`H2a`), **`55,005 USD`** (`H2b`) và **`90,944 USD`** (`H3`), nâng bao phủ `LE_168h` lên `93.75%` với độ rộng thu gọn gấp **3 lần** (`928.36h -> 309.10h`).
- **Quy tắc an toàn bắt buộc khi đưa vào Web Demo / Sản xuất:** Chỉ kích hoạt `E4_Asym_Norm_0.030_0.070` cho tầng điều độ tác nghiệp `<= 168h` (`H1`, `H2a`, `H2b`, `H3`) và tàu hành trình thật (`Regime_Active`); với tầng viễn dương / neo đậu dài ngày `H4_GT_168h` cần giữ `E0_M7_Adaptive` hoặc `E0_M7_Global` để tránh tụt độ phủ và tăng `ExpCost`.

---

## 4. Điểm Nhấn Bàn Giao Cho Các Thành Viên

- **Gửi TV04 (Huỳnh Chí Kiên):** Dùng [summary_5horizons_b0_vs_c3_7models.csv](summary_5horizons_b0_vs_c3_7models.csv) và [summary_m7_plus_12strata_7models.csv](summary_m7_plus_12strata_7models.csv) để nâng cấp biểu đồ `fig5`, `fig6` lên đủ 5 khoảng rời (`H1..H4`) và vẽ biểu đồ mới so sánh `M7+` (`E0_Global` vs `E0_Adaptive` vs `E4_Asym_Norm`) theo `PICP_90`, `MPIW`, `Exp_Berth_Cost_USD`.
- **Gửi TV05 (Nguyễn Hữu Bảo Lộc):** Dùng trực tiếp các bảng tại Mục 2, Mục 3 và [summary_wape_mase_stability_9runs.csv](summary_wape_mase_stability_9runs.csv) để chuẩn bị ghép Chương 5.
- **Gửi TV07 (Trần Hồng Lĩnh):** Dùng bảng 5 khoảng rời và số liệu `M6 V0c vs V3_a2.5` (`Underpred` giảm từ `49.91% -> 40.73%` ở `CatBoost` toàn tập, `20.64% -> 10.32%` tại `H1_LE_24h`, `38.57% -> 27.91%` tại `LE_168h`) để đồng bộ Case Study và Slide.
