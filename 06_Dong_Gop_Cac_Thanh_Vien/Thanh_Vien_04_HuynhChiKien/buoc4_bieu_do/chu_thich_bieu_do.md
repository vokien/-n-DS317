# CHÚ THÍCH BIỂU ĐỒ ENGINE V2.1 (3 SEEDS - BƯỚC 4)

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Thư mục sản phẩm:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/`
- **Script tái lập biểu đồ chuẩn 3-Seed:**
  - `generate_buoc4_charts.py`: gọi trực tiếp script chuẩn 3-Seed [`05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/generate_charts_and_roi_3seeds.py`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/generate_charts_and_roi_3seeds.py) (xuất PNG `300 DPI` + PDF đồng bộ vào cả `11_Phan_Tich_Bo_Sung_3Seeds/charts/` và `buoc4_bieu_do/`).

---

## 1. Danh mục Biểu đồ đã xuất và Đồng bộ (`PNG` + `PDF`)

| STT | Tệp hình ảnh | Nội dung chính | Nguồn dữ liệu chuẩn 3-Seed |
| :-: | :--- | :--- | :--- |
| 1 | `fig1_engine_v2_architecture.png` / `.pdf` | Sơ đồ kiến trúc Engine v2.1 (`SEEDS = [42, 100, 999]`, `80/10/10` tách theo `trip_id`, 49 notebook Kaggle, `M1-M8`, `C0-C3`, tích hợp Demo Streamlit). | [`05_Output_Cac_Notebook/README.md`](../../../05_Output_Cac_Notebook/README.md), [`generate_charts_and_roi_3seeds.py`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/generate_charts_and_roi_3seeds.py). |
| 2 | `fig2_b0_7models_stratified.png` / `.pdf` | So sánh `MAE (Mean ± Std)` qua 3 Seeds của 7 mô hình ở Baseline `B0` trên `All` (`100%`) và `LE_168h` (`79.05%`). | `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/00_Baseline/results/baseline_v2_master_summary_mean_std.csv`. |
| 3 | `fig3_delta_ablation_m1_m7.png` / `.pdf` | Biểu đồ $\Delta\text{MAE}$ (giờ, âm = tốt hơn) của các đại diện `M1-M8` + `C2_Plus_M4_M8` + `C3_Full_Log1p` trên `All` và `LE_168h` (trung bình 3 Seeds). | `baseline_v2_master_summary_mean_std.csv`, `m1..m8_v2_master_summary_mean_std.csv`, `enrichment_3seed_mean_std.csv`, `combined_3seed_mean_std.csv`. |
| 4 | `fig4_m6_m7_specialized_metrics.png` / `.pdf` | Chỉ số chuyên biệt `M6` (`AsymCost_w2_5` vs `Underprediction_pct` theo $\alpha \in [0.0, 2.5]$ cho `CatBoost`, `LightGBM`, `ST-GNN`) và `M7` (`M7_Global` vs `M7_Adaptive MPIW` & `LE_168h PICP` trên 7 mô hình). | `m6_v2_master_summary_mean_std.csv`, `m7_v2_master_summary_mean_std.csv`. |
| 5 | `fig5_residual_dist_3groups_b0_catboost.png` / `.pdf` | Phân phối phần dư có dấu ($\hat{y} - y$) tại Fold 3 (Seed 42): đối sánh `B0 CatBoost` vs `C3_Full_Log1p XGBoost` qua 3 tầng (`<= 24h`, `24-168h`, `> 168h`). | `00_Baseline/detailed_predictions/seed_42/` & `10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/Ket_Hop_Module_3Seeds/detailed_predictions/seed_42/`. |
| 6 | `fig6_mae_3groups_b0_catboost.png` / `.pdf` | So sánh `MAE` và `Within_3h (%)` qua 4 tầng (`H1 <= 24h`, `H2 24-72h`, `H3 72-168h`, `H4 > 168h`) tại Fold 3 (Seed 42) giữa `B0 CatBoost`, `B0 XGBoost`, `C3_Full_Log1p XGBoost`. | `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/time_group_4horizons_fold3_seed42.csv`. |
| 7 | `fig7_dama_quarterly_before_after_6dims.png` / `.pdf` | Biểu đồ kiểm toán DAMA 6 chiều trước (`RAW_18`) và sau tiền xử lý (`PREP_27`) theo 4 Quý (`Q1-Q4`). | `dama_quarterly_before_after_summary.csv`. |
| 9 | `fig9_m7_plus_3seeds_7models.png` / `.pdf` | So sánh `M7+ Conformal` (`E0_M7_Adaptive`, `E1_Norm_Mondrian`, `E3_CQR`, `E4_Asym_Norm`) trên cả 7 mô hình chuẩn 3 Seeds tại tầng `LE_168h` (`MPIW`, `Winkler Score`, `PICP %`). | `09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_summary_mean_std.csv`. |

---

## 2. Đối chiếu Số liệu 3-Seed Chính trên Các Hình

### Hình 2 (`fig2_b0_7models_stratified`): Baseline B0 (Mean ± Std qua 3 Seeds × 3 Folds)
- **`All` (`100%` Eval, TB `3,494,499` dòng/Fold):** `XGBoost` `109.1404 ± 3.1548h`, `CatBoost` `109.2108 ± 3.7896h`, `LightGBM` `109.2787 ± 3.4220h`, `Bi-LSTM` `110.2456 ± 3.6418h`, `ST-GNN` `110.3789 ± 3.0587h`, `PatchTST` `110.8157 ± 3.7863h`, `TFT` `110.8330 ± 3.7653h`.
- **`LE_168h` (`79.05%` Eval):** `XGBoost` `24.2287 ± 0.3602h`, `Bi-LSTM` `24.2674 ± 0.3701h`, `LightGBM` `24.3099 ± 0.2588h`, `TFT` `24.4106 ± 0.5648h`, `CatBoost` `24.4361 ± 0.2830h`, `PatchTST` `24.5884 ± 0.5270h`, `ST-GNN` `24.8272 ± 0.7269h`.

### Hình 3 (`fig3_delta_ablation_m1_m7`): Mức cải thiện MAE $\Delta\text{MAE}$ (3-Seed Mean)
- **`M1_b` (`Bi-LSTM` vs `B0` nội bộ):** `All = -0.6416h` (`109.6040 vs 110.2456h`), `LE_168h = -0.0100h` (`24.2575 vs 24.2674h`).
- **`M2_V4` (`Bi-LSTM` vs `V0` nội bộ):** `All = -0.4449h` (`109.8007 vs 110.2456h`), `LE_168h = +0.2087h`.
- **`M3_G1` (`CatBoost` vs `B0`):** `All = -2.9192h` (`106.2916 vs 109.2108h`), `LE_168h = -1.0051h` (`23.4310 vs 24.4361h`).
- **`M4_RTMA` (sau RTMA `q1..q4`, so với `B0`):** `CatBoost` dẫn đầu `MAE_All` (`109.3746 vs 109.2108h`, `+0.1638h`), `LightGBM` (`109.4342h`, `LE_168h = 24.1593h`), `XGBoost` (`109.4956h`, `LE_168h = 24.1169h`); `TFT` (`111.6732 vs 110.8330h`). *(Lưu ý: tệp ảnh biểu đồ `fig3` vẽ từ bản `09_.../10_...` trước khi vá RTMA `q1..q4`)*
- **`M5_ST1_log1p` (`CatBoost` vs `B0`):** `All = -0.2490h` (`108.9618 vs 109.2108h`), `LE_168h = -2.7474h` (`21.6887 vs 24.4361h`).
- **`M6_V3_a2.5` (`CatBoost` vs `V0c`):** Đánh đổi MAE đối xứng (`All = +2.6782h`, `LE_168h = +7.1109h`) để giảm `Underprediction_pct All` `49.91% -> 40.73%`.
- **`M8_C10` (`CatBoost` vs `EXP0`):** `All = -1.9206h` (`107.2588 vs 109.1794h`), `LE_168h = -0.8049h` (`23.6274 vs 24.4323h`).
- **`C2_Plus_M4_M8` (sau RTMA `q1..q4`, vs `B0`):** `XGBoost` đạt `MAE_All = 106.5993h` (`-2.5411h`, `LE_168h = 23.0304h`), `CatBoost` đạt **`106.6108h`** (`-2.6000h`, `LE_168h = 23.3972h`).
- **`C3_Full_Log1p` (`XGBoost` sau RTMA `q1..q4`, vs `B0`):** `All = -1.9732h` (`107.1672h`), `LE_168h = -3.2842h` (**`20.9445h`** — kỷ lục tầng tác nghiệp).

### Hình 4 & Hình 9: `M7_Adaptive` và `M7+ Conformal` trên 7 Mô hình (3-Seed)
- **Hình 4 (`M7_Global` vs `M7_Adaptive`):** `CatBoost` thu hẹp `1,028.84h -> 948.37h` (`-80.47h`, `LE_168h PICP = 93.49%`); `ST-GNN` thu hẹp `1,039.39h -> 952.36h` (`-87.03h`, `LE_168h PICP = 93.33%`).
- **Hình 9 (`M7+` 7 mô hình, tầng `LE_168h`):** `E4_Asym_Norm_0.030_0.070` thu hẹp `MPIW` còn **`306.81h - 310.55h`** (so với `924.81h - 932.02h` của `E0_M7_Adaptive`), giữ `PICP = 93.30% - 94.06%`.

### Hình 6 (`fig6_mae_3groups_b0_catboost`): Fold 3 Seed 42 (`C3_Full_Log1p XGBoost` vs `B0`)
- `H1_LE_24h` (`<= 24h`, `33.90%`): `B0 CatBoost 6.27h` / `B0 XGBoost 5.94h` -> `C3 XGBoost 3.94h` (`Within_3h: 58.80%`).
- `H2_24_72h` (`24-72h`, `27.54%`): `21.04h / 21.21h -> 18.60h`.
- `H3_72_168h` (`72-168h`, `18.83%`): `55.48h / 57.49h -> 54.37h`.
- `H4_GT_168h` (`> 168h`, `19.74%`): `432.13h / 435.15h -> 435.21h`.
