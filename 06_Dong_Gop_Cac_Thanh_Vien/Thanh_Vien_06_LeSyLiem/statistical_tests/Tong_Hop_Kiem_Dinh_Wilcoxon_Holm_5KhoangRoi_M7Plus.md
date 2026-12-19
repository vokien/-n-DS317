# Tổng Hợp Kiểm Định Thống Kê Wilcoxon-Holm Theo 5 Khoảng Rời & `M7+` (Engine v2.1 - 3 Seeds)

- **Người thực hiện:** Lê Sỹ Liêm (TV06 - MSSV: `24520951`)
- **Nguồn dữ liệu kiểm định gốc:**
  1. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_wilcoxon_holm.csv` (`6,615` dòng = `45` cặp đối chứng × `3` độ đo `MAE_abs_err / AsymCost_w2_5 / Winkler_90` × `7` mô hình × `7/8` tầng; loại bớt các tầng trùng)
  2. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/m7_plus_wilcoxon_holm_12strata.csv` (`735` dòng = `5` biến thể `M7+` × `7` mô hình × `7` tầng `All, LE_168h, H1_LE_24h, H2a_24_48h, H2b_48_72h, H3_72_168h, H4_GT_168h` × `3` độ đo `Exp_Berth_Cost_USD / MPIW_Width / Winkler_Score`)
  3. `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv` (kiểm định Wilcoxon trên `35` biến thể ablations × `9` lượt Fold × Seed)
- **Bảng CSV tóm tắt đi kèm:** [wilcoxon_5horizons_executive_summary.csv](wilcoxon_5horizons_executive_summary.csv) (`945` dòng tổng hợp theo từng cặp × độ đo × khoảng thời gian, đã tách riêng `Models_All9_Holm_Sig`, `Models_All9_Holm_Better` và `Models_All9_Holm_Worse`).

> **Lưu ý ranh giới nguồn số liệu (`pre-RTMA 2026-12-10`):** Các tệp nguồn `benchmark_5horizons_wilcoxon_holm.csv`, `m7_plus_wilcoxon_holm_12strata.csv` và `wilcoxon_summary_9runs_35variants.csv` (cũng như `benchmark_5horizons_mean_std.csv` / `m7_plus_summary_12strata.csv`) là kết quả sinh ngày **`pre-RTMA 2026-12-10`**, trước đợt chạy lại thời tiết NOAA RTMA `q1..q4`. Khi đối chiếu với kết quả `M4/C2/C3` sau RTMA `q1..q4` (`09_/10_`), cần giữ rõ ranh giới nguồn và không trộn chéo số liệu.

---

## 1. Tổng Quan Hệ Thống Kiểm Định 3-Seed & Quy Tắc Đọc Hai Phía

Toàn bộ kiểm định của Nhóm 03 thực hiện theo cấp **chuyến tàu (`trip_id` paired Wilcoxon signed-rank test hai phía)** trên từng lượt trong **`9` lượt (`3 Seeds [42, 100, 999] × 3 Expanding Folds`)**, sau đó hiệu chỉnh đa kiểm định theo **Holm-Bonferroni (`alpha = 0.05`)**.

> **Lưu ý phương pháp luận (tách ý nghĩa thống kê khỏi hướng thay đổi):**
> Các cờ `All_9_Runs_Sig_Trip_Holm == True` (trong `benchmark_5horizons_wilcoxon_holm.csv`) và `Sig_Holm_p05_Runs == 9` (trong `m7_plus_wilcoxon_holm_12strata.csv`) mới chỉ khẳng định **có khác biệt có ý nghĩa thống kê ở cả 9/9 lượt**, chưa phân biệt biến thể ứng viên làm **giảm (cải thiện)** hay **tăng (xấu đi)** giá trị độ đo. Do đó, mọi bảng dưới đây đều **tách thành 2 chỉ số riêng**:
> 1. Số mô hình / tổ hợp **có ý nghĩa `9/9` lượt (`Holm p < 0.05`)**.
> 2. Số mô hình / tổ hợp **trong đó có trung bình giảm (`Delta_Mean < 0` hoặc `Mean_Diff_9Runs < 0`)**. Muốn khẳng định *"thắng ở từng lượt trong cả 9 lượt"* cần đối chiếu thêm dấu chênh lệch trên từng lượt chạy riêng lẻ.

---

## 2. Kết Quả Kiểm Định Các Tổ Hợp Chính Theo 5 Khoảng Rời (`benchmark_5horizons_wilcoxon_holm.csv`)

