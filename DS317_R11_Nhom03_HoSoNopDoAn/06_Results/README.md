# 06 - Kết Quả Thực Nghiệm & Bảng Số Liệu Đo Lường (`06_Results/`)

Thư mục này là kho dữ liệu thực nghiệm trung tâm của toàn bộ hồ sơ nộp đồ án **DS317 - Khai phá dữ liệu trong doanh nghiệp** của **Nhóm 03 (Lớp DS317.R11)**. Mọi bảng số liệu đánh giá, độ đo lỗi, kết quả kiểm định thống kê và biểu đồ phân tích chính thức đều được đồng bộ và lưu trữ tại đây.

---

## 1. Cấu Trúc 4 Phân Hệ Kết Quả Thực Nghiệm

```text
06_Results/
├── Baseline_Ridge/        <- 1 bảng CSV đo lỗi của mô hình cơ sở Baseline Ridge
├── Engine_v2_1_3Seeds/    <- 852 tệp (372.92 MB): 09_Modules, 10_Combined_Enrichment, 11_Phan_Tich_Bo_Sung_3Seeds (shap_3m/, wilcoxon 35 cặp x 9 lượt, bt5_clustering/, PSI/JSD, DAMA theo quý + fig7, AccTEMPO + fig8, ổn định 9 lượt, 4 tầng Fold 3, charts 300 DPI, ROI Excel), error cases, parity & inventory
├── DAMA_26_Dac_Trung/     <- 29 tệp (0.59 MB) số liệu & biểu đồ kiểm toán 6 chiều chất lượng dữ liệu DAMA
├── BTVN_TongHop/          <- 100 tệp (2.41 MB) bảng biểu, biểu đồ kiểm kê dữ liệu 3 phiên bản & BTVN
├── Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/ <- 6 tệp (.csv, .json) kết quả tái lập & tinh chỉnh Optuna 9 mô hình bài báo nền tảng trên Q1
├── experiment_log.csv     <- Nhật ký thực nghiệm tổng hợp 303 dòng (chuẩn 3-seed)
└── README.md
```

---

## 2. Bảng Thống Kê Chi Tiết Các Tệp Kết Quả

