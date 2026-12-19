# Nhật Ký Thực Nghiệm Tổng Hợp - Nhóm 03 (DS317.R11)

- **Người tổng hợp:** Đỗ Văn Lộc (MSSV: `24520977` - TV02, Thư ký nhóm)
- **Ngày cập nhật:** `18/12/2026` (đồng bộ số liệu sau RTMA `q1..q4` cho tới **Đợt 26** và **Thực nghiệm 27 - Bàn giao `CatBoost · quantile_log` 3-seed kèm `M7+` calibrator cho Web Demo**)
- **Hệ quy chiếu chuẩn:** Engine v2.1 (`3 Seeds = [42, 100, 999] x 3 Folds = 9` lượt/biến thể, 5 khoảng rời đóng phải `[0, 24]h`, `(24, 48]h`, `(48, 72]h`, `(72, 168]h`, `> 168h`), sử dụng dấu `-` ASCII chuẩn.
- **Nguồn chân lý đối chiếu:**
  - `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Nhật ký toàn bộ thực nghiệm dự báo ETA.md` (đủ Mục `00a` - Mục `25` / Đợt `26`)
  - `00_Quan_Ly_Va_Tai_Lieu_Chung/Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md`
  - `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv`
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md` (Đợt `24`) & `stage2_tpe/tong_hop_best_params.md`
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md` (Đợt `25`, `exp25_6models_eval.csv`)
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md` (Đợt `26`, `exp26_all_eval.csv`)
  - `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/27_CatBoost_Quantile_Demo_Export/results/EXP27_SUMMARY.md` & `DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/Ban_Giao_CatBoost_Quantile_Demo.md` (Thực nghiệm `27`)

---

## 1. Tiến trình Toàn bộ các Giai đoạn Thực nghiệm (GĐ1 - GĐ10, đủ tới Đợt 26)

| Giai đoạn / Đợt | Mục tiêu kỹ thuật | Quy mô dữ liệu & Giao thức | Sản phẩm / Tệp đối chứng | Vị trí Báo cáo | Kết quả nổi bật |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GĐ1 - Kiểm toán & Làm sạch Dữ liệu** | Thu thập NOAA AIS 2025 + RTMA 2025; kiểm toán 6 chiều DAMA-DMBOK | `320.78M` pre-split -> `208.62M RAW_18` -> `96.99M PREP_27` (`102,050` chuyến, `11,632` tàu) | `dama_comparison_raw_vs_prep27.csv`, `dama_quarterly_before_after_summary.csv` | Báo cáo chính (Ch.3) | Consistency: `51.14% -> 99.99%`; Validity: `49.66% -> 97.39%`; Uniqueness: `100.00%` |
| **GĐ2 - Kiểm chứng Chống Rò rỉ (`AccTEMPO`)** | Chứng minh tính sạch của chia tập Out-of-Time `80/10/10` | `4` phiên bản kiểm thử (`V0..V3`) theo giao thức AccTEMPO | `acctempo_diagnostic_summary.csv`, `acctempo_m1_summary.csv` | Báo cáo chính (Ch.3) | `V3_Leak_Control` đạt `S_perf = 0.9891` nhưng `S_san = 0.3923`, `M1 = 0.6320` (bắt được rò rỉ); `V1_Prep27_Clean` đạt `S_san = 0.7702`, `M1 = 0.8144`; sau RTMA `q1..q4`, **`V2_Enriched_M3_M4`** đạt `M1 = 0.8188 +/- 0.0011` (`S_perf = 0.8612`, `S_san = 0.7659`, vượt `V1`) |
| **GĐ3 - Baseline & Ablation 8 Module (`M1..M8`)** | Đánh giá độc lập từng module trên `7` mô hình (3 GBDT + 4 DL) x `3` seeds | Expanding Window 3 Folds (`Q1->Q2`, `Q1-Q2->Q3`, `Q1-Q3->Q4`), `49` notebook Kaggle | `06_Results/experiment_log.csv` (`303` dòng gốc sau RTMA `q1..q4`), `stability_9runs_fold_seed_3seeds.csv` | Báo cáo chính (Ch.4-5) | Cô lập rõ tác động từng module `M1..M8`; `M5 log1p` cải thiện mạnh tầm ngắn-trung hạn (`LE_168h` giảm `-11.24%` trên `CatBoost`) |
| **GĐ4 - Kết hợp Module (`C0..C3`) & Benchmark 5 Khoảng rời** | Đánh giá kết hợp tích lũy `C0..C3` theo 5 khoảng rời đóng phải | `21,672` lượt chạy cá thể, `2,408` dòng summary, `6,615` cặp Wilcoxon Holm | `experiment_log.csv`, `wape_mase_summary_3seeds.csv`, `benchmark_5horizons_mean_std.csv` (pre-RTMA `2026-12-10`) | Báo cáo chính (Ch.4-5) | Sau RTMA `q1..q4`, **`C3_Full_Log1p - XGBoost`** đạt `LE_168h MAE = 20.9445 +/- 0.3513h` (`R2 = 0.2211`, `WAPE = 47.50%`, `MASE = 0.6647`); bảng phân rã 5 khoảng rời `2026-12-10` ghi `20.9209 +/- 0.3899h`, `H1 = 4.2937h` (`Within_3h = 56.25%`) |
| **GĐ5 - Hiệu chuẩn Bất định `M7+ Safe Conformal`** | Thu hẹp khoảng tin cậy `MPIW_90` và tối ưu chi phí vận hành cảng | `7` biến thể `M7+` (`E0..E5`) x `7` mô hình x `12` phân tầng, `735` cặp Holm (`663/735` cặp `9/9` `p < 0.05`) | `06_Results/experiment_log.csv` (+`49` = `352` dòng tới mốc `M7+`), `m7_plus_bang_chung_cai_thien_7models_3seeds.csv` | Báo cáo chính (Ch.4-6, Slide) + bảng đầy đủ ở Phụ lục | XGBoost `<=168h`: `E3 CQR Mondrian` (`PICP 95.33%`, `MPIW 321.90h`); **`E4 Asym Norm (0.030/0.070)`** (`PICP 94.02%`, `MPIW 308.35h`, giảm Winkler `64.72%` so với `E0`; tại `H1_LE_24h` giảm `MPIW` `82.96%`: `785.09h -> 133.77h`, `PICP`: `91.43% -> 95.74%`) |
| **GĐ6 - Giám sát Trôi dữ liệu (`PSI/JSD`) & ROI Cảng biển** | Đo lường độ trôi phân phối Q1-Q4 và quy đổi giá trị kinh tế USD | Toàn tập `97.00M` dòng `Q1_Q3` vs `Q4`; đơn giá ILWU `56.85 USD/h/người` (tổ 12 người `682.20 USD/h`), lưu tàu `15,800 - 90,500 USD/ngày` | `drift_monitoring_psi_jsd_3seeds.csv`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx` | Báo cáo chính (Ch.5-6, Slide) | Mọi biến cốt lõi `Stable` (`PSI <= 0.0115`). Bản ROI 5 khoảng rời mới nhất (Base `2,400` lượt/năm, MLOps `150,000 USD/năm`): `Gross = 2,689,154.95 USD/năm`, `Net = 2,539,154.95 USD/năm`, `ROI = 1,692.77%`, hoàn vốn `0.67` tháng |
| **GĐ7 - Chuỗi Mở rộng Sau `M7+` (`Đợt 07 - Đợt 23`)** | Tái lập SOTA (`Đợt 07, 15, 16`), ablation nâng cao trên `C3` (`Đợt 08-14, 17-19`), kiểm soát rò rỉ (`Đợt 20`), tìm kiếm Optuna (`Đợt 21-23`) | Mở rộng qua các nhánh `07..23` trên chuẩn `Engine v2.1` (`3 folds x 3 seeds`, đối chứng `eval_sha256` khớp `9/9`) | `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07..23`, `Nhật ký toàn bộ thực nghiệm dự báo ETA.md` (Mục `11-22`) | Tóm lược SOTA (`Đợt 15-16`) & quy trình TPE (`Đợt 21-23`) ở Ch.4-5; toàn bộ bảng chi tiết & nhật ký thất bại ở **Phụ lục** | Xác định cơ chế `two/three_checkpoint` và `disagreement_grouped_mix` (`Đợt 18`: `19.903 / 18.856 / 19.715h`); phát hiện `OLS Val_Cal` (`Đợt 19`) bùng nổ (`113.947 - 151.047h`); **dừng `Đợt 20` (`BATCH_SUSPENDED`)** do rò rỉ trong mẫu; `XGBoost TPE` hoàn tất `30/30` trials ở 3 fold (`RF TPE` dừng ở `2/30`) |
| **GĐ8 - Chuẩn hóa & Tối ưu 7 Mô hình Baseline (`Đợt 24`)** | Áp dụng `macro_hours`, `two/three_checkpoint`, `disagreement_grouped_mix` và `Optuna TPE 30/30` cho đủ `7` Baseline | `81/81` notebook (`36` GĐ1 + `18` TPE `30/30` + `27` Eval 3-seed), `0` lỗi, `702` dòng Eval (`78` ứng viên), `eval_sha256` khớp `100%` (`9/9`) | `24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md`, `stage2_tpe/tong_hop_best_params.md`, `dispatch_state_s1_s2tpe.json` | **Báo cáo chính (Ch.4, Ch.5, Ch.6, Ch.7, Slide, Demo App)** | Sau RTMA `q1..q4`: **1-checkpoint dẫn đầu** `xgb_tpe_macro_hours` (`19.988 / 19.384 / 19.989h`). **Trộn đa checkpoint dẫn đầu:** `cat_tpe_disagreement_grouped_mix` (`19.840 / 18.788 / 19.702h`), `xgb_tpe_two_checkpoint` (Fold 3: `19.679h`). DL vẫn thua GBDT |
| **GĐ9 - Mở rộng `10, 12, 13` cho 6 Mô hình Còn lại (`Đợt 25`)** | Đối chứng đủ `7` Baseline với `m8_off/c10/full`, `pooled_hours`, `physical`, `hist1h/3h/6h/12h`, `ordinal` | `87/87` notebook (`54` CPU + `24` GPU + `9` GPU `ordinal`), `0` lỗi, `594` dòng Eval, `eval_sha256` khớp `100%` (`9/9`) | `25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md`, `exp25_6models_eval.csv`, `dispatch_state_exp25.json` | `1` đoạn tóm lược ở Ch.5 + bảng chi tiết ở **Phụ lục** | `pooled_hours` tiệm cận `macro_hours`; `hist3h` cải thiện nhẹ `mae_log` GBDT (`LightGBM`: `21.641 / 20.568 / 20.771h`, `CatBoost`: `21.675 / 20.246 / 20.749h`); `physical` (`25.078 - 29.739h`) và `ordinal` (`20.704 - 24.631h`) đều kém trên cả `7` mô hình |
| **GĐ10 - Khóa kín Ma trận `09, 11, 14, 17, 18, 19` trên 7 Mô hình (`Đợt 26`)** | Hoàn tất toàn bộ nhánh còn thiếu (`calibration`, `M3 ablation`, `quantile`, `approach`, `soft_gate`, `gps`, `waiting`, `rf_blend_*`, `weighted`, `ais`, `OLS`/`eq_*`) | `99/99` notebook Kaggle (`1,899` dòng Eval, `0` lỗi, `0` lệch `eval_sha256`) + tổng hợp offline (`1,836` dòng Eval khớp `cal_hash`/`eval_hash`) = **`3,735` dòng Eval mới** | `26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md`, `exp26_all_eval.csv`, `exp26_offline_ols_weights.json`, `dispatch_state_exp26.json` | `2-3` câu tóm lược ở Ch.5 + bảng chi tiết ở **Phụ lục** | `quantile_log` vượt `c3_mae_log` trên cả `7` mô hình (Fold 2: `CatBoost 19.696h`, `LightGBM 19.737h`, `TFT 20.294h`) nhưng không vượt TPE Đợt 24; `rf_blend_by_pred` & `eq_3+5` hạ MAE DL (`TFT` Fold 2 `19.586h`); `cal_*`, `weighted`, `soft_gate`, `ols_full` (`100.851 - 152.607h`) đều kém -> **giữ nguyên 2 ứng viên vô địch từ Đợt 24** |
| **GĐ11 - Xuất Trọng số & Triển khai Web Demo (`Thực nghiệm 27` & `app.py`)** | Chốt mô hình 1-checkpoint tối ưu khung `0-24h` (`CatBoost · quantile_log`) kèm `M7+` calibrator riêng cho giao diện 3 tab ẩn danh (`demo_sample_3000`) | Huấn luyện & xuất đủ `9` tệp `.cbm` (`3 seeds x 3 folds`), `preprocessors.joblib` và `m7_plus_catboost_quantile_calibrator_seed42_fold3.joblib` (`eval_sha256` khớp `100%`) | `27_CatBoost_Quantile_Demo_Export/results/EXP27_SUMMARY.md`, `03_SourceCode/demo_app/`, `07_Demo/Ban_Giao_CatBoost_Quantile_Demo.md` | **Báo cáo chính (Ch.6) & Demo App** | Khóa duy nhất **`c3_full_catboost_quantile`** (`3-Seed Fold 3`: `0-24h 3.295h`, `LE_168h 20.272h`; `Seed 42 Fold 3`: `0-24h 3.264h`, `Within_3h 66.63%`, `R2 0.2534`). Test `demo_sample_3000` (`Trip_Hash_ID`): `MAE 0-24h = 3.36h`, `M7+ E4 Cov = 95.83%`, `AppTest` `0` exception |