### 2.1. `C3_Full_Log1p` so với `B0` (Baseline thô) - Số mô hình trên tổng `7` mô hình

> Kiểm chứng hướng thay đổi: **100% các trường hợp đạt ý nghĩa `9/9` lượt dưới đây đều có `Delta_Mean < 0` (giảm thực sự về sai số/chi phí/điểm phạt so với `B0`)**.

| Tầng / Khoảng | `MAE_abs_err` (`9/9` Ý nghĩa / Giảm) | `AsymCost_w2_5` (`9/9` Ý nghĩa / Giảm) | `Winkler_90` (`9/9` Ý nghĩa / Giảm) | Số mô hình đạt `>= 5/9` lượt Holm (`MAE`) | Nhận xét kiểm định |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`All`** | **`7 / 7` (`7` giảm)** | `1 / 7` (`1` giảm) | **`7 / 7` (`7` giảm)** | `7 / 7` | Toàn bộ 7/7 mô hình giảm có ý nghĩa `MAE` và `Winkler_90` trên tổng tập |
| **`LE_168h`** | **`7 / 7` (`7` giảm)** | `2 / 7` (`2` giảm) | **`7 / 7` (`7` giảm)** | `7 / 7` | Giảm có ý nghĩa `7/7` mô hình trong cửa sổ tác nghiệp `<= 168h` |
| **`H1_LE_24h`** | **`7 / 7` (`7` giảm)** | `6 / 7` (`6` giảm) | **`7 / 7` (`7` giảm)** | `7 / 7` | Khung cận cảng `< 24h` cải thiện vững cả `MAE`, `AsymCost` và `Winkler` |
| **`H2a_24_48h`** | `5 / 7` (`5` giảm) | `3 / 7` (`3` giảm) | `2 / 7` (`2` giảm) | `7 / 7` | Đa số mô hình giảm vững `9/9` ở chặng trung hạn gần |
| **`H2b_48_72h`** | `2 / 7` (`2` giảm) | `0 / 7` | `2 / 7` (`2` giảm) | `7 / 7` | Cải thiện có ý nghĩa ở `>= 5/9` lượt cho cả `7/7` mô hình |
| **`H3_72_168h`** | `1 / 7` (`1` giảm) | `1 / 7` (`1` giảm) | `4 / 7` (`4` giảm) | `7 / 7` | Lợi ích từ dữ liệu thời tiết RTMA và `log1p` phân hóa theo từng họ mô hình |
| **`H4_GT_168h`** | `1 / 7` (`1` giảm) | `2 / 7` (`2` giảm) | `0 / 7` | `7 / 7` | Tầng `> 168h` có độ nhiễu neo đậu cao; `C2_Plus_M4_M8` (`4/7` `9/9` MAE giảm, `5/7` `9/9` AsymCost giảm) vượt trội `C3` |

### 2.2. `M6 V3_a2.5` (Hàm mất mát bất đối xứng) so với Baseline `B0`

Bảng dưới tách rõ số mô hình đạt ý nghĩa `9/9` lượt thành **`Giảm` (`Delta_Mean < 0`)** và **`Tăng` (`Delta_Mean > 0`)** kèm chênh lệch trung bình 7 mô hình (`Delta TB`):

