# CHƯƠNG 5 (PHẦN ĐÓNG GÓP): KẾT QUẢ THỰC NGHIỆM MODULE M1 VÀ MODULE M2

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Phạm vi tài liệu:** Trình bày và đối chiếu kết quả thực nghiệm Engine v2 của Module **M1 (Lọc ngoại lai & làm sạch nhiễu AIS)** và Module **M2 (Điền khuyết dữ liệu)** so với đường cơ sở **B0** trên 7 mô hình, 3 folds (`Fold_1/Q2`, `Fold_2/Q3`, `Fold_3/Q4`) và 3 tầng đánh giá (`All`, `LE_168h`, `GT_168h`).
- **Quy ước tính toán và đối chiếu:**
  - **Công thức chênh lệch:** $\Delta\text{MAE} = \text{MAE}_{\text{biến thể}} - \text{MAE}_{\text{B0}}$ (đơn vị: giờ). Giá trị **âm (`< 0`)** là biến thể giảm sai số so với `B0`; giá trị **dương (`> 0`)** là biến thể làm tăng sai số so với `B0`.
  - **Cách tổng hợp 3 fold:** Toàn bộ giá trị trung bình 3 fold trong phần này được tính theo **trung bình số học không trọng số (unweighted arithmetic mean)** trên 3 fold (`Fold_1`, `Fold_2`, `Fold_3`), khớp chuẩn với cách tổng hợp của các tệp `*_summary.csv` và `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` (sai lệch cực đại giữa số tự tính từ `buoc1_b0_m1_m2.csv` và `*_summary.csv` nhỏ hơn `5e-5` do `*_summary.csv` làm tròn 4 chữ số thập phân).
  - **Giải thích sai lệch làm tròn nhỏ (`0.0001h`) so với báo cáo tổng hợp:** Khi tính $\Delta\text{MAE}$ trực tiếp từ giá trị đầy đủ độ chính xác trong `*_folds.csv` rồi mới làm tròn 4 chữ số, một vài dòng có thể chênh `0.0001h` so với phép trừ hai số đã làm tròn trong báo cáo tổng hợp (ví dụ `V3_Solo_HinhHoc / TFT / All`: tính trực tiếp `+2.504346h -> +2.5043h`, còn trừ số đã làm tròn `116.9782 - 114.4738` ở Bảng 2.2b cho `+2.5044h`; tương tự `m1_b / ST-GNN / All`: tính trực tiếp `-1.082333h -> -1.0823h` so với `-1.0824h`). Ngoài ra, nếu tổng hợp theo trung bình có trọng số theo `N` thì kết quả sẽ khác nhẹ (ví dụ `CatBoost - m1_a - GT_168h`: trung bình không trọng số là `-2.3439h`, trong khi trung bình có trọng số là `-2.1783h` do `Fold_2/Q3` có số dòng `GT_168h` cao hơn `Fold_3/Q4`).
  - **Lưu ý về kiểm định ý nghĩa thống kê:** Kiểm tra workspace hiện tại cho thấy nhóm mới có script `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py`, **chưa có tệp kết quả kiểm định (`p-value` Wilcoxon / Diebold-Mariano / Paired Bootstrap) cho các cặp B0 vs M1 và B0 vs M2**. Do đó, toàn bộ nhận xét dưới đây chỉ mô tả chênh lệch thực nghiệm quan sát được và **chưa đưa ra kết luận về ý nghĩa thống kê**.

---

## 5.X. Kết quả thực nghiệm Module M1: Lọc ngoại lai và làm sạch nhiễu AIS

### 5.X.1. Mô tả cấu hình biến thể M1
Trên nền đường cơ sở **B0** (`sog` $\in [1.0, 40.0]$ kn, loại `status` $\in \{1.0, 5.0\}$, `Dist_To_Berth_NM` $\le 1800$ NM với Tanker / $\le 2300$ NM với Cargo, lọc tốc độ ngầm định $\ge 1.62$ kn chỉ trên `Train`), Module M1 thử nghiệm 2 biến thể lọc bước nhảy tọa độ AIS theo chuỗi thời gian cùng `(mmsi, trip_id)`:
- **`m1_a` (`Module1SpeedCap`):** Loại các bản tin tạo bước nhảy tọa độ bất thường giữa 2 bản tin liên tiếp cách nhau $(0, 60]$ phút khi vận tốc trắc địa suy ra vượt quá `45` knots.
- **`m1_b` (`Module1SpeedConsistency`):** Kế thừa `m1_a` và loại thêm các điểm dị thường cục bộ khi vận tốc suy ra vượt `30` knots đồng thời lớn hơn $\max(\text{SOG}_t, \text{SOG}_{t-1})$ trên `20` knots.