*Lưu ý đối chiếu phạm vi log:* Mốc `352` dòng trong `06_Results/experiment_log.csv` chỉ phản ánh đến hết `GĐ5 (M7+)`. Tính đến `16/12/2026`, quy mô thực nghiệm đã mở rộng vượt xa mốc `352` dòng, bổ sung trọn vẹn chuỗi `07_..26_` (riêng 3 đợt chuẩn hóa cuối `Đợt 24-26` gồm `81 + 87 + 99 = 267` notebook Kaggle hoàn tất với `702 + 594 + 3,735 = 5,031` dòng Eval mới, `0` lỗi toàn vẹn SHA-256).

---

## 2. Kết quả Benchmark `Engine v2.1` Theo 5 Khoảng Rời (`benchmark_5horizons`, Pre-RTMA `2026-12-10`) & Tổng hợp Sau RTMA `q1..q4`

*Nguồn đối chứng trực tiếp:* `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv` *(lưu ý: bảng phân rã 5 khoảng rời sinh ngày `2026-12-10` trước đợt vá RTMA `q1..q4`; số liệu gộp mới nhất sau RTMA `q1..q4` xem `experiment_log.csv` và `So_Sanh_Truoc_Sau_RTMA_q1_q4.md`: `C3_Full_Log1p XGBoost LE_168h = 20.9445 +/- 0.3513h`, `WAPE = 47.50%`; `C2_Plus_M4_M8 XGBoost All = 106.5993 +/- 3.3704h`, `CatBoost All = 106.6108 +/- 3.4547h`)*.

