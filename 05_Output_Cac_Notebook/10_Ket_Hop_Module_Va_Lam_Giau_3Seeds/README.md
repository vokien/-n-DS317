# Kết Quả Thực Nghiệm Kết Hợp Module & Làm Giàu 3 Seeds (`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`)

Thư mục này lưu trữ toàn bộ kết quả chạy chính thức trên 3 hạt giống (`SEEDS = [42, 100, 999]`) từ 2 notebook trong [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md).

## Cấu Trúc Thư Mục Con

1. **`Lam_Giau_3Seeds/`** (từ `ds317-chung-minh-lam-giau-3seeds.ipynb`):
   - So sánh giữa không làm giàu (`EXP0_BASELINE`) và làm giàu đặc trưng M8 (`EXP1_TH2a_C8`, `EXP2_TH2b_C10`, `EXP3_TH2_Full`, `EXP4_CleanTrain`).
   - `results/`: gồm các bảng tổng hợp 3-seed ở cấp gốc (`enrichment_all_seeds_summary.csv`, `enrichment_3seed_mean_std.csv`, `enrichment_3seed_horizons_mean_std.csv`, `enrichment_trip_wilcoxon_by_fold_seed.csv`, `enrichment_vs_baseline_3seed_delta.csv`, ...) và chi tiết từng seed (`seed_42/`, `seed_100/`, `seed_999/`).
   - `execution_flags/`: các tệp `.flag` xác nhận hoàn tất theo từng seed (được `.gitignore` bỏ qua).
   - `enrichment_3seeds_results.zip`: gói nén kết quả gốc tải từ Kaggle (được `.gitignore` bỏ qua).

2. **`Ket_Hop_Module_3Seeds/`** (từ `ds317-ket-hop-cac-module-3seeds.ipynb`):
   - Kết hợp tích lũy các module (`C0_Baseline`, `C1_M1_M2_M3_M7`, `C2_Plus_M4_M8`, `C3_Full_Log1p`).
   - `results/`: gồm các bảng tổng hợp 3-seed ở cấp gốc (`combined_3seed_mean_std.csv`, `combined_3seed_horizons_mean_std.csv`, `combined_3seed_common_rows_comparison_mean_std.csv`, `combined_3seed_m7_clusters_mean_std.csv`, `combined_vs_baseline_3seed_common_rows_delta.csv`, ...) và chi tiết từng seed (`seed_42/`, `seed_100/`, `seed_999/`).
   - `execution_flags/`: các tệp `.flag` xác nhận hoàn tất theo từng seed (được `.gitignore` bỏ qua).
   - `combined_modules_3seeds_results.zip`: gói nén kết quả gốc tải từ Kaggle (được `.gitignore` bỏ qua).
