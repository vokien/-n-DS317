# Tổng Hợp Kiểm Định Thống Kê Wilcoxon-Holm Theo 5 Khoảng Rời & `M7+` (Engine v2.1 - 3 Seeds)

- **Người thực hiện:** Lê Sỹ Liêm (TV06 - MSSV: `24520951`)
- **Nguồn dữ liệu kiểm định gốc:**
  1. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_wilcoxon_holm.csv` (`6,615` dòng = `45` cặp đối chứng × `3` độ đo `MAE_abs_err / AsymCost_w2_5 / Winkler_90` × `7` mô hình × `7/8` tầng; loại bớt các tầng trùng)
  2. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/m7_plus_wilcoxon_holm_12strata.csv` (`735` dòng = `5` biến thể `M7+` × `7` mô hình × `7` tầng chính × `3` độ đo `Exp_Berth_Cost_USD / MPIW_Width / Winkler_Score`)
  3. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv` (kiểm định Wilcoxon trên `35` biến thể ablations × `9` lượt Fold × Seed)
- **Bảng CSV tóm tắt đi kèm:** [wilcoxon_5horizons_executive_summary.csv](wilcoxon_5horizons_executive_summary.csv) (`945` dòng tổng hợp theo từng cặp × độ đo × khoảng thời gian)

---

## 1. Tổng Quan Hệ Thống Kiểm Định 3-Seed

Thay vì chỉ gộp điểm dự báo ở mức dòng (dễ bị thổi phồng bậc tự do `N`), toàn bộ kiểm định của Nhóm 03 thực hiện theo cấp **chuyến tàu (`trip_id` paired Wilcoxon signed-rank test)** trên từng lượt trong **`9` lượt (`3 Seeds [42, 100, 999] × 3 Expanding Folds`)**, sau đó hiệu chỉnh đa kiểm định theo phương pháp **Holm-Bonferroni (`alpha = 0.05`)**. Một cải tiến chỉ được coi là vững chắc toàn diện khi đạt `All_9_Runs_Sig_Trip_Holm == True` (`9/9` lượt đều có `Holm p < 0.05`).

---

## 2. Kết Quả Kiểm Định Các Tổ Hợp Chính Theo 5 Khoảng Rời (`benchmark_5horizons_wilcoxon_holm.csv`)

### 2.1. `C3_Full_Log1p` so với `B0` (Baseline thô) - Số mô hình thắng đủ `9/9` lượt (`Holm p < 0.05`, trên tổng `7` mô hình)

| Tầng / Khoảng | `MAE_abs_err` (`9/9` Holm) | `AsymCost_w2_5` (`9/9` Holm) | `Winkler_90` (`9/9` Holm) | Số mô hình đạt `>= 5/9` lượt Holm (`MAE`) | Nhận xét kiểm định |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`All`** | **`7 / 7`** | `1 / 7` | **`7 / 7`** | `7 / 7` | Toàn bộ 7/7 mô hình thắng tuyệt đối về `MAE` và `Winkler_90` trên tổng tập |
| **`LE_168h`** | **`7 / 7`** | `2 / 7` | **`7 / 7`** | `7 / 7` | Thắng tuyệt đối `7/7` mô hình trong cửa sổ tác nghiệp `<= 168h` |
| **`H1_LE_24h`** | **`7 / 7`** | `6 / 7` | **`7 / 7`** | `7 / 7` | Khung cận cảng `< 24h` thắng gần như tuyệt đối cả `MAE`, `AsymCost` và `Winkler` |
| **`H2a_24_48h`** | `5 / 7` | `3 / 7` | `2 / 7` | `7 / 7` | Đa số mô hình thắng vững `9/9` ở chặng trung hạn gần |
| **`H2b_48_72h`** | `2 / 7` | `0 / 7` | `2 / 7` | `7 / 7` | Cải thiện có ý nghĩa thống kê ở `>= 5/9` lượt cho cả `7/7` mô hình |
| **`H3_72_168h`** | `1 / 7` | `1 / 7` | `4 / 7` | `7 / 7` | Lợi ích từ dữ liệu thời tiết RTMA và `log1p` phân hóa theo từng họ mô hình |
| **`H4_GT_168h`** | `1 / 7` | `2 / 7` | `0 / 7` | `7 / 7` | Tầng `> 168h` có độ nhiễu neo đậu cao; `C2_Plus_M4_M8` (`4/7` `9/9` MAE, `5/7` `9/9` AsymCost) vượt trội `C3` |

### 2.2. `M6 V3_a2.5` (Hàm mất mát bất đối xứng) so với Baseline `B0`

| Tầng / Khoảng | `AsymCost_w2_5` (`9/9` Holm) | `MAE_abs_err` (`9/9` Holm) | `Winkler_90` (`9/9` Holm) | Ghi chú kỹ thuật cho phần M6 (TV07) |
| :--- | :---: | :---: | :---: | :--- |
| **`All`** | **`6 / 7`** | `5 / 7` | `6 / 7` | Giảm mạnh chi phí bất đối xứng (`Underprediction_pct` giảm sâu) |
| **`LE_168h`** | `3 / 7` | `6 / 7` | `4 / 7` | Khung `<= 168h` đánh đổi một phần MAE lấy tỷ lệ dự báo sớm an toàn cho điều độ |
| **`H1_LE_24h`** | **`7 / 7`** | `7 / 7` | `7 / 7` | Đạt `7/7` ở mọi độ đo tại vùng cận cảng `< 24h` |
| **`H2a_24_48h`** | `5 / 7` | `7 / 7` | `5 / 7` | Ổn định cao tại `H2a` |
| **`H2b_48_72h`** | `2 / 7` | `5 / 7` | `3 / 7` | Chịu tác động phân hóa mạnh từ tham số phạt `alpha = 2.5` |
| **`H3_72_168h`** | `1 / 7` | `0 / 7` | `4 / 7` | Cần kết hợp với đặc trưng thời tiết để bù độ lệch trung bình |
| **`H4_GT_168h`** | **`7 / 7`** | **`7 / 7`** | `1 / 7` | Toàn bộ 7/7 mô hình thắng `9/9` về `AsymCost` và `MAE` trên tàu đường dài |

---

## 3. Kiểm Định `M7+ Safe Conformal` (`m7_plus_wilcoxon_holm_12strata.csv` - `735` Dòng)

Đối chứng trực tiếp 5 biến thể `M7+` mới so với đường cơ sở tốt nhất của `M7` cũ (**`E0_M7_Adaptive`**) trên `7` mô hình × `7` tầng (`All`, `LE_168h`, `GT_168h`, `H1`, `H2a`, `H2b`, `H3` - chú ý trong bộ kiểm định M7+, `7` biến thể đầu vào kiểm tra `5` biến thể mới × `7` mô hình × `7` tầng × `3` độ đo = `735` tổ hợp):

| Biến thể `M7+` (so với `E0_M7_Adaptive`) | Tổng số tổ hợp | Thắng `9/9` lượt (`Holm p < 0.05`) | Đạt `>= 5/9` lượt (`Holm p < 0.05`) | Chi tiết từng độ đo (`9/9` trên `49` cặp `[Mô hình × Tầng]`) |
| :--- | :---: | :---: | :---: | :--- |
| **`E1_Norm_Mondrian`** | `147` | **`144 / 147`** (`97.96%`) | `147 / 147` | `ExpCost`: `49/49` \| `MPIW`: `46/49` \| `Winkler`: `49/49` |
| **`E3_CQR_Mondrian_TripWt`** | `147` | **`140 / 147`** (`95.24%`) | `147 / 147` | `ExpCost`: `49/49` \| `MPIW`: `42/49` \| `Winkler`: `49/49` |
| **`E4_Asym_Norm_0.030_0.070`** | `147` | **`140 / 147`** (`95.24%`) | `140 / 147` | `ExpCost`: `49/49` \| `MPIW`: `42/49` \| `Winkler`: `49/49` |
| **`E4_Asym_CQR_0.030_0.070`** | `147` | **`130 / 147`** (`88.44%`) | `146 / 147` | `ExpCost`: `47/49` \| `MPIW`: `41/49` \| `Winkler`: `42/49` |
| **`E5_Delayed_ACI_g0.005`** | `147` | **`109 / 147`** (`74.15%`) | `146 / 147` | `ExpCost`: `37/49` \| `MPIW`: `43/49` \| `Winkler`: `29/49` |
| **TỔNG CỘNG `M7+`** | **`735`** | **`663 / 735` (`90.20%`)** | **`726 / 735` (`98.78%`)** | **Khẳng định hiệu quả `M7+` vượt trội có ý nghĩa thống kê toàn diện** |

---

## 4. Số Liệu Bàn Giao Riêng Cho TV04 (`BT5 - Module M8`) & TV07 (`M6` / Slide)

1. **Cho TV04 sửa `BT5` (`Đề xuất ý tưởng làm giàu...docx` & `BT5 - Gom nhóm...docx`):**
   - Trong `benchmark_5horizons_wilcoxon_holm.csv` đối chiếu **`EXP2_TH2b_C10`** (cụm K-Means `10` trạng thái hành trình) với `B0`:
     - Trên độ đo `Winkler_90`: đạt **`6/7` mô hình thắng `9/9`** ở `All` và `LE_168h`, **`7/7` mô hình thắng `9/9`** ở `H1_LE_24h`, **`5/7` mô hình** ở `H2a` và `H4`, **`6/7` mô hình** ở `H2b`.
     - Trên độ đo `MAE_abs_err`: đạt **`5/7` mô hình thắng `9/9`** ở `All`, **`4/7`** ở `H4_GT_168h`, giúp `CatBoost EXP2_TH2b_C10` giảm MAE toàn tập từ `109.2108h` (Baseline) xuống **`107.2874h`** (`H3` đạt `59.5159h`).
     - Ngoài ra, khi so sánh đối chứng trong thí nghiệm `M8` trên `wilcoxon_summary_9runs_35variants.csv` (so với `EXP0`), cấu hình làm giàu cụm `EXP2_TH2b_C10` cho tỷ lệ thắng vượt trội ở mọi tầng (`>= 9/9` lượt trên các mô hình cây và mạng nơ-ron hưởng lợi trực tiếp từ biến cụm hành trình).
2. **Cho TV07 sửa `M6` & Slide:** Dùng bảng Mục `2.2` và `2.1` ở trên để trình bày đầy đủ 5 khoảng rời (`H1..H4`), đặc biệt nhấn mạnh `M6 V3_a2.5` đạt `7/7` thắng `9/9` ở cả `H1_LE_24h` và `H4_GT_168h` về `AsymCost_w2_5`.