| Phân tầng / Khoảng rời | Tỷ trọng Eval | `B0` tốt nhất (MAE / WAPE) | `C3_Full_Log1p - XGBoost` (`2026-12-10` pre-RTMA) | `WAPE (%)` (`C3 XGBoost`) | `Within_3h (%)` (`C3 XGBoost`) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **`H1_LE_24h` (`[0, 24]`h)** | `33.57%` | `PatchTST`: `5.9706h` / `59.87%` | `4.2937 +/- 0.1249h` *(TFT: `4.0604h`)* | `43.06%` | `56.25%` |
| **`H2a_24_48h` (`(24, 48]`h)** | `17.36%` | `TFT`: `16.9027h` / `48.27%` | **`14.2145 +/- 0.3484h`** | `40.59%` | `13.72%` |
| **`H2b_48_72h` (`(48, 72]`h)** | `10.64%` | `Bi-LSTM`: `29.6070h` / `50.22%` | **`25.8693 +/- 0.4496h`** | `43.88%` | `7.75%` |
| **`H3_72_168h` (`(72, 168]`h)** | `17.49%` | `CatBoost`: `61.4839h` / `56.12%` | `56.5203 +/- 0.5789h` *(CatBoost: `56.5078h`)* | `51.59%` | `3.63%` |
| **`LE_168h` (`<= 168`h)** | `79.06%` | `Bi-LSTM`: `24.2674h` / `55.03%` | `20.9209 +/- 0.3899h` *(Sau RTMA `q1..q4`: `20.9445 +/- 0.3513h`)* | `47.45%` *(Sau RTMA: `47.50%`)* | `28.76%` |
| **`H4_GT_168h` (`> 168`h)** | `20.94%` | `LightGBM`: `429.6579h` / `79.52%` | `431.2155 +/- 9.4537h` *(C2 ST-GNN: `419.1441h`)* | `79.83%` | `0.44%` |
| **`All` (Toàn cục)** | `100.00%` | `LightGBM`: `109.2057h` / `73.71%` | `106.8709 +/- 3.7747h` *(Sau RTMA `q1..q4`: C2 XGB `106.5993h`, C2 Cat `106.6108h`)* | `72.17%` | `22.84%` |

