# Nhật Ký Thực Nghiệm Tổng Hợp - Nhóm 03 (DS317.R11)

- **Người tổng hợp:** Đỗ Văn Lộc (MSSV: `24520977` - TV02, Thư ký nhóm)
- **Hệ quy chiếu chuẩn:** Engine v2.1 (`3 Seeds = [42, 100, 999] x 3 Folds = 9` lượt/biến thể), sử dụng dấu `-` ASCII chuẩn.

---

## 1. Tiến trình các Giai đoạn Thực nghiệm

| Giai đoạn | Mục tiêu kỹ thuật | Quy mô dữ liệu & Giao thức | Sản phẩm / Tệp đối chứng | Kết quả nổi bật |
| :--- | :--- | :--- | :--- | :--- |
| **GĐ1 - Kiểm toán & Làm sạch Dữ liệu** | Thu thập NOAA AIS 2025 + RTMA 2025; kiểm toán 6 chiều DAMA-DMBOK | `320.78M` pre-split -> `208.62M RAW_18` -> `96.99M PREP_27` (`102,050` chuyến, `11,632` tàu) | `dama_comparison_raw_vs_prep27.csv`, `dama_quarterly_before_after_summary.csv` | Consistency: `51.14% -> 99.99%`; Validity: `49.66% -> 97.39%`; Uniqueness: `100.00%` |
| **GĐ2 - Kiểm chứng Chống Rò rỉ (`AccTEMPO`)** | Chứng minh tính sạch của chia tập Out-of-Time `80/10/10` | `4` phiên bản kiểm thử (`V0..V3`) theo giao thức AccTEMPO | `acctempo_diagnostic_summary.csv` | `V3_Leak_Control` đạt `S_perf = 0.9891` nhưng `S_san = 0.3923` (bắt được rò rỉ); `V1_Prep27_Clean` đạt `S_san = 0.7702` |
| **GĐ3 - Baseline & Ablation 8 Module (`M1..M8`)** | Đánh giá độc lập từng module trên `7` mô hình (3 GBDT + 4 DL) x `3` seeds | Expanding Window 3 Folds (`Q1->Q2`, `Q1-Q2->Q3`, `Q1-Q3->Q4`), `49` notebook Kaggle | `06_Results/experiment_log.csv` (`303` dòng), `stability_9runs_fold_seed_3seeds.csv` | Cô lập rõ tác động từng module `M1..M8`; `M5 log1p` cải thiện mạnh tầm ngắn-trung hạn |
| **GĐ4 - Kết hợp Module (`C0..C3`) & Benchmark 5 Khoảng rời** | Đánh giá kết hợp nhiều module theo 5 khoảng rời (`[0,24]h`, `(24,48]h`, `(48,72]h`, `(72,168]h`, `>168h`) | `21,672` lượt chạy cá thể, `2,408` dòng summary, `6,615` cặp Wilcoxon Holm | `benchmark_5horizons_mean_std.csv`, `benchmark_5horizons_wilcoxon_holm.csv` | **`C3_Full_Log1p - XGBoost`** đạt `LE_168h MAE = 20.9209 +/- 0.3899h` (`20.8892h` ở tổng hợp module), `R2 = 0.2232`, `H1 = 4.29h` (`Within_3h = 56.25%`) |
| **GĐ5 - Hiệu chuẩn Bất định `M7+ Safe Conformal`** | Thu hẹp khoảng tin cậy `MPIW_90` và tối ưu chi phí vận hành cảng | `7` biến thể `M7+` x `7` mô hình x `12` phân tầng, `735` cặp kiểm định Holm | `06_Results/experiment_log.csv` (+`49` dòng = `352`), `m7_plus_summary_12strata.csv` | **`E4_Asym_Norm_0.030_0.070`** (`XGBoost`) tại `H1_LT_24h` giảm `MPIW` `94.83%` (`540.45h -> 27.94h`), `PICP = 91.30%`, `663/735` cặp `9/9` Holm `p < 0.05` |
| **GĐ6 - Giám sát Trôi dữ liệu (`PSI/JSD`) & ROI Cảng biển** | Đo lường độ trôi phân phối Q1-Q4 và quy đổi giá trị kinh tế USD | Toàn tập `97.00M` dòng Q1-Q4; đơn giá ILWU `56.85 USD/h/người`, lưu tàu `15,800 - 90,500 USD/ngày` | `drift_monitoring_psi_jsd_3seeds.csv`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx` | Mọi đặc trưng `Q1_Q3` vs `Q4` đều `Stable` (`PSI <= 0.0115`); Base ROI (`2,400` lượt/năm) đạt `Gross = 2,689,154.95 USD/năm`, `Net = 2,539,154.95 USD/năm`, `ROI = 1,692.77%`, hoàn vốn `0.67` tháng |
| **GĐ7 - Tích hợp Web Demo (`app.py`)** | Đưa trọng số thật Fold 3 Seed 42 và mẫu bút danh hóa lên giao diện điều phối | `demo_sample_3000.parquet` (`3,000` dòng, `600` dòng/khung giờ, `Trip_Hash_ID`) + `AppTest` | `Thanh_Vien_02_DoVanLoc/app.py`, `Demo_User_Flow.drawio`, `Dac_Ta_Use_Case_Web_Demo.docx` | `AppTest` `0` exception ở cả chế độ thường và `tech_mode`, chạy trọng số thật `C3_Full_Log1p - XGBoost` + `M7+ calibrator` |

---

## 2. Kết quả Benchmark Chính thức Theo 5 Khoảng Rời (`C3_Full_Log1p - XGBoost` vs `B0`)

*Nguồn đối chứng trực tiếp:* `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_mean_std.csv`.

| Phân tầng / Khoảng rời | Tỷ trọng Eval | `B0` tốt nhất (MAE / WAPE) | `C3_Full_Log1p - XGBoost` (MAE +/- Std) | `WAPE (%)` (`C3 XGBoost`) | `Within_3h (%)` (`C3 XGBoost`) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **`H1_LE_24h` (`[0, 24]`h)** | `33.57%` | `PatchTST`: `5.9706h` / `59.87%` | `4.2937 +/- 0.1249h` *(TFT: `4.0604h`)* | `43.06%` | `56.25%` |
| **`H2a_24_48h` (`(24, 48]`h)** | `17.36%` | `TFT`: `16.9027h` / `48.27%` | **`14.2145 +/- 0.3484h`** | `40.59%` | `13.72%` |
| **`H2b_48_72h` (`(48, 72]`h)** | `10.64%` | `Bi-LSTM`: `29.6070h` / `50.22%` | **`25.8693 +/- 0.4496h`** | `43.88%` | `7.75%` |
| **`H3_72_168h` (`(72, 168]`h)** | `17.49%` | `CatBoost`: `61.4839h` / `56.12%` | `56.5203 +/- 0.5789h` *(CatBoost: `56.5078h`)* | `51.59%` | `3.63%` |
| **`LE_168h` (`<= 168`h)** | `79.06%` | `Bi-LSTM`: `24.2674h` / `55.03%` | **`20.9209 +/- 0.3899h`** | `47.45%` | `28.76%` |
| **`H4_GT_168h` (`> 168`h)** | `20.94%` | `LightGBM`: `429.6579h` / `79.52%` | `431.2155 +/- 9.4537h` *(C2 ST-GNN: `419.1441h`)* | `79.83%` | `0.44%` |
| **`All` (Toàn cục)** | `100.00%` | `LightGBM`: `109.2057h` / `73.71%` | `106.8709 +/- 3.7747h` *(C2 CatBoost: `106.1229h`)* | `72.17%` | `22.84%` |
