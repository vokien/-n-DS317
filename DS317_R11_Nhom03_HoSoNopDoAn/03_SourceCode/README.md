# Mã Nguồn Chính Thức & Hướng Dẫn Tái Lập Môi Trường (`03_SourceCode/`)

Thư mục này chứa cấu hình môi trường thực thi (`requirements.txt`, `environment.yml`), ứng dụng Demo (`demo_app/`, `33` tệp gồm `8` tệp `.py`), **87 notebook sạch** trong `notebooks/` (đồng bộ từ 6 phân hệ cốt lõi `01_`..`07_`; tổng kho nguồn [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/) hiện có **1,103 tệp**, gồm **98 notebook `.ipynb`** và **55 script `.py`** trải rộng qua **26 thư mục con** từ `01_Pipeline_Tien_Xu_Ly_Va_BTVN/` đến `27_CatBoost_Quantile_Demo_Export/`), script kiểm định ý nghĩa thống kê, công cụ đồng bộ mã nguồn sạch và hướng dẫn chạy lại toàn bộ pipeline thực nghiệm của **Nhóm 03 (DS317.R11)**.

---

## 1. Thiết Lập Môi Trường

### Cách 1: Dùng `pip` + `requirements.txt` (Khuyến nghị trên Python 3.10 - 3.12)
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

pip install --upgrade pip
pip install -r DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/requirements.txt
```

### Cách 2: Dùng `conda` + `environment.yml`
```bash
conda env create -f DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/environment.yml
conda activate ds317_maritime_env
```

*(Lưu ý: Nếu huấn luyện lại 4 mô hình Deep Learning `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`, cài đặt thêm `torch>=2.2.0` tương ứng phiên bản CUDA/CPU của máy hoặc chạy trực tiếp trên Kaggle GPU `Tesla T4 x2`.)*

---

## 2. Cấu Trúc & Trình Tự Chạy Pipeline Thực Nghiệm

Mã nguồn gốc được duy trì tập trung tại [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/) để tránh nhân bản trùng lặp trong quá trình phát triển:

1. **Giai đoạn 1 - Tiền xử lý, Kiểm kê DAMA & Baseline Ridge ([`01_Pipeline_Tien_Xu_Ly_Va_BTVN/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/)):**
   - `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`: Chuẩn hóa luồng thô 320.78M pre-split -> `208,622,888` dòng `RAW_18` sang `Base22` và `PREP_27` (`96,998,859` dòng).
   - `DS317_02_Kham_Pha_Kiem_Ke_Chat_Luong.ipynb`: Kiểm kê DAMA 6 chiều và thống kê phân tầng `RAW18` vs `Prep27`.
   - `DS317_03_Kiem_Chung_Lua_Chon_Dac_Trung.ipynb`: Kiểm chứng đa cộng tuyến Pearson & chọn lọc đặc trưng.
   - `DS317_04_Huan_Luyen_Mo_Hinh_Co_So_Baseline.ipynb`: Đối chứng tuyến tính `Dummy` & `Ridge` trên `RAW_CC`.
   - `DS317_05_Tich_Hop_Thoi_Tiet_RTMA_2025.ipynb`: Trích xuất sidecar thời tiết 16 cột (`weather_rtma_2025_sidecar`).
   - `DS317_Tong_Hop_Xuat_So_Lieu_BTVN.ipynb`: Tổng hợp số liệu kiểm kê phục vụ BTVN & báo cáo.
2. **Giai đoạn 2 - Thực nghiệm Ablation 9 Notebook Tách lẻ 3-Seed ([`03_Notebook_Tach_Le_Tung_Module/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/README.md)):**
   - `DS317_Thuc_Nghiem_00_Baseline_3Seeds.ipynb` và `DS317_Thuc_Nghiem_M1..M8_*_3Seeds.ipynb` chạy chuẩn Engine v2.1 (Zero-Leakage, `SEEDS = [42, 100, 999]`, `2,500` trips/quý) qua 3-Fold Expanding Window trên Kaggle GPU `Tesla T4`.
3. **Giai đoạn 3 - Kết hợp Đa Module & Chứng minh Làm giàu ([`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md)):**
   - `ds317-chung-minh-lam-giau-3seeds.ipynb` (`EXP0..EXP4`) và `ds317-ket-hop-cac-module-3seeds.ipynb` (`C0..C3`).
4. **Giai đoạn 4 - Bộ 49 Notebook Xuất Model 3-Seed ([`05_Notebook_Xuat_Model_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/05_Notebook_Xuat_Model_3Seeds/B%E1%BA%A3ng%20ph%C3%A2n%20c%C3%B4ng%2049%20notebook%20xu%E1%BA%A5t%20model%203%20seed.md)):**
   - Xuất đồng bộ tham số, trọng số Fold 3 và dự đoán chi tiết toàn bộ `49/49` notebook (`2,268` lượt đối chiếu).
5. **Giai đoạn 5 - Bộ 11 Notebook SHAP (~3.48M dòng) & Kiểm định Wilcoxon 35 cặp ([`06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/README.md)):**
   - `shap/` (`SHAP_00`..`SHAP_05`): chạy TreeSHAP trên toàn bộ `~3.48M` dòng Eval Fold 3 (`12` cấu hình × `2` mô hình `CatBoost` + `XGBoost` = `24` lượt).
   - `wilcoxon/` (`Wilcoxon_01`..`Wilcoxon_05`): chạy kiểm định Wilcoxon theo `trip_id` + cấp dòng kèm Holm-Bonferroni (`35` cặp × `7` mô hình × `9` lượt × `6` tầng = `21,924` dòng).