---

## 3. Bảng Kết quả Chuẩn hóa Nâng cấp `Đợt 24` (`Optuna TPE` + Trộn Checkpoint, Trung bình 3 Seeds sau RTMA `q1..q4`)

*Nguồn đối chứng trực tiếp:* `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md` (bản mới sau RTMA `q1..q4`, đã xác nhận giữ nguyên thứ hạng dẫn đầu sau `Đợt 25` và `Đợt 26`). Đơn vị: giờ (`h`), cột `Gộp <= 168h`.

| Cấu hình mô hình (Đợt 24) | Loại triển khai | Fold 1 (`Gộp <=168h`) | Fold 2 (`Gộp <=168h`) | Fold 3 (`Gộp <=168h`) | Ghi chú so sánh |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`cat_tpe_disagreement_grouped_mix`** | Đa checkpoint (`Val_Cal`) | **`19.840`** | **`18.788`** | `19.702` | Dẫn đầu toàn bảng ở Fold 1 & Fold 2 |
| **`xgb_tpe_two_checkpoint`** | Đa checkpoint (`Val_Cal`) | `20.038` | `19.056` | **`19.679`** | Dẫn đầu toàn bảng ở Fold 3 |
| **`xgb_tpe_disagreement_grouped_mix`** | Đa checkpoint (`Val_Cal`) | `20.191` | `18.885` | `19.720` | Sát nút nhóm dẫn đầu ở Fold 2 & Fold 3 |
| **`lgb_tpe_disagreement_grouped_mix`** | Đa checkpoint (`Val_Cal`) | `19.975` | `19.006` | `19.712` | Ổn định trong top 4 cả 3 fold |
| **`xgb_tpe_macro_hours`** | **1-checkpoint** | **`19.988`** | **`19.384`** | **`19.989`** | **Dẫn đầu nhóm 1-checkpoint ở cả 3/3 fold** |
| **`lgb_tpe_macro_hours`** | 1-checkpoint | `20.216` | `19.599` | `20.255` | Xếp thứ 2 nhóm 1-checkpoint |
| **`cat_tpe_macro_hours`** | 1-checkpoint | `20.241` | `19.669` | `20.727` | Xếp thứ 3 nhóm 1-checkpoint |
| `patchtst_tpe_three_checkpoint` | DL (tốt nhất F1) | `22.036` | `20.219` | `21.528` | Tốt nhất nhóm DL ở Fold 1 |
| `tft_tpe_three_checkpoint` | DL (tốt nhất F2) | `22.361` | `20.406` | `20.876` | Tốt nhất nhóm DL ở Fold 2 |
| `tft_tpe_two_checkpoint` | DL | `22.686` | `20.503` | `20.855` | Tốt nhất nhóm DL ở Fold 3 |
| `bilstm_tpe_disagreement_grouped_mix` | DL | `22.300` | `20.230` | `21.234` | Thấp hơn nhóm GBDT ~`1.4 - 2.5h` |
| `stgnn_tpe_three_checkpoint` | DL | `22.362` | `20.593` | `21.454` | Thấp hơn nhóm GBDT ~`1.8 - 2.5h` |

