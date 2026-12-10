# Phân Hệ SHAP Full-Eval (~3.48M dòng) & Ma Trận Wilcoxon Đầy Đủ 35 Cặp × 9 Lượt (Engine v2.1)

Thư mục này chứa toàn bộ mã nguồn sinh, gói trọng số SHAP Fold 3, `11` notebook Kaggle chạy song song và script gộp kết quả cục bộ cho hai hạng mục mở rộng chuẩn **Engine v2.1 (3-seed)**.

---

## 1. Cấu trúc thư mục

```text
06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/
├── build_shap_and_wilcoxon_notebooks.py   <- Sinh đồng bộ 11 notebook từ lõi Engine v2.1
├── merge_shap_and_wilcoxon_results.py     <- Gộp 6 gói SHAP & 5 shard Wilcoxon + Holm-Bonferroni
├── ds317_shap_weights_fold3.zip           <- Gói 60 tệp (12 cấu hình × CatBoost/XGBoost + joblib, 15.15 MB)
├── shap/                                  <- 6 notebook SHAP toàn ~3.48M dòng Eval Fold 3 (Q4)
│   ├── SHAP_00_GPU_XGBoost_All12_3M.ipynb
│   ├── SHAP_01_CPU_CatBoost_B0_M3_M4_3M.ipynb
│   ├── SHAP_02_CPU_CatBoost_M5_T1_ST2_3M.ipynb
│   ├── SHAP_03_CPU_CatBoost_M6_V2_V3_3M.ipynb
│   ├── SHAP_04_CPU_CatBoost_M8_C10_Clean_3M.ipynb
│   └── SHAP_05_CPU_CatBoost_C1_C2_C3_3M.ipynb
├── wilcoxon/                              <- 5 notebook CPU streaming qua Kaggle API
│   ├── Wilcoxon_01_CPU_M1_M2.ipynb
│   ├── Wilcoxon_02_CPU_M3_M4.ipynb
│   ├── Wilcoxon_03_CPU_M5.ipynb
│   ├── Wilcoxon_04_CPU_M6.ipynb
│   └── Wilcoxon_05_CPU_M7_M8_Combined.ipynb
└── README.md
```

---

## 2. Hướng dẫn chạy trên Kaggle (tận dụng song song 5 CPU + 1 GPU)

### Đợt 1 — Chạy đồng thời toàn bộ 6 notebook SHAP (5 CPU + 1 GPU)

1. Tạo một Kaggle Dataset mới tên `ds317-shap-weights-fold3` và tải lên duy nhất tệp `ds317_shap_weights_fold3.zip` (`15.15 MB`).
2. Gắn **3 Input Dataset** cho cả 6 notebook trong `shap/`:
   - `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng`
   - `kienvo134/dataset-noaa-rtma-2025`
   - `kienvo134/ds317-shap-weights-fold3`
3. Cấu hình Accelerator & bật **Save & Run All (Commit)** đồng loạt:
   - `SHAP_00_GPU_XGBoost_All12_3M.ipynb`: **GPU T4 / P100** (`XGBoost GPUTreeShap`, chạy cả 12 cấu hình).
   - `SHAP_01` .. `SHAP_05`: **None (CPU)** (`CatBoost`, chia 12 cấu hình thành 5 notebook chạy song song).
4. Đầu ra mỗi notebook: `shap_<NOTEBOOK_ID>_outputs.zip` chứa `shap_feature_ranking_*.csv`, `shap_stratified_horizons_*.csv`, `shap_additivity_check_*.csv`, `shap_summary_bar_*.png/.pdf` (100% ~3.48M dòng) và `shap_beeswarm_*.png/.pdf` (30,000 mẫu phân tầng `H1..H4`).

### Đợt 2 — Chạy đồng thời 5 notebook CPU Wilcoxon (`Wilcoxon_01..05`)

1. Cấu hình cho cả 5 notebook trong `wilcoxon/`:
   - **Accelerator:** `None (CPU)`
   - **Internet:** **On**
   - **Kaggle Secrets:** Gắn `KAGGLE_USERNAME` và `KAGGLE_KEY` (tài khoản `kienvo134` có quyền truy cập đủ 49/49 notebook export).
2. Bật **Save & Run All (Commit)** song song cả 5 notebook. Mỗi notebook giữ cache `00_Baseline/B0`, kéo tuần tự từng biến thể trong shard (tự hỗ trợ `RANGE-ZIP` cho `GPU05`/`GPU06` và các version của `help-kien`), tính `Trip_p_wilcoxon` và `Row_p_wilcoxon` trên cả 6 tầng (`All`, `LE_168h`, `H1..H4`), lưu checkpoint sau từng `(Seed, Fold)` và xóa ngay parquet tạm.
3. Tải 5 tệp `Wilcoxon_*_wilcoxon_raw.csv` về một thư mục (ví dụ `tmp_wilcoxon/`).

---

## 3. Gộp kết quả & hiệu chỉnh Holm-Bonferroni ở local

Sau khi tải các output từ Kaggle về (ví dụ đặt trong `tmp_shap/` và `tmp_wilcoxon/`), chạy:

```bash
python DS317_DoAn_Nhom03_TongHop/02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/merge_shap_and_wilcoxon_results.py --shap-dir tmp_shap --wilcoxon-dir tmp_wilcoxon
```

Kết quả được ghi vào `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/` gồm:
- `shap_3m/`: toàn bộ CSV/PNG/PDF + `shap_additivity_check_all12_2models.csv` + `shap_feature_ranking_all12_2models.csv` + `shap_stratified_horizons_all12_2models.csv`.
- `wilcoxon_full_35variants_9runs_6horizons.csv` & `wilcoxon_summary_9runs_35variants.csv` (đã hiệu chỉnh Holm-Bonferroni cho cả `Trip` và `Row`).
- **Bộ notebook phân tích 5 khoảng rời (`horizons_5bin/`) & tổng hợp Dataset (`DS317_Tong_Hop_Dataset_5_Khoang_Thoi_Gian_3Seeds.ipynb`):**
  - `horizons_5bin/Horizon5_01_CPU_B0_M1_M2.ipynb` .. `Horizon5_05_CPU_M7_M8_Combined.ipynb`: Stream dự đoán từ 49 notebook gốc qua HTTP Range-ZIP / Kaggle API để tính `17+` thước đo (bao gồm `WAPE`, `MASE`, `Winkler_90`, `Exp_Berth_Cost_USD`) và kiểm định Wilcoxon mức `Trip` + `Row` trên `8` tầng (`All`, `LE_168h`, `GT_168h`, `H1_LE_24h`, `H2a_24_48h`, `H2b_48_72h`, `H3_72_168h`, `H4_GT_168h`).
  - `DS317_Tong_Hop_Dataset_5_Khoang_Thoi_Gian_3Seeds.ipynb`: Hợp nhất 5 CPU Shards (`18,144` metric rows, `52,920` Wilcoxon rows) + M7+ 7 mô hình (`3,528` standard-horizon metric rows, `6,615` Wilcoxon rows) thành Dataset 1 **`kienvo134/ds317-5horizons-benchmark-3seeds`** (`21,672` run rows, `2,408` summary rows, `6,615` Holm rows + `m7_plus_*_12strata`).
