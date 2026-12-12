# Kho Lưu Trữ Output Tập Trung Các Notebook (`05_Output_Cac_Notebook/`)

Thư mục này tập trung toàn bộ kết quả đầu ra từ các notebook trong [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/) để nhóm quản lý tập trung, đối chiếu số liệu báo cáo và đồng bộ sang [`DS317_R11_Nhom03_HoSoNopDoAn/`](../DS317_R11_Nhom03_HoSoNopDoAn/README.md) bằng script [`dong_bo_ho_so_nop.py`](dong_bo_ho_so_nop.py).

---

## 1. Nguyên Tắc Chuẩn Hóa Phân Loại "Số Liệu" và "Tham Số"

Để đảm bảo tính khoa học, khả năng tái lập thực nghiệm và sự minh bạch trong toàn bộ đồ án, các file đầu ra được phân định rành mạch thành 5 nhóm chuẩn hóa:

1. **Số Liệu Kết Quả Thực Nghiệm (`results/`):**
   - Chứa các bảng số liệu đo lường chất lượng dữ liệu, đánh giá mô hình, độ lỗi thực nghiệm, kiểm định giả thuyết (`*_summary.csv`, `*_folds.csv`, `*_horizons.csv`, `*_comparison.csv`).
   - Được định dạng dạng bảng chữ nhật, chuẩn UTF-8, sẵn sàng cho việc phân tích và vẽ biểu đồ.

2. **Tham Số & Cấu Hình Mô Hình (`parameters/`):**
   - Chứa toàn bộ siêu tham số (hyperparameters), danh sách đặc trưng đầu vào (`feature_cols`), chế độ nhãn mục tiêu (`target_mode`), hệ số mất mát bất đối xứng (`asym_alpha`), khoảng tin cậy conformal (`conformal_q90`), giá trị trung vị điền khuyết (`fit_medians`), và tham số chuẩn hóa (`scaler_mean`, `scaler_std`).
   - Định dạng chi tiết qua các file `*_meta.json` tương ứng cho từng biến thể, từng mô hình, từng fold, `*_Fold_3_preprocessors.joblib` và bảng tra cứu tập trung [`parameters_summary_3seeds.csv`](parameters_summary_3seeds.csv).

3. **Trọng Số Mô Hình Huấn Luyện (`saved_models/`):**
   - Chứa các file nhị phân lưu trữ trạng thái trọng số mô hình đã huấn luyện: PyTorch state dict (`.pt`), CatBoost model (`.cbm`), LightGBM/XGBoost (`.txt`, `.json`), scikit-learn Ridge/Scaler (`.joblib`).

4. **Dự Đoán Chi Tiết Cấp Hành Trình (`detailed_predictions/`):**
   - Chứa các bảng dự đoán chi tiết từng dòng dữ liệu và từng chuyến đi (`.parquet`) phục vụ kiểm toán sâu sai số theo khoảng cách và thời gian (được `.gitignore` chặn khỏi GitHub).

5. **Nhật Ký Xuất Model (`manifests/`):**
   - Chứa `export_manifest.json` từ các notebook xuất model 3-seed trên Kaggle ([`keo_artifacts_kaggle_3seeds.py`](keo_artifacts_kaggle_3seeds.py)).

---

## 2. Bảng Ánh Xạ Thư Mục Đích Theo Từng Notebook

