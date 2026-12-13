# Chương 5 - Mục Module M5: Chọn lọc Đặc trưng & Biến đổi Mục tiêu (Chuẩn 3 Seeds)

> **Bản thảo phần M5 (người viết: Nguyễn Hữu Bảo Lộc, MSSV: `24520983`):** Số liệu chuẩn hóa **Engine v2.1 (3 Seeds `[42, 100, 999]`)** lấy trực tiếp từ [`m5_v2_master_summary_mean_std.csv`](../../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M5_Chon_Loc_Dac_Trung/results/m5_v2_master_summary_mean_std.csv) và [`m5_summary_3seeds_tables.csv`](../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/m5_summary_3seeds_tables.csv).

## 5.5.1. Phát hiện Chính (3 Seeds × 3 Folds)
- **Biến đổi `log1p(Target_Hours)` (không smearing) tạo bước nhảy rõ rệt trên tầng `LE_168h`:**
  - **`ST1_mi16_log1p` (`CatBoost`):** Đạt `LE_168h MAE = 21.6887 ± 0.2709h` (`LE_168h R2 = 0.1777`).
  - **`T1_all20_log1p` (`CatBoost` / `XGBoost`):** Đạt `LE_168h MAE = 21.7168h` (`CatBoost`) và `21.7481h` (`XGBoost`); `Within_3h` tăng lên **`21.49% - 23.33%`**.
- **Bài học đối chứng Duan Smearing (`T1_all20_log1p_smear`):** Cải thiện đuôi dài `GT_168h` (`CatBoost = 415.0751h`, `R2_All = 0.0717`), nhưng nhân hệ số toàn cục đẩy sai số `LE_168h` lên `46.7013h` (`46.02h - 48.42h` qua 7 mô hình).

## 5.5.2. Bảng Tổng hợp Toàn bộ 6 Biến thể M5 × 7 Mô hình (Mean ± Std)

