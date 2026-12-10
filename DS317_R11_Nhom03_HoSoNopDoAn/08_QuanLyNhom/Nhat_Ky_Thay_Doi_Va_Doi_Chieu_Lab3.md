# Nhật Ký Thay Đổi Và Đối Chiếu Lab 3 -> Hồ Sơ Đồ Án Hoàn Chỉnh (Engine v2.1 - 3 Seeds)

Tài liệu này ghi nhận trung thực các nâng cấp kỹ thuật, số liệu đối chiếu và hiện trạng đồng bộ giữa phiên bản **Lab 3** trước đây và hệ thống **Engine v2.1 (3 Seeds `[42, 100, 999]`)** trong `DS317_R11_Nhom03_HoSoNopDoAn/`.

---

## 1. Đối chiếu kiến trúc & giao thức thực nghiệm: Lab 3 vs Final (Engine v2.1)

| Hạng mục | Phiên bản Lab 3 trước đây | Phiên bản Final (Engine v2.1 - 3 Seeds) | Lý do nâng cấp |
|---|---|---|---|
| **Khôi phục NaN ở Q1 (`RECOVER_Q1_RAW_NANS`)** | Làm phẳng/lọc khác pha khiến Q1 mất đồng nhất với Q2-Q4 | Bật `RECOVER_Q1_RAW_NANS = True` đồng bộ cả CPU & GPU, xác thực parity CPU vs GPU | Loại bỏ lệch phân bố nhân tạo ở `Fold_1` (`Q1 -> Q2`) |
| **Chia tập Expanding Window** | Dễ lẫn ngưỡng calibration/early stopping ở một số cấu hình | Chuẩn hóa nhân quả **`80% Fit / 10% Val_ES / 10% Val_Cal`** theo trip, tách biệt `Val_Cal` cho M7 Conformal & M7+ | Chống rò rỉ dữ liệu & hiệu chỉnh conformal chuẩn |
| **Độ lặp thực nghiệm** | Chủ yếu 1 seed đơn | **`3 Seeds (42, 100, 999) × 3 Folds × 7 Mô hình`** (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) | Đo độ ổn định Mean +/- Std qua nhiều seed |
| **Kiểm định thống kê** | Thiếu tổng hợp cặp đầy đủ đa seed theo chuyến | **Wilcoxon hai phía mức `Trip` (`N=2,500` trips/fold) & `Row` + Holm-Bonferroni** trên `35` cấu hình so với `B0` và `5` biến thể M7+ so với `E0_M7_Adaptive` | Kết luận cải thiện có cơ sở thống kê chặt chẽ |
| **Phân tầng đánh giá (Horizon)** | Chỉ xem `All`, `LE_168h`, `GT_168h` | Mở rộng **`5` khoảng rời** (`[0,24]h`, `(24,48]h`, `(48,72]h`, `(72,168]h`, `>168h`) kèm `All`, `LE_168h`, `GT_168h` (và `12` strata cho M7+) | Nhận diện đánh đổi rõ ràng giữa ngắn/trung hạn `<=168h` và đuôi dài `>168h` |
| **Mô hình hóa bất định (M7+)** | Dừng ở `M7_Global` / `M7_Adaptive` độ rộng ~`1,000h` | Bổ sung `E1_Norm_Mondrian`, `E3_CQR_Mondrian_TripWt`, `E4_Asym_CQR_0.030_0.070`, **`E4_Asym_Norm_0.030_0.070`**, `E5_Delayed_ACI_g0.005` + ước tính chi phí cảng (`Exp_Berth_Cost_USD`) | Thu hẹp mạnh khoảng dự đoán `MPIW` và giảm chi phí cảng có kiểm soát mức phủ |
| **An toàn dữ liệu Demo App** | Sample cũ còn trường định danh thô | Chuẩn hóa **`demo_sample_3000.{csv,parquet}`** (`3,000` dòng × `39` cột, `200` chuyến, `189` **`Vessel_Hash_ID`**), **không chứa `mmsi` thô** | Tuân thủ ẩn danh dữ liệu & phục vụ kiểm thử Demo 10 mô hình |

---

## 2. Nhật ký các đợt đồng bộ & xử lý sự cố gần nhất