Cả hai biến thể đều giữ nguyên **100.00% số chuyến** (`2,500` trips/fold) và chỉ loại bỏ trung bình `0.4186%` số dòng (`m1_a`, còn `99.5814%`) và `0.4273%` số dòng (`m1_b`, còn `99.5727%`). Vì số dòng đánh giá trên tập `Eval` giữa `B0` và `m1_a`/`m1_b` khác nhau nhẹ, kết quả M1 được trình bày thành **hai phép đối chiếu riêng biệt**: (1) trên tập `Eval` đầy đủ của từng chạy (`*_folds.csv`) và (2) trên tập giao dòng chung `Common Rows` (`m1_common_rows_comparison.csv`).

### 5.X.2. Phép đối chiếu 1: Kết quả M1 trên tập `Eval` phân tầng (`All`, `LE_168h`, `GT_168h`)

Quy mô mẫu trung bình 3 fold trên từng tầng của phép đối chiếu `Eval`:
- **Tầng `All`:** `B0_N = 3,552,895.7` dòng/fold | `m1_a`: `3,537,966.0` dòng/fold (`Delta_N = -14,929.7`) | `m1_b`: `3,537,656.3` dòng/fold (`Delta_N = -15,239.3`).
- **Tầng `LE_168h`:** `B0_N = 2,791,993.3` dòng/fold | `m1_a`: `2,780,530.7` dòng/fold (`Delta_N = -11,462.7`) | `m1_b`: `2,780,313.7` dòng/fold (`Delta_N = -11,679.7`).
- **Tầng `GT_168h`:** `B0_N = 760,902.3` dòng/fold | `m1_a`: `757,435.3` dòng/fold (`Delta_N = -3,467.0`) | `m1_b`: `757,342.7` dòng/fold (`Delta_N = -3,559.7`).

#### Bảng 5.M1.1: So sánh `m1_a` và `m1_b` với `B0` trên tập `Eval` (Trung bình không trọng số 3 fold, 7 mô hình × 3 tầng)