6. **Giai đoạn 6 - Tái lập & Tinh chỉnh Optuna bài báo nền tảng trên Q1 ([`07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md)):**
   - `run-kichbang.ipynb`: Tái lập và tinh chỉnh Optuna (`25` trials/mô hình) cho 9 mô hình SOTA từ bài báo nền tảng (`LightGBM`, `XGBoost`, `CatBoost`, `RandomForest`, `Stacked_Ensemble_GBDT`, `VATP_CNN_Attn_LSTM`, `BiLSTM_Attention`, `TCN`, `GRU`) trên Q1 (`2,500` trips, tách `70/15/15` theo `trip_id`).
7. **Giai đoạn 7 - Chuỗi Thực Nghiệm Mở Rộng C3, Tối Ưu Optuna & Xuất Model Demo (`08_Ensemble_C3/` đến `27_CatBoost_Quantile_Demo_Export/`):**
   - Bao gồm **20 thư mục con** mở rộng sau M7+ tại `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/` (**10 notebook `.ipynb`** và **53 script `.py`** điều phối/sinh kernel Kaggle), phục vụ thử nghiệm ensemble tuyến tính/OLS (`08_`, `19_`, `20_`), nâng cấp đặc trưng/lịch sử/cấu trúc/4 khoảng chân trời (`09_`..`18_`), tối ưu siêu tham số Optuna TPE đa fold (`21_`..`23_`), nâng cấp toàn diện 7 mô hình và 6 mô hình còn lại (`24_`..`26_C3_Remaining_6Models/`), và xuất trọng số CatBoost Quantile phục vụ ứng dụng Demo (`27_CatBoost_Quantile_Demo_Export/`).
8. **Giai đoạn 8 - Ứng dụng Demo (`demo_app/`) & Kiểm định Thống kê (`kiem_dinh_thong_ke_wilcoxon_dm.py`):**
   - `demo_app/app.py`: Dashboard Streamlit **4 tab** (`tab1_dispatch`, `tab2_pipeline`, `tab3_monitoring`, `tab4_eda_results`) hỗ trợ **11 cấu hình mô hình** trong `config.yaml` (gồm `10` mô hình 3-seed từ `05_Model/Engine_v2_1_3Seeds/` với mặc định `C3_Full_Log1p XGBoost` và tùy chọn `C3_Full_Log1p + CatBoost Quantile_Log` kèm 2 bộ calibrator `m7_plus_*_calibrator_seed42_fold3.joblib`, cùng `1` `Baseline Ridge` từ `05_Model/04_Baseline_Ridge/` và bản sao dự phòng cục bộ tại `demo_app/saved_models/`), tích hợp tra cứu `experiment_log.csv`, `acctempo_diagnostic_summary.csv`, `wape_mase_summary_3seeds.csv`, Wilcoxon `35` cặp và SHAP `~3.48M` dòng.
   - `kiem_dinh_thong_ke_wilcoxon_dm.py`: Kiểm định **Wilcoxon signed-rank test** và **Diebold-Mariano test** trên `detailed_predictions/`.

---

## 3. Chạy Kiểm Định Thống Kê (`kiem_dinh_thong_ke_wilcoxon_dm.py`)

```bash
# Chay thu nghiem tren du lieu demo (khi chua co file parquet trong detailed_predictions/)
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py --demo

# Tu dong nap file that tu 05_Output_Cac_Notebook/ khi da co detailed_predictions/
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/kiem_dinh_thong_ke_wilcoxon_dm.py \
  --pred-dir 05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/00_Baseline/detailed_predictions/seed_42 \
  --base-slug 00_baseline_b0 \
  --cand-slug combined_modules_c3_full_log1p \
  --output-csv DS317_R11_Nhom03_HoSoNopDoAn/06_Results/wilcoxon_dm_c3_vs_b0.csv
```

---

## 4. Đồng Bộ Mã Nguồn Sạch Khi Đóng Gói Nộp Đồ Án

Để giữ kho Git gọn nhẹ trong lúc phát triển và sao chép toàn bộ **98 notebook `.ipynb`** hiện có trong `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/` (`87` notebook của 6 phân hệ cốt lõi `01_`..`07_` đang lưu sẵn trong `03_SourceCode/notebooks/`, cộng thêm `DS317_5b_fixed_data_RTMA.ipynb` ở `01_` và `10` notebook từ `08_Ensemble_C3/`, `20_C3_OLS_Fit/`, `22_C3_Optuna_TPE/`, `23_C3_Optuna_TPE_Folds23/`) vào `03_SourceCode/notebooks/`, sử dụng [`dong_bo_ma_nguon.py`](dong_bo_ma_nguon.py):

```bash
# Xem truoc danh sach 98 notebook se sao chep (khong ghi file)
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py --dry-run

# Thuc hien sao chep ma nguon sach vao 03_SourceCode/notebooks/
python DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/dong_bo_ma_nguon.py
```