---

## 4. Nhật ký các Nhánh Thất bại, Bị dừng và Quy tắc Phân tầng Báo cáo

Theo hướng dẫn của giảng viên và `Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md`:
1. **Phân tách Nội dung chính (`30-50` trang) vs Phụ lục báo cáo:**
   - **Đưa vào Báo cáo chính (Chương 4, 5, 6, 7 & Slide):** `M7+ Safe Conformal`, `Đợt 24` (kết nối `Optuna TPE` `Đợt 22-23`), tóm lược đối chứng SOTA (`Đợt 15-16`), `1` đoạn tóm lược `Đợt 25` và `2-3` câu tóm lược `Đợt 26`.
   - **Đưa vào Phụ lục báo cáo (Phần cuối):** Toàn bộ bảng chi tiết `Đợt 07 - Đợt 23`, bảng chi tiết 3 fold x 7 mô hình của `Đợt 25` (`594` dòng Eval + bảng chẩn đoán fallback/CDF/Brier) và `Đợt 26` (`3,735` dòng Eval).
2. **Thí nghiệm bị dừng do kiểm soát rò rỉ dữ liệu (`Đợt 20 - 20_C3_OLS_Fit`):**
   - Trạng thái: **`BATCH_SUSPENDED`** (`35/51` notebook CPU đã gửi `submitted`, `16` lượt chưa gửi chuyển `suspended`).
   - Lý do: Phát hiện rủi ro rò rỉ dữ liệu do dùng dự báo trong mẫu trên tập `Fit` làm đầu vào huấn luyện tầng trộn OLS.
   - Quy định xử lý: **Tuyệt đối loại khỏi mọi bảng xếp hạng hiệu năng** của Báo cáo chính và Slide; chỉ ghi nhận tại Phụ lục (mục Nhật ký thất bại / kiểm soát rò rỉ).