| Tầng / Khoảng | `AsymCost_w2_5` (`9/9`: Ý nghĩa \| Giảm / Tăng \| `Delta TB`) | `MAE_abs_err` (`9/9`: Ý nghĩa \| Giảm / Tăng \| `Delta TB`) | `Winkler_90` (`9/9`: Ý nghĩa \| Giảm / Tăng \| `Delta TB`) | Nhận xét cơ chế đánh đổi M6 (gửi TV07) |
| :--- | :---: | :---: | :---: | :--- |
| **`All`** | **`6 / 7`** \| `6` giảm / `0` tăng (`-7,679.35`) | `5 / 7` \| `0` giảm / `5` tăng (`+1.7331h`) | `6 / 7` \| `0` giảm / `6` tăng (`+6.6620`) | Giảm mạnh `AsymCost` toàn tập nhờ kéo điểm dự báo lên hạn chế trễ hẹn |
| **`LE_168h`** | `3 / 7` \| `0` giảm / `3` tăng (`+291.88`) | `6 / 7` \| `0` giảm / `6` tăng (`+5.8211h`) | `4 / 7` \| `2` giảm / `2` tăng (`+0.8341`) | Trong `<= 168h`, phạt `alpha=2.5` đẩy dự báo tăng (`Overpred`), làm `MAE` tăng |
| **`H1_LE_24h`** | `7 / 7` \| **`0` giảm / `7` tăng (`+133.73`)** | `7 / 7` \| **`0` giảm / `7` tăng (`+4.4710h`)** | **`7 / 7`** \| **`7` giảm / `0` tăng (`-15.5143`)** | Tại `H1`, cả `7/7` mô hình đều **tăng** `AsymCost` & `MAE`; chỉ `Winkler_90` giảm |
| **`H2a_24_48h`** | `5 / 7` \| `0` giảm / `5` tăng (`+428.31`) | `7 / 7` \| `0` giảm / `7` tăng (`+7.4697h`) | `5 / 7` \| `4` giảm / `1` tăng (`-7.6531`) | Tương tự `H1`: đánh đổi `MAE`/`AsymCost` lấy `Winkler_90` và tỷ lệ dự báo sớm thấp |
| **`H2b_48_72h`** | `2 / 7` \| `0` giảm / `2` tăng (`+736.90`) | `5 / 7` \| `0` giảm / `5` tăng (`+7.9421h`) | `3 / 7` \| `0` giảm / `3` tăng (`+9.9486`) | Độ phân tán lỗi cao làm phần lớn các mô hình tăng cả 3 chỉ số |
| **`H3_72_168h`** | `1 / 7` \| `1` giảm / `0` tăng (`+182.55`) | `0 / 7` \| `0` / `0` (`+5.4514h`) | `4 / 7` \| `0` giảm / `4` tăng (`+34.6441`) | Không đạt cải thiện đồng nhất ở chặng 3-7 ngày |
| **`H4_GT_168h`** | **`7 / 7`** \| **`7` giảm / `0` tăng (`-37,632.84`)** | **`7 / 7`** \| **`7` giảm / `0` tăng (`-13.6592h`)** | `1 / 7` \| `0` giảm / `1` tăng (`+28.6929`) | Tại `H4`, cả `7/7` mô hình đều **giảm** rất mạnh `AsymCost` và `MAE` |

---

## 3. Kiểm Định `M7+ Safe Conformal` (`m7_plus_wilcoxon_holm_12strata.csv` - `735` Dòng)

Đối chứng trực tiếp 5 biến thể `M7+` mới so với đường cơ sở tốt nhất của `M7` cũ (**`E0_M7_Adaptive`**) trên `7` mô hình × `7` tầng (`All`, `LE_168h`, `H1_LE_24h`, `H2a_24_48h`, `H2b_48_72h`, `H3_72_168h`, `H4_GT_168h`) × `3` độ đo = `735` tổ hợp:

| Biến thể `M7+` (so với `E0_M7_Adaptive`) | Tổng tổ hợp | Có ý nghĩa `9/9` (`Holm p < 0.05`) | Trong đó giảm (`Mean_Diff < 0`, cải thiện) | Trong đó tăng (`Mean_Diff > 0`, xấu đi) | Chi tiết từng độ đo ở mức `9/9` (`Giảm` / `Tăng` trên `49` cặp) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`E1_Norm_Mondrian`** | `147` | `144` (`97.96%`) | **`126`** (`85.71%`) | `18` (`12.24%`) | `ExpCost`: `42G / 7T` \| `MPIW`: `42G / 4T` \| `Winkler`: `42G / 7T` |
| **`E3_CQR_Mondrian_TripWt`** | `147` | `140` (`95.24%`) | **`126`** (`85.71%`) | `14` (`9.52%`) | `ExpCost`: `42G / 7T` \| `MPIW`: `42G / 0T` \| `Winkler`: `42G / 7T` |
| **`E4_Asym_Norm_0.030_0.070`** | `147` | `140` (`95.24%`) | **`126`** (`85.71%`) | `14` (`9.52%`) | `ExpCost`: `42G / 7T` \| `MPIW`: `42G / 0T` \| `Winkler`: `42G / 7T` |
| **`E4_Asym_CQR_0.030_0.070`** | `147` | `130` (`88.44%`) | **`116`** (`78.91%`) | `14` (`9.52%`) | `ExpCost`: `40G / 7T` \| `MPIW`: `41G / 0T` \| `Winkler`: `35G / 7T` |
| **`E5_Delayed_ACI_g0.005`** | `147` | `109` (`74.15%`) | **`76`** (`51.70%`) | `33` (`22.45%`) | `ExpCost`: `25G / 12T` \| `MPIW`: `30G / 13T` \| `Winkler`: `21G / 8T` |
| **TỔNG CỘNG `M7+`** | **`735`** | **`663 / 735` (`90.20%`)** | **`570 / 735` (`77.55%`)** | **`93 / 735` (`12.65%`)** | Gồm `40` tăng `ExpCost`, `17` tăng `MPIW`, `36` tăng `Winkler` |