| Biến thể | Mô hình | `All` B0 MAE (h) | `All` Var MAE (h) | `All` $\Delta\text{MAE}$ (h) | Số fold giảm (`All`) | `LE_168h` B0 MAE (h) | `LE_168h` Var MAE (h) | `LE_168h` $\Delta\text{MAE}$ (h) | Số fold giảm (`LE_168h`) | `GT_168h` B0 MAE (h) | `GT_168h` Var MAE (h) | `GT_168h` $\Delta\text{MAE}$ (h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `m1_a` | **CatBoost** | 113.7515 | **112.9462** | **-0.8052** | 2/3 | 24.8934 | 24.5072 | **-0.3862** | **3/3** | 439.9912 | **437.6474** | **-2.3439** |
| `m1_a` | XGBoost | 113.2425 | 113.1134 | -0.1291 | 2/3 | 24.3528 | 24.3802 | +0.0274 | 1/3 | 439.3150 | 438.6835 | -0.6315 |
| `m1_a` | ST-GNN | 113.5725 | 113.5550 | -0.0175 | 2/3 | 24.9443 | 24.8007 | -0.1436 | 2/3 | 438.6427 | 439.1100 | +0.4673 |
| `m1_a` | LightGBM | 113.9426 | 114.0076 | +0.0650 | 2/3 | 24.6989 | 24.8243 | +0.1253 | 1/3 | 441.3221 | 441.3042 | -0.0179 |
| `m1_a` | TFT | 114.4738 | 114.6786 | +0.2048 | 2/3 | 24.2458 | 24.1850 | -0.0608 | 2/3 | 445.1293 | 446.9506 | +1.8213 |
| `m1_a` | PatchTST | 114.8535 | 115.0621 | +0.2086 | 1/3 | 23.7802 | **23.3951** | -0.3852 | **3/3** | 449.1927 | 451.4377 | +2.2450 |
| `m1_a` | Bi-LSTM | 113.1153 | 113.3808 | +0.2655 | 2/3 | 23.8958 | 24.2556 | +0.3598 | 1/3 | 440.4914 | 440.6603 | +0.1689 |
| `m1_b` | **ST-GNN** | 113.5725 | **112.4901** | **-1.0823** | **3/3** | 24.9443 | 24.6927 | **-0.2517** | 1/3 | 438.6427 | **434.4492** | -4.1935 |
| `m1_b` | CatBoost | 113.7515 | 113.1210 | -0.6305 | 2/3 | 24.8934 | 24.6758 | -0.2176 | 2/3 | 439.9912 | 437.8126 | -2.1787 |
| `m1_b` | XGBoost | 113.2425 | 112.9910 | -0.2515 | **3/3** | 24.3528 | 24.4145 | +0.0617 | 1/3 | 439.3150 | 438.0316 | -1.2834 |
| `m1_b` | PatchTST | 114.8535 | 114.8154 | -0.0381 | 1/3 | 23.7802 | 24.9621 | +1.1819 | 0/3 | 449.1927 | 444.6767 | **-4.5161** |
| `m1_b` | LightGBM | 113.9426 | 114.2035 | +0.2609 | 0/3 | 24.6989 | 24.8393 | +0.1404 | 0/3 | 441.3221 | 442.1876 | +0.8654 |
| `m1_b` | Bi-LSTM | 113.1153 | 113.7244 | +0.6091 | 0/3 | 23.8958 | **24.0707** | +0.1749 | 2/3 | 440.4914 | 442.8637 | +2.3723 |
| `m1_b` | TFT | 114.4738 | 115.3656 | +0.8918 | 1/3 | 24.2458 | 24.4081 | +0.1624 | 2/3 | 445.1293 | 449.2141 | +4.0848 |

*Nguồn:* `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_b0_m1_m2.csv` (tổng hợp từ `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/00_baseline_b0_folds.csv`, `m1_outlier_m1_a_folds.csv`, `m1_outlier_m1_b_folds.csv`; đối chiếu khớp Bảng 2.1a trong `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`).

### 5.X.3. Phép đối chiếu 2: Kết quả M1 trên tập giao dòng chung `Common Rows`

**Xác minh phạm vi cột `Common_Rows`:** Kiểm tra trực tiếp hàm `compare_m1_common_rows` (`DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`, Cell 2) và cấu trúc tệp `m1_common_rows_comparison.csv` xác nhận:
- Cột `Common_Rows` (trung bình `3,537,966.0` dòng/fold ở `m1_a` và `3,537,656.3` dòng/fold ở `m1_b`) và `Fewer_Predicted_Rows` (`14,929.7` và `15,239.3` dòng/fold) là **số dòng toàn tập giao (`All`)** giữa dự báo `B0` và dự báo `m1_a`/`m1_b` theo khóa `row_id`.
- Tệp `m1_common_rows_comparison.csv` **không tách riêng cột đếm số dòng giao cho tầng `LE_168h` hay `GT_168h`**; hai cột `LE168_Delta_MAE_Common_hours` và `GT168_Delta_MAE_Common_hours` được tính trên tập con `y_true <= 168.0` và `y_true > 168.0` rút ra từ chính tập giao `pairs` toàn cục đó.

#### Bảng 5.M1.2: Đối chiếu công bằng `m1_a` và `m1_b` với `B0` trên tập giao `Common Rows` (Trung bình không trọng số 3 fold)

| Biến thể | Mô hình | `Common_Rows` TB/fold (`All`) | `Fewer_Rows` TB/fold (`All`) | Row Cov (%) | Base MAE Common `All` (h) | Var MAE Common `All` (h) | $\Delta\text{MAE}$ Common `All` (h) | $\Delta\text{MAE}$ Common `LE_168h` (h) | $\Delta\text{MAE}$ Common `GT_168h` (h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `m1_a` | **CatBoost** | 3,537,966.0 | 14,929.7 | 99.5814 | 113.7411 | **112.9463** | **-0.7948** | -0.3846 | **-2.4217** |
| `m1_a` | XGBoost | 3,537,966.0 | 14,929.7 | 99.5814 | 113.2383 | 113.1134 | -0.1249 | +0.0257 | -0.7248 |
| `m1_a` | ST-GNN | 3,537,966.0 | 14,929.7 | 99.5814 | 113.5707 | 113.5550 | -0.0157 | -0.1534 | +0.3919 |
| `m1_a` | LightGBM | 3,537,966.0 | 14,929.7 | 99.5814 | 113.9396 | 114.0076 | +0.0680 | +0.1260 | -0.1256 |
| `m1_a` | PatchTST | 3,537,966.0 | 14,929.7 | 99.5814 | 114.8513 | 115.0621 | +0.2109 | **-0.3953** | +2.1700 |
| `m1_a` | TFT | 3,537,966.0 | 14,929.7 | 99.5814 | 114.4648 | 114.6786 | +0.2138 | -0.0742 | +1.7885 |
| `m1_a` | Bi-LSTM | 3,537,966.0 | 14,929.7 | 99.5814 | 113.1116 | 113.3808 | +0.2691 | +0.3472 | +0.1086 |
| `m1_b` | **ST-GNN** | 3,537,656.3 | 15,239.3 | 99.5727 | 113.5677 | **112.4901** | **-1.0776** | **-0.2614** | -4.2681 |
| `m1_b` | CatBoost | 3,537,656.3 | 15,239.3 | 99.5727 | 113.7383 | 113.1210 | -0.6173 | -0.2159 | -2.2568 |
| `m1_b` | XGBoost | 3,537,656.3 | 15,239.3 | 99.5727 | 113.2355 | 112.9910 | -0.2446 | +0.0600 | -1.3770 |
| `m1_b` | PatchTST | 3,537,656.3 | 15,239.3 | 99.5727 | 114.8484 | 114.8154 | -0.0330 | +1.1718 | **-4.5914** |
| `m1_b` | LightGBM | 3,537,656.3 | 15,239.3 | 99.5727 | 113.9369 | 114.2035 | +0.2666 | +0.1411 | +0.7569 |
| `m1_b` | Bi-LSTM | 3,537,656.3 | 15,239.3 | 99.5727 | 113.1086 | 113.7244 | +0.6158 | +0.1622 | +2.3130 |
| `m1_b` | TFT | 3,537,656.3 | 15,239.3 | 99.5727 | 114.4617 | 115.3656 | +0.9039 | +0.1490 | +4.0534 |

*Nguồn:* `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/m1_common_rows_comparison.csv` (khớp 100% với Bảng 2.1b trong `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`). *Ghi chú:* Giá trị `Var MAE Common All` của `CatBoost - m1_a` là `112.9463` (làm tròn từ cột đã làm tròn 4 chữ số từng fold trong `m1_common_rows_comparison.csv`), chênh `0.0001h` so với `112.9462` tính từ đầy đủ chữ số trong `m1_outlier_m1_a_folds.csv`.

### 5.X.4. Minh họa chi tiết `CatBoost - m1_a - Q2 - LE_168h` và tính nhất quán qua các fold

#### Bảng 5.M1.3: Chi tiết từng fold của `CatBoost - m1_a` và `ST-GNN - m1_b` trên tập `Eval`

| Biến thể & Mô hình | Fold (`Eval_Q`) | Tầng | B0 MAE (h) | Var MAE (h) | $\Delta\text{MAE}$ (h) | `B0_N` | `Variant_N` | `Delta_N` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `m1_a` - CatBoost | `Fold_1 (Q2)` | `All` | 112.9242 | 111.6291 | -1.2951 | 3,543,951 | 3,521,204 | -22,747 |
| **`m1_a` - CatBoost** | **`Fold_1 (Q2)`** | **`LE_168h`** | **26.2470** | **25.6039** | **-0.6431** | **2,799,536** | **2,781,687** | **-17,849** |
| `m1_a` - CatBoost | `Fold_1 (Q2)` | `GT_168h` | 438.8928 | 435.2118 | -3.6809 | 744,415 | 739,517 | -4,898 |
| `m1_a` - CatBoost | `Fold_2 (Q3)` | `All` | 123.5935 | 123.6245 | +0.0309 | 3,632,498 | 3,616,543 | -15,955 |
| `m1_a` - CatBoost | `Fold_2 (Q3)` | `LE_168h` | 24.8454 | 24.7636 | -0.0818 | 2,781,585 | 2,769,520 | -12,065 |
| `m1_a` - CatBoost | `Fold_2 (Q3)` | `GT_168h` | 446.3953 | 446.8708 | +0.4755 | 850,913 | 847,023 | -3,890 |
| `m1_a` - CatBoost | `Fold_3 (Q4)` | `All` | 104.7367 | 103.5852 | -1.1516 | 3,482,238 | 3,476,151 | -6,087 |
| `m1_a` - CatBoost | `Fold_3 (Q4)` | `LE_168h` | 23.5878 | 23.1541 | -0.4336 | 2,794,859 | 2,790,385 | -4,474 |
| `m1_a` - CatBoost | `Fold_3 (Q4)` | `GT_168h` | 434.6856 | 430.8595 | -3.8261 | 687,379 | 685,766 | -1,613 |
| `m1_b` - ST-GNN | `Fold_1 (Q2)` | `All` | 112.7603 | 111.1349 | -1.6253 | 3,543,951 | 3,520,816 | -23,135 |
| `m1_b` - ST-GNN | `Fold_1 (Q2)` | `LE_168h` | 26.0378 | 24.3388 | -1.6991 | 2,799,536 | 2,781,386 | -18,150 |
| `m1_b` - ST-GNN | `Fold_2 (Q3)` | `All` | 123.7537 | 123.4150 | -0.3387 | 3,632,498 | 3,616,090 | -16,408 |
| `m1_b` - ST-GNN | `Fold_2 (Q3)` | `LE_168h` | 24.1403 | 24.3100 | +0.1697 | 2,781,585 | 2,769,234 | -12,351 |
| `m1_b` - ST-GNN | `Fold_3 (Q4)` | `All` | 104.2034 | 102.9205 | -1.2830 | 3,482,238 | 3,476,063 | -6,175 |
| `m1_b` - ST-GNN | `Fold_3 (Q4)` | `LE_168h` | 24.6549 | 25.4292 | +0.7743 | 2,794,859 | 2,790,321 | -4,538 |

*Nguồn:* `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_b0_m1_m2.csv`.

- **Ví dụ kiểm chứng `CatBoost - m1_a - Q2 - LE_168h`:** Trên tập `Eval` (`Fold_1`, `Q2`), `B0` đạt `26.2470h` (`2,799,536` dòng), `m1_a` đạt `25.6039h` (`2,781,687` dòng), cho $\Delta\text{MAE} = -0.6431\text{h}$ (`Delta_N = -17,849` dòng). Khi đối chiếu trên tập giao dòng chung `m1_common_rows_comparison.csv` (`Common_Rows = 3,521,204` dòng toàn cục, `Fewer_Predicted_Rows = 22,747`), cùng cặp này đạt `LE168_Delta_MAE_Common_hours = -0.6334h`. Cả hai phép đối chiếu đều xác nhận xu hướng giảm sai số rõ rệt trên `Q2`.
- **Đánh giá tính nhất quán qua 3 fold:**
  - **Không đồng nhất trên toàn bộ 7 mô hình và 3 tầng:** Hiệu quả của M1 phụ thuộc mạnh vào kiến trúc mô hình và mùa vụ từng quý.
  - Ở **`m1_a`**, `CatBoost` cải thiện nhất quán **3/3 fold trên tầng `LE_168h`** (`-0.6431h` ở Q2, `-0.0818h` ở Q3, `-0.4336h` ở Q4; trung bình `-0.3862h`), nhưng trên `All` và `GT_168h` lại tăng nhẹ ở `Fold_2/Q3` (`+0.0309h` và `+0.4755h`, chỉ cải thiện 2/3 fold). Tương tự, `PatchTST` cải thiện **3/3 fold trên `LE_168h`** (đạt MAE thấp nhất nhóm M1 ở `LE_168h`: `23.3951h`, $\Delta = -0.3852\text{h}$), nhưng lại xấu đi trên `GT_168h` (`+2.2450h`) khiến `All` tăng `+0.2086h`.
  - Ở **`m1_b`**, `ST-GNN` cải thiện **3/3 fold trên `All`** (`-1.6253h`, `-0.3387h`, `-1.2830h`; trung bình `-1.0823h` trên `Eval` và `-1.0776h` trên `Common Rows`) và **3/3 fold trên `GT_168h`** (`-4.1935h`), nhưng trên `LE_168h` chỉ giảm ở `Fold_1/Q2` (`-1.6991h`) còn tăng ở `Q3` (`+0.1697h`) và `Q4` (`+0.7743h`). `XGBoost` cũng giảm **3/3 fold trên `All`** (`-0.2515h`), trong khi `LightGBM` (`+0.2609h`, 0/3 fold) và `Bi-LSTM` (`+0.6091h`, 0/3 fold) tăng MAE ở cả 3 fold.

---

## 5.Y. Kết quả thực nghiệm Module M2: Điền khuyết dữ liệu

Kết quả Module M2 được tách làm **hai phần độc lập** theo đúng bản chất đo lường: **(1) Kết quả dự báo ETA (giờ)** trên Engine v2 của 4 biến thể `V1_Solo_Goc`, `V2_Solo_NoiSuy`, `V3_Solo_HinhHoc`, `V4_Full_Combined` so với `B0` (`Delta_N = 0` trong CSV xác nhận số mẫu bằng nhau trên cả 3 tầng; đồng thời kiểm tra trực tiếp mã nguồn `Module2Imputer..Module2_V4_FullCombined` và `run_expanding_window_experiment` trong Runner 1 xác nhận `M2` không loại hay sắp xếp lại dòng Eval nên bảo toàn cùng tập `_eval_row_id` như `B0`), và **(2) Benchmark Mask-and-Recover (m)** khôi phục thuộc tính thân vỏ tĩnh `draft`, `length`, `width`.

### 5.Y.1. Kết quả dự báo ETA theo giờ của 4 biến thể M2 so với `B0` (Engine v2)

Quy mô mẫu trung bình 3 fold trên mỗi tầng bằng đúng `B0` (`Delta_N = 0` ở tất cả 126 dòng): `All = 3,552,895.7`, `LE_168h = 2,791,993.3`, `GT_168h = 760,902.3` dòng/fold.

#### Bảng 5.M2.1: So sánh 4 biến thể M2 với `B0` theo MAE (giờ) trên cả 3 tầng (Trung bình không trọng số 3 fold)

| Biến thể | Mô hình | `All` Var MAE (h) | `All` $\Delta\text{MAE}$ (h) | Fold giảm (`All`) | `LE_168h` Var MAE (h) | `LE_168h` $\Delta\text{MAE}$ (h) | Fold giảm (`LE_168h`) | `GT_168h` Var MAE (h) | `GT_168h` $\Delta\text{MAE}$ (h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `V1_Solo_Goc` | CatBoost | 113.4273 | -0.3242 | 2/3 | 24.6823 | -0.2111 | 3/3 | 439.1301 | -0.8611 |
| `V1_Solo_Goc` | ST-GNN | 113.3953 | -0.1771 | 2/3 | 24.7354 | -0.2089 | 1/3 | 438.5635 | -0.0792 |
| `V1_Solo_Goc` | XGBoost | 113.1214 | -0.1211 | 2/3 | 24.3422 | -0.0107 | 1/3 | 438.8544 | -0.4606 |
| `V1_Solo_Goc` | LightGBM | 113.8674 | -0.0752 | 1/3 | 24.6804 | -0.0185 | 1/3 | 441.0187 | -0.3034 |
| `V1_Solo_Goc` | TFT | 114.6009 | +0.1271 | 1/3 | 23.9556 | -0.2902 | 3/3 | 447.1845 | +2.0552 |
| `V1_Solo_Goc` | Bi-LSTM | 114.0872 | +0.9719 | 0/3 | 24.4622 | +0.5664 | 1/3 | 442.9929 | +2.5016 |
| `V1_Solo_Goc` | PatchTST | 115.9515 | +1.0980 | 1/3 | 24.2300 | +0.4498 | 1/3 | 452.4991 | +3.3063 |
| `V2_Solo_NoiSuy` | **ST-GNN** | 113.1118 | **-0.4607** | **3/3** | 24.7706 | -0.1737 | 1/3 | **437.1718** | **-1.4709** |
| `V2_Solo_NoiSuy` | CatBoost | 113.6998 | -0.0517 | 2/3 | 24.7966 | -0.0968 | 2/3 | 439.9874 | -0.0038 |
| `V2_Solo_NoiSuy` | XGBoost | 113.2065 | -0.0359 | 1/3 | 24.3267 | -0.0262 | 2/3 | 439.2105 | -0.1045 |
| `V2_Solo_NoiSuy` | LightGBM | 113.9331 | -0.0095 | 2/3 | 24.7437 | +0.0448 | 1/3 | 441.1400 | -0.1821 |
| `V2_Solo_NoiSuy` | Bi-LSTM | 113.6957 | +0.5804 | 1/3 | 24.2882 | +0.3924 | 1/3 | 441.6278 | +1.1364 |
| `V2_Solo_NoiSuy` | PatchTST | 115.5056 | +0.6522 | 1/3 | 23.9650 | +0.1848 | 1/3 | 451.5413 | +2.3486 |
| `V2_Solo_NoiSuy` | TFT | 115.2046 | +0.7307 | 1/3 | 24.2789 | +0.0331 | 1/3 | 448.8160 | +3.6867 |
| `V3_Solo_HinhHoc` | ST-GNN | 113.3237 | -0.2488 | 1/3 | 24.9168 | -0.0275 | 2/3 | 437.4226 | -1.2201 |
| `V3_Solo_HinhHoc` | CatBoost | 113.5796 | -0.1719 | 1/3 | 24.7785 | -0.1149 | 2/3 | 439.4960 | -0.4952 |
| `V3_Solo_HinhHoc` | LightGBM | 113.9344 | -0.0082 | 2/3 | 24.6059 | -0.0931 | 3/3 | 441.6408 | +0.3187 |
| `V3_Solo_HinhHoc` | XGBoost | 113.2424 | -0.0001 | 2/3 | 24.3798 | +0.0270 | 1/3 | 439.2455 | -0.0695 |
| `V3_Solo_HinhHoc` | Bi-LSTM | 113.5900 | +0.4747 | 0/3 | 24.0261 | +0.1303 | 1/3 | 442.3084 | +1.8170 |
| `V3_Solo_HinhHoc` | PatchTST | 115.5473 | +0.6939 | 1/3 | 24.3291 | +0.5489 | 0/3 | 450.3753 | +1.1826 |
| `V3_Solo_HinhHoc` | **TFT** | 116.9782 | +2.5043 | 0/3 | **23.4941** | **-0.7516** | 2/3 | 459.7026 | +14.5733 |
| `V4_Full_Combined` | CatBoost | 113.5598 | -0.1917 | 2/3 | 24.7745 | -0.1189 | 2/3 | 439.4044 | -0.5868 |
| `V4_Full_Combined` | **XGBoost** | **113.0928** | -0.1497 | 1/3 | 24.4219 | +0.0691 | 0/3 | 438.4255 | -0.8895 |
| `V4_Full_Combined` | TFT | 114.3655 | -0.1083 | 1/3 | 23.8723 | -0.3735 | 2/3 | 446.3372 | +1.2079 |
| `V4_Full_Combined` | ST-GNN | 113.5139 | -0.0585 | 1/3 | 24.8639 | -0.0804 | 1/3 | 438.6241 | -0.0186 |
| `V4_Full_Combined` | LightGBM | 113.9572 | +0.0146 | 1/3 | 24.6981 | -0.0008 | 2/3 | 441.4065 | +0.0844 |
| `V4_Full_Combined` | Bi-LSTM | 113.8415 | +0.7262 | 1/3 | 24.5876 | +0.6918 | 1/3 | 441.2865 | +0.7951 |
| `V4_Full_Combined` | PatchTST | 115.6599 | +0.8064 | 1/3 | 24.2749 | +0.4947 | 1/3 | 451.0614 | +1.8686 |

*Nguồn:* `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc1_b0_m1_m2.csv` (tổng hợp từ `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/00_baseline_b0_folds.csv` và 4 tệp `m2_impute_*_folds.csv`; đối chiếu khớp Bảng 2.2b trong `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`).

- **Xác định biến thể tốt nhất theo từng tiêu chí, mô hình và tầng:**
  - **Tầng `All` - tiêu chí MAE thấp nhất tuyệt đối:** `V4_Full_Combined` trên **`XGBoost`** đạt `113.0928h` ($\Delta\text{MAE} = -0.1497\text{h}$ so với `B0 XGBoost`).
  - **Tầng `All` - tiêu chí mức giảm $\Delta\text{MAE}$ mạnh nhất so với `B0`:** `V2_Solo_NoiSuy` trên **`ST-GNN`** đạt $\Delta\text{MAE} = -0.4607\text{h}$ (`113.1118h`, cải thiện **3/3 fold**).
  - **Tầng `LE_168h` - cả hai tiêu chí MAE thấp nhất tuyệt đối lẫn $\Delta\text{MAE}$ tốt nhất:** `V3_Solo_HinhHoc` trên **`TFT`** đạt `23.4941h` ($\Delta\text{MAE} = -0.7516\text{h}$, giảm 2/3 fold); kế đến là `V4_Full_Combined` trên **`TFT`** (`23.8723h`, $\Delta = -0.3735\text{h}$).
  - **Tầng `GT_168h` - cả hai tiêu chí MAE thấp nhất tuyệt đối lẫn $\Delta\text{MAE}$ tốt nhất:** `V2_Solo_NoiSuy` trên **`ST-GNN`** đạt `437.1718h` ($\Delta\text{MAE} = -1.4709\text{h}$, giảm **3/3 fold**).
- **Các trường hợp MAE tăng ($\Delta\text{MAE} > 0$) cần lưu ý:**
  - **Tăng mạnh nhất trên `All` và `GT_168h`:** `V3_Solo_HinhHoc` trên **`TFT`** làm `All` tăng `+2.5043h` (`116.9782h`, tăng ở cả 3/3 fold) do nhóm đuôi dài `GT_168h` tăng tới `+14.5733h` (`459.7026h`), dù chính cấu hình này lại giảm mạnh nhất ở `LE_168h` (`-0.7516h`). Đây là hiện tượng đánh đổi rõ rệt giữa hai tầng chân trời.
  - **`Bi-LSTM` và `PatchTST` tăng MAE trên cả 4 biến thể M2 ở cả 3 tầng:** trên `All`, `Bi-LSTM` tăng từ `+0.4747h` (`V3`) đến `+0.9719h` (`V1`), còn `PatchTST` tăng từ `+0.6522h` (`V2`) đến `+1.0980h` (`V1`); trên `LE_168h`, `Bi-LSTM` tăng cao nhất ở `V4_Full_Combined` (`+0.6918h`) và `PatchTST` tăng cao nhất ở `V3_Solo_HinhHoc` (`+0.5489h`).
  - **Trong nhóm GBDT:** Mức thay đổi nhìn chung rất nhỏ; vẫn ghi nhận tăng nhẹ ở `LightGBM` trên `V4_Full_Combined` (`All`: `+0.0146h`, `GT_168h`: `+0.0844h`) và `V2_Solo_NoiSuy` (`LE_168h`: `+0.0448h`), cũng như `XGBoost` trên `V4_Full_Combined` (`LE_168h`: `+0.0691h`, 0/3 fold giảm) và `V3_Solo_HinhHoc` (`LE_168h`: `+0.0270h`).

### 5.Y.2. Kết quả Benchmark Mask-and-Recover khôi phục thuộc tính thân vỏ (`draft`, `length`, `width`)

Khác với bài toán dự báo ETA (đơn vị: giờ), thí nghiệm **Mask-and-Recover** (20 lần lặp che ngẫu nhiên và khôi phục) đánh giá trực tiếp độ chính xác vật lý (đơn vị: mét) của chiến lược điền khuyết 3 cấp `cascade_3level` (`mmsi -> vessel_type -> group`) so với 4 chiến lược đối chứng (`type_min30`, `group`, `global`, `zero`).

#### Bảng 5.M2.2: Kết quả Mask-and-Recover cho `draft`, `length` và `width` (20 lần lặp, đơn vị: mét)

| Thuộc tính | Chiến lược | `MAE_mean` (m) | `MAE_std` (m) | `RMSE_mean` (m) | `RMSE_std` (m) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `draft` | **`cascade_3level`** | **1.0601** | 0.0158 | **1.5758** | 0.0236 |
| `draft` | `type_min30` | 1.6909 | 0.0178 | 2.2396 | 0.0236 |
| `draft` | `group` | 1.8843 | 0.0176 | 2.4055 | 0.0215 |
| `draft` | `global` | 1.8857 | 0.0177 | 2.4029 | 0.0214 |
| `draft` | `zero` | 8.9389 | 0.0215 | 9.2562 | 0.0227 |
| `length` | **`cascade_3level`** | **7.3964** | 0.2977 | **24.9425** | 0.6947 |
| `length` | `type_min30` | 42.0608 | 0.5924 | 60.2209 | 0.7551 |
| `length` | `group` | 48.5986 | 0.5527 | 67.6371 | 0.6012 |
| `length` | `global` | 50.2317 | 0.5359 | 67.3899 | 0.5998 |
| `length` | `zero` | 214.7378 | 0.7019 | 224.5125 | 0.7356 |
| `width` | **`cascade_3level`** | **1.0374** | 0.0462 | **3.4762** | 0.0928 |
| `width` | `type_min30` | 5.9251 | 0.0716 | 8.1887 | 0.0818 |
| `width` | `group` | 6.2669 | 0.0682 | 8.6645 | 0.0655 |
| `width` | `global` | 6.2669 | 0.0682 | 8.6645 | 0.0655 |
| `width` | `zero` | 32.1043 | 0.0680 | 33.2528 | 0.0688 |

*Nguồn:* `05_Output_Cac_Notebook/06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/IMPUTE_BENCHMARK/table_6_1_mask_recover.csv` (đối chiếu khớp Bảng 2.2a trong `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`).

- **Nhận xét tách bạch giữa hai nhóm kết quả M2:** Chiến lược `cascade_3level` vượt trội rất lớn ở bài toán khôi phục kích thước thân vỏ (giảm MAE từ `42.06m -> 7.40m` ở `length`, `5.93m -> 1.04m` ở `width`, và `1.69m -> 1.06m` ở `draft` so với `type_min30`). Tuy nhiên, khi đưa các biến thể điền khuyết động (`V1..V4`) vào bài toán dự báo ETA trên Engine v2, mức cải thiện MAE theo giờ khá khiêm tốn trên GBDT và `ST-GNN` (tốt nhất `-0.4607h` ở `All` và `-0.7516h` ở `LE_168h`), đồng thời làm tăng MAE trên `Bi-LSTM`, `PatchTST` và một số cấu hình `TFT`. Do chưa có kết quả kiểm định thống kê (`p-value`) cho các cặp B0 vs M2, các mức chênh lệch ETA nhỏ này chỉ được xem là xu hướng thực nghiệm quan sát được và cần được kiểm chứng thêm ở bước kiểm định thống kê của nhóm.