3. **Thí nghiệm dừng tối ưu có chủ đích (`Đợt 23 - Random Forest Optuna TPE`):**
   - Dừng tại `2/30` trials ở Fold 2 (`Val_ES = 17.804323h`) và Fold 3 (`Val_ES = 17.009519h`), hủy 2 phiên nối tiếp `v2` và không chạy `Eval` để tập trung toàn bộ tài nguyên cho 7 mô hình Baseline tại `Đợt 24`.
4. **Các hướng thử nghiệm được chứng minh kém hiệu quả nhất quán trên cả `7` mô hình (`Đợt 25-26` sau RTMA `q1..q4`):**
   - Phần dư vật lý `physical` (`25.078 - 29.739h`, tỷ lệ fallback ~`24-25%`).
   - Phân tầng thứ tự `ordinal` (`20.704 - 24.631h`, tỷ lệ cắt thứ tự CDF `6.58% - 38.15%`).
   - Hiệu chỉnh trung vị phần dư trên `Val_Cal` (`cal_global_*`, `cal_by_pred_*`), `soft_gate 24h`, trọng số nghịch căn theo ETA (`weighted`).
   - Hồi quy tuyến tính OLS bình phương tự do trên `Val_Cal` (`ols_full`: bùng nổ lên `100.851 - 152.607h` do ảnh hưởng đuôi `> 168h`).