| Phân hệ kết quả | Số lượng tệp | Định dạng | Nội dung chính và Vai trò trong Báo cáo |
| :--- | :---: | :---: | :--- |
| **`Baseline_Ridge/`** | 1 tệp | CSV | `benchmark_results_raw_complete_case.csv`: Mốc đối chuẩn tối thiểu trên tập dữ liệu thô (`Dummy_Median_RawCC`: $MAE = 152.09h$, $RMSE = 288.99h$; `Ridge_Alpha1_RawCC`: $MAE = 175.34h$, $RMSE = 280.74h$, $N_{\text{test}} = 44,348,487$). Trích dẫn tại **Mục 5.1 Báo cáo**. |
| **`Engine_v2_1_3Seeds/`** | **852 tệp (372.92 MB)** | CSV / MD / TXT / PNG / PDF / XLSX | **Trọng tâm của đồ án (Engine v2.1 - 3 Seeds `42, 100, 999`):** Gồm `09_Modules/` (`00_Baseline` + `M1`..`M8`), `10_Combined_Enrichment/` (`Lam_Giau_3Seeds` + `Ket_Hop_Module_3Seeds` `C0..C3`), `11_Phan_Tich_Bo_Sung_3Seeds/` (`shap_3m/` 24 lượt trên ~3.48M dòng, `wilcoxon_full_35variants_9runs_6horizons.csv` 21,924 dòng & `wilcoxon_summary_9runs_35variants.csv` 2,436 nhóm, `bt5_clustering/`, PSI/JSD, DAMA theo quý + `fig7`, AccTEMPO `V0..V3` + `fig8`, M5 3-seed, ổn định 9 lượt, 4 tầng Fold 3, biểu đồ `charts/`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx`), kèm `error_analysis_case_studies_3seeds_fold3.csv` (20 chuyến), `parameters_summary_3seeds.csv`, `parity_audit_cpu_vs_gpu_3seeds.csv` (2,268 lượt, `49/49` notebook) và `pull_inventory_49_notebooks.md`. Đối chiếu với [`Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`](../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md). |
| **`experiment_log.csv`** | **1 tệp (303 dòng)** | CSV | Nhật ký thực nghiệm tổng hợp chuẩn hóa (từ `Baseline_Ridge` đến `M1..M8`, `Lam_Giau_3Seeds`, `C0..C3`), dùng làm nguồn trực tiếp cho Tab 4 Demo Streamlit. |
| **`DAMA_26_Dac_Trung/`** | **29 tệp (0.59 MB)** | CSV / PNG | Bảng tổng hợp điểm 6 chiều DAMA (`DAMA/dama_comparison_raw_vs_prep27.csv`), từ điển 27 thuộc tính (`DICTIONARY/`), tương quan Pearson $r = +0.35068$ full & Spearman $\rho = +0.62287$ mẫu (`CORRELATION/`), kiểm định ràng buộc (`VALIDATION/`) và 6 biểu đồ (`CHARTS/`). Trích dẫn tại **Chương 3 Báo cáo** và tích hợp trên Web Demo. |
| **`BTVN_TongHop/`** | **100 tệp (2.41 MB)** | CSV / PNG / JSON / MD | Toàn bộ bảng đối chuẩn 3 phiên bản dữ liệu (`RAW18`, `Base22`, `Prep27`), 24 biểu đồ PNG trực quan hóa, JSON metadata và báo cáo `DAMA/README.md`, `REPORTS/Muc_6_5_6_6.md`. Trích dẫn tại **BTVN BT1-BT5 và Phụ lục Báo cáo**. |
| **`Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`** | **6 tệp (13.83 KB)** | CSV / JSON | Kết quả tái lập & tinh chỉnh Optuna (`25` trials/mô hình) 9 mô hình SOTA từ bài báo nền tảng trên Q1 (`tuankietquach/run-kichbang`): `optuna_sota_summary.csv`, `best_hyperparams_sota_q1.json`, `checkpoint_reports.json`, `experiment_manifest.json`, `all_missing_fit_features.json`, `sota_q1_GRU_trials.csv`. Đối chiếu tại [`Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1.md`](../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1.md). |
| **TỔNG CỘNG** | **989 tệp (376.05 MB)** | - | **Chưa tính `06_Results/README.md` và `.gitkeep` (toàn thư mục: 991 tệp / 376.06 MB); 100% dưới ngưỡng 95 MB/file cho GitHub** |

---

## 3. Bản Đồ Tra Cứu Số Liệu Cốt Lõi (Chuẩn 3 Seeds `Mean ± Std`)

Khi soạn thảo các mục phân tích trong Báo cáo Đồ án Cuối kỳ và Slide, các thành viên tra cứu trực tiếp theo bảng dưới đây:

- **Báo cáo tổng hợp đầy đủ 3-seed:** [`../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`](../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md).
- **Kỷ lục Kết hợp Đa Module sau RTMA `q1..q4` (`Engine_v2_1_3Seeds/10_Combined_Enrichment/Ket_Hop_Module_3Seeds/results/combined_3seed_mean_std.csv`):**
  - Toàn cục `All` tốt nhất (`C2_Plus_M4_M8`): **`XGBoost`** đạt `MAE_All = 106.5993 ± 3.3704h` (`R2_All = 0.0515`, `AsymCost = 171,715.71`); **`CatBoost`** đạt `106.6108 ± 3.4548h` (`R2_All = 0.0565`, `AsymCost = 170,835.25`).
  - Tầng điều phối cầu bến `LE_168h` tốt nhất (`C3_Full_Log1p`): **`XGBoost`** đạt `LE_168h MAE = 20.9445 ± 0.3513h` (`LE_168h R2 = 0.2211`, `MAE_All = 107.1672 ± 3.6584h`), **`CatBoost`** đạt `21.0378 ± 0.2950h` (`LE_168h R2 = 0.2264`), **`LightGBM`** đạt `21.1130 ± 0.2416h` (`LE_168h R2 = 0.2038`).
- **Module đơn lẻ `M5` (`M5_Chon_Loc_Dac_Trung/results/m5_v2_master_summary_mean_std.csv`):**
  - `ST1_mi16_log1p CatBoost` đạt `LE_168h MAE = 21.6887h` (`LE_168h R2 = 0.1777`); `T1_all20_log1p CatBoost` đạt `21.7168h` (`LE_168h R2 = 0.1755`); `T1_all20_log1p XGBoost` đạt `21.7481h` (`LE_168h R2 = 0.1680`).
- **Số liệu kiểm định Wilcoxon theo `trip_id` (Holm-Bonferroni):** Tra cứu sẵn tại `m1_v2_common_rows_3seed_summary_delta.csv`, `enrichment_vs_baseline_3seed_delta.csv`, `combined_vs_baseline_3seed_common_rows_delta.csv` và script [`DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py`](../03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py).
- **Mất mát bất đối xứng (`M6_Mat_Mat_Bat_Doi_Xung/results/m6_v2_master_summary_mean_std.csv`):** Tại `V3_a2.5` vs `V0c_a0.0`, `Underprediction_pct` của `CatBoost` giảm từ `49.91% -> 40.73%` (`All`) và `38.57% -> 27.91%` (`LE_168h`); của `LightGBM` giảm từ `49.59% -> 41.71%` (`All`) và `38.23% -> 28.84%` (`LE_168h`).
- **Độ phủ Conformal Prediction (`M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_master_summary_mean_std.csv`):** `M7_Adaptive` trên 7 mô hình đạt `PICP_90` toàn cục `90.90% - 91.57%`, tầng `LE_168h` đạt `92.97% - 93.67%`, đồng thời thu hẹp `MPIW` từ `1,028.84h - 1,041.58h` xuống `948.37h - 956.26h`.

---

## 4. Quy Chuẩn Đồng Bộ và Bảo Toàn Tính Toàn Vẹn

Thư mục này được đồng bộ tự động từ [`05_Output_Cac_Notebook/`](../../05_Output_Cac_Notebook/README.md) bằng lệnh:

```bash
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py
```