| STT | Thư mục trong `05_Output_Cac_Notebook/` | Notebook nguồn tương ứng | Hiện trạng & Phân loại cấu trúc chuẩn hóa |
| :-: | :--- | :--- | :--- |
| 1 | [`01_DS317_01_Pipeline_Tien_Xu_Ly/`](01_DS317_01_Pipeline_Tien_Xu_Ly/README.md) | [`DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb) | Phân tầng theo 3 phiên bản dữ liệu `01_ban_tho_18_thuoc_tinh/`, `02_ban_nen_tang_22_thuoc_tinh/`, `03_ban_tien_xu_ly_27_thuoc_tinh/` (`q1..q4.parquet` bị `.gitignore` quản lý) và `artifacts/` (metadata cấu hình pipeline). |
| 2 | [`02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/`](02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/README.md) | [`DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb) | **29 files (0.59 MB)** kết quả EDA & kiểm toán DAMA: <br>- **Số liệu**: `DAMA/` (5 csv), `DICTIONARY/` (7 csv), `EDA/` (2 csv), `CORRELATION/` (2 csv), `VALIDATION/` (4 csv), `COMMON/` (1 csv). <br>- **Biểu đồ**: `CHARTS/` (6 png). <br>- **Cấu hình**: `run_manifest.json`, `README_results.txt`. |
| 3 | [`03_DS317_03_Kiem_Chung_Dac_Trung/`](03_DS317_03_Kiem_Chung_Dac_Trung/README.md) | [`DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb) | Khung thư mục phân tầng kiểm chứng `AUDIT/`, `COMMON/`, `RAW2/`, `TASK03/`. |
| 4 | [`04_DS317_04_Baseline_Ridge/`](04_DS317_04_Baseline_Ridge/README.md) | [`DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb) | **5 files chuẩn hóa**: <br>- `results/`: `benchmark_results_raw_complete_case.csv` (số liệu thực nghiệm) <br>- `parameters/`: `raw_baseline_metadata.json`, `scaler_readable.csv` (tham số cấu hình) <br>- `saved_models/`: `ridge_raw_cc_model.joblib`, `scaler_raw_cc.joblib` (trọng số mô hình). |
| 5 | [`05_DS317_05_Thoi_Tiet_RTMA_2025/`](05_DS317_05_Thoi_Tiet_RTMA_2025/README.md) | [`DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb) | Khung lưu trữ báo cáo kiểm tra ghép nối không gian/thời gian RTMA, schema đặc trưng và thống kê (`weather_rtma_2025_sidecar/` bị `.gitignore` quản lý). |
| 6 | [`06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/`](06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/README.md) | [`DS317_Tong_Hop_Xuat_So_Lieu_BTVN.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/DS317_Tong_Hop_Xuat_So_Lieu_BTVN.ipynb) | **108 files (2.41 MB)** kiểm kê dữ liệu đầy đủ (`BENCHMARK_3_VERSIONS/`, `DAMA/`, `RAW18_SPLIT/`, `RAW_PRE_SPLIT/`, `TASK03_NO_DEST/`, `TASK03_WITH_DEST/`, `IMPUTE_BENCHMARK/`, `Hinh_Anh_Bieu_Do/`, `REPORTS/Muc_6_5_6_6.md`). |
| 7 | [`09_Notebook_Tach_Le_Tung_Module/`](09_Notebook_Tach_Le_Tung_Module/README.md) | Các notebook trong [`03_Notebook_Tach_Le_Tung_Module/`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/) | **2,585 files (448.78 MB)** theo từng module độc lập (`00_Baseline/` đến `M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/`, chuẩn **3 seeds `42, 100, 999`**): `results/`, `parameters/` (`*_meta.json`, `*_Fold_3_preprocessors.joblib`), trọng số `saved_models/` (Fold 3 Seed 42), `detailed_predictions/` (`.parquet`) và `manifests/`. |
| 8 | [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) | Các notebook trong [`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/) | **438 files (318.79 MB)** chạy **3 seeds (`42, 100, 999`)**: `Lam_Giau_3Seeds/` (`EXP0..EXP4`) và `Ket_Hop_Module_3Seeds/` (`C0..C3` gồm `results/`, `parameters/`, `saved_models/`, `detailed_predictions/`, `manifests/`). |
| 9 | `11_Phan_Tich_Bo_Sung_3Seeds/` | [`chay_phan_tich_bo_sung_3seeds.py`](chay_phan_tich_bo_sung_3seeds.py) & [`06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/README.md) | **241 files (264.68 MB)** phân tích bổ sung 3-seed: `shap_3m/`, `wilcoxon_full_35variants_9runs_6horizons.csv`, `bt5_clustering/`, `benchmark_5horizons/`, `drift_monitoring_psi_jsd_3seeds.csv`, `acctempo_*.csv`, `wape_mase_*.csv`, `charts/` (`300 DPI`) và `Maritime_Logistics_ROI_Model_3Seeds.xlsx`. |
| 10 | [`12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](12_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md) | [`07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb`](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/run-kichbang.ipynb) | **9 files (0.44 MB)** kết quả tái lập & tinh chỉnh Optuna (`25` trials/mô hình) 9 mô hình SOTA từ bài báo nền tảng trên Q1 (`optuna_sota_summary.csv`, `best_hyperparams_sota_q1.json`, `checkpoint_reports.json`, `experiment_manifest.json`, `optuna_sota_q1.db`, `sota_q1_GRU_trials.csv`, `split_trips.csv`, `run-kichbang.log`). |

> **Lưu ý lưu trữ gốc `05_Output_Cac_Notebook/`:** Tổng cộng **3,440 file (1,047.29 MB)** trong 10 thư mục con (cộng thêm các tệp tổng hợp ở gốc: [`keo_artifacts_kaggle_3seeds.py`](keo_artifacts_kaggle_3seeds.py), [`chay_phan_tich_bo_sung_3seeds.py`](chay_phan_tich_bo_sung_3seeds.py), [`parameters_summary_3seeds.csv`](parameters_summary_3seeds.csv) 2,268 dòng, [`parity_audit_cpu_vs_gpu_3seeds.csv`](parity_audit_cpu_vs_gpu_3seeds.csv) 2,268 dòng, [`experiment_log.csv`](experiment_log.csv) 303 dòng, [`error_analysis_case_studies_3seeds_fold3.csv`](error_analysis_case_studies_3seeds_fold3.csv) 20 dòng và [`pull_inventory_49_notebooks.md`](pull_inventory_49_notebooks.md) đủ `49/49` notebook).

---

## 3. Quy Tắc Git & Dung Lượng File Lớn (> 100 MB)

- File cấu hình [`.gitignore`](../.gitignore) ở gốc kho lưu trữ tự động chặn các file nặng của Kaggle (`q1..q4.parquet`, `detailed_predictions/**/*.parquet`, `detailed_predictions/*.csv.gz`, `ata_catalog*.parquet`, `q1_mmsi_medians.parquet`, `raw_sample.parquet`, `*_3seeds*.zip`).
- Toàn bộ các bảng số liệu đo lường `.csv`, cấu hình tham số `.json` (`*_meta.json`, `parameters_summary_3seeds.csv`), biểu đồ `.png`, báo cáo `.md`/`.txt` và trọng số nhẹ (`< 95 MB`) đều được phép commit an toàn lên GitHub.
- Trước khi thực hiện `git push`, hãy chạy lệnh `python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run` để kiểm soát dung lượng và tính toàn vẹn của hồ sơ nộp.

---

## 4. Kiểm Kê & Đồng Bộ Sang Hồ Sơ Nộp Đồ Án

Script [`dong_bo_ho_so_nop.py`](dong_bo_ho_so_nop.py) tự động quét cây thư mục output, kiểm kê số lượng file và đồng bộ bộ kết quả chính thức **Engine v2.1 (3 seeds)** từ `09_`, `10_`, `11_` cùng `02_`, `04_`, `06_`, `12_` sang [`DS317_R11_Nhom03_HoSoNopDoAn/`](../DS317_R11_Nhom03_HoSoNopDoAn/) (hiện đồng bộ **3,411 file**, `0` file bị bỏ qua `> 95 MB`):
- **Tham số (`parameters/`), Manifest (`manifests/`) & Trọng số (`saved_models/`):** Tự động chuyển vào [`DS317_R11_Nhom03_HoSoNopDoAn/05_Model/`](../DS317_R11_Nhom03_HoSoNopDoAn/05_Model/).
- **Số liệu đo lường thực nghiệm (`results/`):** Tự động chuyển vào [`DS317_R11_Nhom03_HoSoNopDoAn/06_Results/`](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/).

### Hướng Dẫn Sử Dụng:

```bash
# 1. Kiểm kê số lượng file và xem trước danh sách đồng bộ (không ghi đè file)
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run

# 2. Thực hiện đồng bộ thực tế toàn bộ file số liệu và tham số nhẹ (< 95 MB)
python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py
```