| Biến thể (Feats) | Mô hình | MAE `All` (h) | $R^2$ `All` | `LE_168h` MAE (h) | `LE_168h` $R^2$ | Within 3h (%) | `GT_168h` MAE (h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `S1_mi16_raw` (16) | Bi-LSTM | 109.3538 ± 3.4867 | 0.0166 | 23.9831 ± 0.6259 | -0.0194 | 17.69% | 431.5228 |
| `S1_mi16_raw` (16) | XGBoost | 109.2602 ± 3.2773 | 0.0229 | 24.2391 ± 0.3267 | 0.0405 | 16.06% | 430.0520 |
| `S1_mi16_raw` (16) | TFT | 110.1842 ± 3.6008 | 0.0098 | 24.3103 ± 0.5974 | 0.0064 | 15.17% | 434.2367 |
| `S1_mi16_raw` (16) | LightGBM | 109.3086 ± 3.5824 | 0.0204 | 24.3554 ± 0.3502 | 0.0131 | 15.83% | 429.8589 |
| `S1_mi16_raw` (16) | PatchTST | 110.5095 ± 3.7409 | 0.0044 | 24.3720 ± 0.7555 | -0.0483 | 18.33% | 435.6247 |
| `S1_mi16_raw` (16) | CatBoost | 109.3305 ± 3.6039 | 0.0258 | 24.4690 ± 0.3721 | 0.0601 | 14.30% | 429.4608 |
| `S1_mi16_raw` (16) | ST-GNN | 109.9412 ± 3.1707 | 0.0165 | 24.7723 ± 0.3615 | -0.0160 | 14.87% | 431.3665 |
| `S2_mi12_raw` (12) | Bi-LSTM | 109.6091 ± 3.9224 | 0.0131 | 23.9255 ± 0.8398 | 0.0233 | 17.06% | 432.8816 |
| `S2_mi12_raw` (12) | PatchTST | 110.2243 ± 3.6488 | 0.0062 | 24.1870 ± 0.0957 | 0.0089 | 16.07% | 434.8003 |
| `S2_mi12_raw` (12) | TFT | 109.9292 ± 3.1163 | 0.0110 | 24.2180 ± 0.5618 | 0.0246 | 14.51% | 433.3601 |
| `S2_mi12_raw` (12) | XGBoost | 109.3944 ± 3.2849 | 0.0209 | 24.3255 ± 0.1692 | 0.0353 | 15.89% | 430.3692 |
| `S2_mi12_raw` (12) | LightGBM | 109.2241 ± 3.3581 | 0.0218 | 24.3819 ± 0.1806 | 0.0171 | 15.69% | 429.3440 |
| `S2_mi12_raw` (12) | ST-GNN | 109.5148 ± 3.2882 | 0.0240 | 24.6707 ± 0.7792 | -0.0280 | 15.77% | 429.6396 |
| `S2_mi12_raw` (12) | CatBoost | 109.7526 ± 3.6213 | 0.0226 | 24.6840 ± 0.1581 | 0.0599 | 13.89% | 430.7085 |
| `ST1_mi16_log1p` (16) | CatBoost | 108.9618 ± 3.7311 | -0.0002 | 21.6887 ± 0.2709 | 0.1777 | 21.64% | 438.1987 |
| `ST1_mi16_log1p` (16) | LightGBM | 109.2527 ± 3.4290 | -0.0054 | 21.8014 ± 0.2457 | 0.1630 | 22.11% | 439.1950 |
| `ST1_mi16_log1p` (16) | XGBoost | 109.2713 ± 3.5345 | -0.0031 | 21.8131 ± 0.3160 | 0.1612 | 22.29% | 439.2011 |
| `ST1_mi16_log1p` (16) | PatchTST | 108.8871 ± 3.2071 | 0.0100 | 22.2236 ± 0.9578 | 0.1358 | 22.03% | 436.0239 |
| `ST1_mi16_log1p` (16) | ST-GNN | 108.9661 ± 3.5105 | 0.0136 | 22.4154 ± 1.0364 | 0.1141 | 22.22% | 435.5952 |
| `ST1_mi16_log1p` (16) | TFT | 111.1328 ± 3.0629 | -0.0196 | 22.5326 ± 0.5787 | 0.1221 | 21.74% | 445.6432 |
| `ST1_mi16_log1p` (16) | Bi-LSTM | 109.2514 ± 3.9368 | 0.0076 | 22.6665 ± 0.8231 | 0.0659 | 22.63% | 435.9265 |
| `ST2_mi12_log1p` (12) | CatBoost | 109.1611 ± 3.6600 | -0.0021 | 21.8212 ± 0.2726 | 0.1746 | 21.49% | 438.6936 |
| `ST2_mi12_log1p` (12) | XGBoost | 109.2909 ± 3.6611 | -0.0022 | 21.8904 ± 0.2622 | 0.1563 | 22.17% | 438.9931 |
| `ST2_mi12_log1p` (12) | LightGBM | 109.3347 ± 3.8115 | -0.0053 | 21.8987 ± 0.3235 | 0.1626 | 22.02% | 439.1644 |
| `ST2_mi12_log1p` (12) | ST-GNN | 109.0844 ± 2.7597 | 0.0091 | 22.0607 ± 0.3562 | 0.1527 | 21.68% | 437.4863 |
| `ST2_mi12_log1p` (12) | Bi-LSTM | 108.8512 ± 3.5301 | 0.0089 | 22.2589 ± 0.5045 | 0.1071 | 23.33% | 435.6500 |
| `ST2_mi12_log1p` (12) | TFT | 111.1733 ± 3.3132 | -0.0260 | 22.3359 ± 0.3539 | 0.1383 | 21.74% | 446.4365 |
| `ST2_mi12_log1p` (12) | PatchTST | 108.8741 ± 3.1483 | 0.0232 | 22.9686 ± 0.8350 | 0.0679 | 21.94% | 433.0154 |
| `T1_all20_log1p` (20) | CatBoost | 109.0134 ± 3.6427 | -0.0010 | 21.7168 ± 0.2997 | 0.1755 | 21.65% | 438.3650 |
| `T1_all20_log1p` (20) | XGBoost | 109.2546 ± 3.5583 | -0.0041 | 21.7481 ± 0.3731 | 0.1680 | 22.21% | 439.3906 |
| `T1_all20_log1p` (20) | LightGBM | 108.9863 ± 3.7760 | -0.0017 | 21.7724 ± 0.3907 | 0.1652 | 22.40% | 437.9820 |
| `T1_all20_log1p` (20) | Bi-LSTM | 109.7474 ± 3.0684 | 0.0023 | 22.5332 ± 0.7294 | 0.0754 | 22.51% | 438.8848 |
| `T1_all20_log1p` (20) | TFT | 111.3160 ± 4.6227 | -0.0219 | 22.6050 ± 0.7007 | 0.0920 | 22.41% | 445.9469 |
| `T1_all20_log1p` (20) | ST-GNN | 109.6043 ± 3.1750 | 0.0057 | 22.8089 ± 0.6521 | 0.0816 | 21.84% | 437.0787 |
| `T1_all20_log1p` (20) | PatchTST | 109.4456 ± 3.0905 | 0.0104 | 23.0152 ± 1.5145 | 0.0575 | 22.26% | 435.7557 |
| `T1_all20_log1p_smear` (20) | TFT | 124.1095 ± 3.6880 | 0.0516 | 46.0242 ± 0.9945 | -2.2785 | 7.71% | 418.7046 |
| `T1_all20_log1p_smear` (20) | Bi-LSTM | 123.8300 ± 4.5748 | 0.0589 | 46.1192 ± 2.4142 | -2.3782 | 6.98% | 416.8250 |
| `T1_all20_log1p_smear` (20) | CatBoost | 123.8805 ± 2.9134 | 0.0717 | 46.7013 ± 0.3368 | -2.0999 | 6.70% | 415.0751 |
| `T1_all20_log1p_smear` (20) | XGBoost | 124.5851 ± 2.9668 | 0.0616 | 46.7242 ± 0.4531 | -2.1383 | 6.71% | 418.3147 |
| `T1_all20_log1p_smear` (20) | LightGBM | 124.7177 ± 2.8268 | 0.0630 | 46.9453 ± 0.2256 | -2.1810 | 6.65% | 418.0763 |
| `T1_all20_log1p_smear` (20) | ST-GNN | 125.3543 ± 3.4376 | 0.0468 | 47.5672 ± 1.2862 | -2.4900 | 6.58% | 418.8254 |
| `T1_all20_log1p_smear` (20) | PatchTST | 126.5612 ± 6.6817 | 0.0385 | 48.4238 ± 4.2118 | -2.7363 | 6.62% | 420.9589 |

## 5.5.3. Phân rã M5 theo 5 khoảng rời (`T1_all20_log1p` & `ST1_mi16_log1p`)

> **Nguồn số liệu:** [`benchmark_5horizons_mean_std.csv`](../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv) và [`benchmark_5horizons_wilcoxon_holm.csv`](../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_wilcoxon_holm.csv), trung bình ± độ lệch chuẩn trên 9 lượt (3 Seeds `[42, 100, 999]` × 3 Folds). Bảng này tính lại trên tệp `detailed_predictions`, nên có thể chênh ở chữ số thập phân thứ 2-3 so với Bảng 5.5.2 (`m5_v2_master_summary_mean_std.csv`); hai bảng không trộn lẫn khi đối chiếu.

**Bảng 5.5.3a. MAE (giờ) theo 5 khoảng rời của 2 biến thể log1p không smearing**

| Biến thể | Mô hình | H1 [0,24]h | H2a (24,48]h | H2b (48,72]h | H3 (72,168]h | H4 >168h |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| T1_all20_log1p | LightGBM | 4.56 ± 0.08 | 14.90 ± 0.38 | 26.87 ± 0.56 | 58.54 ± 0.85 | 438.59 ± 10.05 |
| T1_all20_log1p | XGBoost | 4.54 ± 0.08 | 14.86 ± 0.31 | 26.93 ± 0.22 | 58.91 ± 0.67 | 438.81 ± 9.89 |
| T1_all20_log1p | CatBoost | 4.56 ± 0.04 | 14.72 ± 0.24 | 26.67 ± 0.40 | 58.61 ± 0.88 | 438.63 ± 10.70 |
| T1_all20_log1p | Bi-LSTM | 4.69 ± 0.25 | 15.48 ± 0.48 | 28.03 ± 0.68 | 60.46 ± 1.55 | 438.88 ± 7.22 |
| T1_all20_log1p | PatchTST | 4.83 ± 0.47 | 16.08 ± 1.47 | 28.93 ± 2.47 | 61.20 ± 2.30 | 435.76 ± 9.09 |
| T1_all20_log1p | TFT | 4.45 ± 0.08 | 14.68 ± 0.42 | 27.84 ± 0.70 | 62.12 ± 1.67 | 445.95 ± 13.68 |
| T1_all20_log1p | ST-GNN | 4.73 ± 0.14 | 15.66 ± 0.74 | 28.70 ± 1.00 | 61.06 ± 1.73 | 437.08 ± 6.61 |
| ST1_mi16_log1p | LightGBM | 4.52 ± 0.01 | 14.82 ± 0.18 | 26.96 ± 0.45 | 58.81 ± 0.91 | 439.21 ± 8.92 |
| ST1_mi16_log1p | XGBoost | 4.52 ± 0.06 | 14.80 ± 0.33 | 26.79 ± 0.23 | 58.76 ± 0.91 | 439.07 ± 9.80 |
| ST1_mi16_log1p | CatBoost | 4.55 ± 0.03 | 14.70 ± 0.21 | 26.74 ± 0.44 | 58.64 ± 0.75 | 438.29 ± 10.39 |
| ST1_mi16_log1p | Bi-LSTM | 4.66 ± 0.20 | 15.60 ± 0.37 | 28.57 ± 1.17 | 60.61 ± 1.32 | 435.93 ± 10.45 |
| ST1_mi16_log1p | PatchTST | 4.70 ± 0.40 | 15.18 ± 0.61 | 27.63 ± 1.09 | 59.50 ± 2.69 | 436.02 ± 8.20 |
| ST1_mi16_log1p | TFT | 4.76 ± 0.52 | 15.23 ± 0.91 | 27.75 ± 0.25 | 60.78 ± 0.65 | 445.64 ± 6.42 |
| ST1_mi16_log1p | ST-GNN | 4.62 ± 0.14 | 15.44 ± 1.07 | 28.16 ± 1.58 | 59.98 ± 1.41 | 435.60 ± 6.44 |
| B0 (tham chiếu) | Tốt nhất | 5.97 (PatchTST) | 16.90 (TFT) | 29.61 (Bi-LSTM) | 61.48 (CatBoost) | 429.66 (LightGBM) |

**Bảng 5.5.3b. Mô hình tốt nhất mỗi khoảng rời so với Baseline `B0`**

| Khoảng rời | Tỷ trọng Eval | B0 tốt nhất (MAE h) | T1 tốt nhất (MAE h / WAPE) | ST1 tốt nhất (MAE h / WAPE) | Chênh lệch T1 vs B0 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| H1 [0,24]h | 33.56% | PatchTST: 5.97 | TFT: 4.45 / 44.64% | LightGBM: 4.52 / 45.31% | -1.52h (-25.39%) |
| H2a (24,48]h | 17.36% | TFT: 16.90 | TFT: 14.68 / 41.91% | CatBoost: 14.70 / 41.96% | -2.23h (-13.17%) |
| H2b (48,72]h | 10.64% | Bi-LSTM: 29.61 | CatBoost: 26.67 / 45.24% | CatBoost: 26.74 / 45.36% | -2.94h (-9.92%) |
| H3 (72,168]h | 17.49% | CatBoost: 61.48 | LightGBM: 58.54 / 53.43% | CatBoost: 58.64 / 53.52% | -2.94h (-4.79%) |
| H4 >168h | 20.95% | LightGBM: 429.66 | PatchTST: 435.76 / 80.67% | ST-GNN: 435.60 / 80.64% | +6.10h (+1.42%) |

**Bảng 5.5.3c. Kiểm định Wilcoxon-Holm cùng mô hình so với `B0` (ΔMAE trung bình; số lượt có ý nghĩa thống kê Holm p < 0.05 trên 9 lượt)**

| Biến thể | Mô hình | H1 [0,24]h | H2a (24,48]h | H2b (48,72]h | H3 (72,168]h | H4 >168h |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| T1_all20_log1p | LightGBM | -2.26h (9/9) | -2.24h (9/9) | -2.75h (7/9) | -3.15h (3/9) | +8.93h (9/9) |
| T1_all20_log1p | XGBoost | -2.10h (9/9) | -2.42h (9/9) | -2.78h (9/9) | -3.06h (4/9) | +8.69h (9/9) |
| T1_all20_log1p | CatBoost | -2.40h (9/9) | -2.54h (9/9) | -3.39h (8/9) | -2.87h (3/9) | +8.55h (9/9) |
| ST1_mi16_log1p | LightGBM | -2.30h (9/9) | -2.32h (9/9) | -2.66h (7/9) | -2.88h (4/9) | +9.55h (9/9) |
| ST1_mi16_log1p | XGBoost | -2.12h (9/9) | -2.48h (9/9) | -2.91h (9/9) | -3.20h (3/9) | +8.95h (9/9) |
| ST1_mi16_log1p | CatBoost | -2.41h (9/9) | -2.56h (9/9) | -3.32h (8/9) | -2.84h (3/9) | +8.21h (9/9) |

**Nhận định theo 5 khoảng rời:**
- **`H1` [0,24]h (tỷ trọng 33.56%):** log1p giảm mạnh nhất, mô hình tốt nhất của `T1` (TFT: 4.45h) thấp hơn `B0` tốt nhất (PatchTST: 5.97h) là -1.52h (-25.4%); cả 3 GBDT đều có ý nghĩa thống kê ở 9/9 lượt.
- **`H2a` (24,48]h và `H2b` (48,72]h:** mức giảm tuyệt đối lần lượt -2.23h và -2.94h; GBDT giữ ý nghĩa thống kê ở 7-9/9 lượt.
- **`H3` (72,168]h:** vẫn giảm -2.94h nhưng chỉ có ý nghĩa ở 3-4/9 lượt với GBDT, cho thấy lợi ích của log1p yếu dần khi tầm dự báo tăng.
- **`H4` >168h (đuôi dài, 20.95%):** log1p làm xấu đi; mô hình tốt nhất của `T1` (PatchTST: 435.76h) và `ST1` (ST-GNN: 435.60h) đều cao hơn `B0` tốt nhất (LightGBM: 429.66h); với GBDT, MAE tăng khoảng 8.2-9.6h và có ý nghĩa ở 9/9 lượt. Đây là hệ quả của việc khôi phục `expm1` từ trung bình trên thang log (thiên về trung vị), làm dự báo thấp cho các chuyến rất dài.
- **Kết luận cho thiết kế:** dùng log1p không smearing cho nhánh điều độ cầu bến `<= 168h` (`H1-H3`), còn đuôi `H4` cần cơ chế riêng (ví dụ khoảng tin cậy `M7+` hoặc mô hình riêng cho chuyến dài) thay vì nhân hệ số smearing toàn cục.