> **Giải thích nguyên nhân 93 trường hợp tăng (không kết luận chung 663/735 là cải thiện):**
> Gần như toàn bộ trường hợp tăng của `E1/E3/E4` tập trung tại tầng **`H4_GT_168h` (`7/7` mô hình)**, nơi `E4_Asym_Norm` làm chi phí kỳ vọng trung bình `7` mô hình tăng từ `190,289.59 USD` (`E0_M7_Adaptive`) lên **`276,640.18 USD`**. Ngược lại, trong toàn bộ `6` tầng còn lại (`All`, `LE_168h`, `H1`, `H2a`, `H2b`, `H3` - tổng `42/42` cặp mỗi độ đo), `E4_Asym_Norm` và `E3_CQR` **giảm 100%** cả `Exp_Berth_Cost_USD`, `MPIW` và `Winkler_Score` ở mức `9/9` lượt Holm.

---

## 4. Số Liệu Bàn Giao Riêng Cho TV04 (`BT5 - Module M8`) & TV07 (`M6` / Slide)

1. **Cho TV04 sửa `BT5` (`Đề xuất ý tưởng làm giàu...docx` & `BT5 - Gom nhóm...docx`):**
   - Đối chiếu **`EXP2_TH2b_C10`** (cụm K-Means `10` trạng thái hành trình) với `B0` trên `benchmark_5horizons_wilcoxon_holm.csv` (bảng tách riêng `Có ý nghĩa 9/9` và `Trong đó có trung bình giảm Delta_Mean < 0`):

| Tầng đánh giá | `Winkler_90`: Có ý nghĩa `9/9` | `Winkler_90`: Trong đó trung bình giảm | `MAE_abs_err`: Có ý nghĩa `9/9` | `MAE_abs_err`: Trong đó trung bình giảm |
| :--- | :---: | :---: | :---: | :---: |
| **`All`** | `6 / 7` | `6 / 7` | `5 / 7` | `5 / 7` |
| **`LE_168h`** | `6 / 7` | `5 / 7` | `3 / 7` | `3 / 7` |
| **`H1_LE_24h`** | `7 / 7` | `6 / 7` | `3 / 7` | `3 / 7` |
| **`H2a_24_48h`** | `5 / 7` | `4 / 7` | `0 / 7` | `0 / 7` |
| **`H2b_48_72h`** | `6 / 7` | `5 / 7` | `0 / 7` | `0 / 7` |
| **`H3_72_168h`** | `4 / 7` | `3 / 7` | `3 / 7` | `3 / 7` |
| **`H4_GT_168h`** | `5 / 7` | `3 / 7` | `4 / 7` | `4 / 7` |

   - Với `CatBoost EXP2_TH2b_C10`, MAE toàn tập giảm từ `109.2108h` (`B0`) xuống **`107.2874h`** (`H3` đạt `59.5159h`). Khi viết cụm từ *"thắng cả 9 lượt"* trong `BT5`, cần đối chiếu thêm dấu chênh lệch của từng lượt trong `9` lượt chạy (không chỉ dựa vào `Delta_Mean`).
2. **Cho TV07 sửa `M6` & Slide:** Dùng đúng bảng phân tách hai chiều ở Mục `2.2` và `2.1`:
   - Khi nói về **`M6 V3_a2.5` vs `B0`**, phải phân biệt rõ theo khoảng rời: tại **`H4_GT_168h`** cả `7/7` mô hình đều giảm `AsymCost` (`-37,632.84`) và `MAE` (`-13.6592h`), trên **`All`** có `6/7` mô hình giảm `AsymCost`; còn tại **`H1_LE_24h`** (`7/7`), `H2a`, `H2b` và `LE_168h` thì `AsymCost` và `MAE` đều **tăng** (`+133.73` và `+4.4710h` ở `H1`), chỉ riêng `Winkler_90` giảm `7/7` ở `H1_LE_24h`.