1. **Kernel 1 (`kienvo134/ds317-acctempo-psi-wape-demo3000`):**
   - Khắc phục lỗi `NameError: name 'json' is not defined` khi xuất audit của `demo_sample_3000` (`DS317_AccTEMPO_PSI_WAPE_Demo3000.ipynb`).
   - Tích hợp trọn vẹn kết quả **AccTEMPO** (`V3_Leak_Control`: `M1=0.6320`, `S_san=0.3923`), bảng giám sát **PSI/JSD toàn bộ `97.00M` dòng Q1-Q4** (`Q1_Q3_TrainFull_vs_Q4_TestFull` và `Q1_Full_vs_Q4_Full`), bảng **`WAPE/MASE` `303` dòng**, hình `fig8_acctempo_diagnostic_plane.{png,pdf}` và `demo_sample_3000.*` vào `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/`, `04_Data/`, `Thanh_Vien_02_DoVanLoc/` và `03_SourceCode/demo_app/`.
2. **Hợp nhất hệ thống Notebook Module & M7+ Full Exporter (`DS317_Thuc_Nghiem_M7_Plus_3Seeds.ipynb`):**
   - Gộp logic exporter phân mảnh từ `05_Notebook_Xuat_Model_3Seeds/` vào bộ notebook chuẩn hóa `03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_{00_Baseline,M1..M8,M7_Plus}_3Seeds.ipynb` và `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/ds317-ket-hop-cac-module-3seeds.ipynb`.
   - Khắc phục triệt để lỗi **`OSError: [Errno 28] No space left on device`** xảy ra ở bước nén zip cuối trên Kaggle của `liem2006/ds317-m7-plus-dl-3seeds` (đã hoàn thành xong toàn bộ 3 seeds × 3 folds × 4 mô hình DL trước bước zip): tắt `SAVE_PARTIAL_ZIP_PER_SEED = False` và `SAVE_FINAL_ZIP = False`, bổ sung `_safe_optional_export_zip` kiểm tra `shutil.disk_usage` trước khi nén và xóa `_partial.zip` trước khi ghi file cuối; pass smoke test end-to-end.
   - Tải và xác thực **SHA-256 `100%`** toàn bộ **`248/248` file (`8,000.91 MB`)** từ `liem2006/ds317-m7-plus-dl-3seeds` và **`196/196` file (`3,843.26 MB`)** từ `tuankietquach/ds317-m7-plus-gbdt-3seeds`, gộp thành bộ kết quả 7 mô hình M7+ (`5,292` all runs, `588` summary rows, `735` Holm summary rows với **`663/735` cặp `9/9` Holm `p < 0.05`**) và cập nhật `m7_plus_demo_calibrator_seed42_fold3.joblib` cho Demo App.
3. **Tổng hợp Benchmark 5 Khoảng Rời (`0-24h`, `24-48h`, `48-72h`, `72-168h`, `>168h`) & Công bố 2 Kaggle Datasets:**
   - Xây dựng 5 CPU Shards (`Horizon5_01..05`) stream trực tiếp từ `49` notebook gốc (`18,144` metric rows + `52,920` Wilcoxon rows) và gộp cùng M7+ 7 mô hình qua `DS317_Tong_Hop_Dataset_5_Khoang_Thoi_Gian_3Seeds.ipynb`.
   - Công bố **Dataset 1 (`v2`):** [`kienvo134/ds317-5horizons-benchmark-3seeds`](https://www.kaggle.com/datasets/kienvo134/ds317-5horizons-benchmark-3seeds) (`21,672` run rows, `2,408` summary rows, `6,615` Holm rows + `m7_plus_*_12strata`).
   - Công bố **Dataset 2:** [`kienvo134/ds317-m7-plus-3seeds-artifacts`](https://www.kaggle.com/datasets/kienvo134/ds317-m7-plus-3seeds-artifacts) (`412` files, `11,282.50 MB` đã kiểm chứng SHA-256; không đưa trực tiếp file parquet/checkpoint nhiều GB vào repo GitHub nhằm bảo toàn giới hạn `<95 MB/file`).
4. **Kiểm chứng Demo App Streamlit (`03_SourceCode/demo_app/`):**
   - Kiểm tra chạy thực nghiệm headless `verify_demo_app.py`: đạt **`10/10` mô hình** (`C3_Full_Log1p XGBoost` mặc định + đủ 7 mô hình `C3_Full_Log1p`, `B0 XGBoost`, `C1`, `C2`), `0` NaN trên `demo_sample_3000.parquet`, nạp đủ PSI/JSD Q1-Q4, AccTEMPO, WAPE/MASE và `m7_plus_demo_calibrator_seed42_fold3.joblib`.
