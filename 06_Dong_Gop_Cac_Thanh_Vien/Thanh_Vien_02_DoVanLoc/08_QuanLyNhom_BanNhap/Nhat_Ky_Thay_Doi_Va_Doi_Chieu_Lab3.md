# Nhật Ký Thay Đổi Và Đối Chiếu Lab 3 -> Hồ Sơ Đồ Án Hoàn Chỉnh (Engine v2.1 - 3 Seeds)

*(Bản nháp cập nhật cho `08_QuanLyNhom/Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md` theo yêu cầu `TV02-D2-04`: đồng bộ chuẩn 5 khoảng rời, cập nhật `demo_sample_3000` mới dùng `Trip_Hash_ID` và giao diện 2 tab tinh gọn; sử dụng dấu `-` ASCII chuẩn.)*

Tài liệu này ghi nhận trung thực các nâng cấp kỹ thuật, số liệu đối chiếu và hiện trạng đồng bộ giữa phiên bản **Lab 3** trước đây và hệ thống **Engine v2.1 (3 Seeds `[42, 100, 999]`)** trong `DS317_R11_Nhom03_HoSoNopDoAn/`.

---

## 1. Đối chiếu kiến trúc & giao thức thực nghiệm: Lab 3 vs Final (Engine v2.1)

| Hạng mục | Phiên bản Lab 3 trước đây | Phiên bản Final (Engine v2.1 - 3 Seeds) | Lý do nâng cấp |
|---|---|---|---|
| **Khôi phục NaN ở Q1 (`RECOVER_Q1_RAW_NANS`)** | Làm phẳng/lọc khác pha khiến Q1 mất đồng nhất với Q2-Q4 | Bật `RECOVER_Q1_RAW_NANS = True` đồng bộ cả CPU & GPU, xác thực parity CPU vs GPU | Loại bỏ lệch phân bố nhân tạo ở `Fold_1` (`Q1 -> Q2`) |
| **Chia tập Expanding Window** | Dễ lẫn ngưỡng calibration/early stopping ở một số cấu hình | Chuẩn hóa nhân quả **`80% Fit / 10% Val_ES / 10% Val_Cal`** theo chuyến đi, tách biệt `Val_Cal` cho M7 Conformal & M7+ | Chống rò rỉ dữ liệu & hiệu chỉnh conformal chuẩn |
| **Độ lặp thực nghiệm** | Chủ yếu 1 seed đơn | **`3 Seeds (42, 100, 999) x 3 Folds x 7 Mô hình`** (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) | Đo độ ổn định Mean +/- Std qua nhiều seed |
| **Kiểm định thống kê** | Thiếu tổng hợp cặp đầy đủ đa seed theo chuyến | **Wilcoxon hai phía mức `Trip` (`N=2,500` trips/fold) & `Row` + Holm-Bonferroni** trên `35` cấu hình so với `B0` và `5` biến thể M7+ so với `E0_M7_Adaptive` | Kết luận cải thiện có cơ sở thống kê chặt chẽ |
| **Phân tầng đánh giá (Horizon)** | Chỉ xem `All`, `LE_168h`, `GT_168h` (hoặc chia gộp cũ) | Mở rộng **`5` khoảng rời** (`[0,24]h`, `(24,48]h`, `(48,72]h`, `(72,168]h`, `>168h`) kèm `All`, `LE_168h`, `GT_168h` (và `12` strata cho M7+) | Nhận diện đánh đổi rõ ràng giữa ngắn/trung hạn `<=168h` (`-48h` berth lock vs `<24h` pilot) và đuôi dài `>168h` |
| **Mô hình hóa bất định (M7+)** | Dừng ở `M7_Global` / `M7_Adaptive` độ rộng ~`1,000h` | Bổ sung `E1_Norm_Mondrian`, `E3_CQR_Mondrian_TripWt`, `E4_Asym_CQR_0.030_0.070`, **`E4_Asym_Norm_0.030_0.070`**, `E5_Delayed_ACI_g0.005` + ước tính chi phí cảng (`Exp_Berth_Cost_USD`) | Thu hẹp mạnh khoảng dự đoán `MPIW` và giảm chi phí cảng có kiểm soát mức phủ |
| **An toàn dữ liệu Demo App** | Sample cũ còn trường định danh thô `mmsi`/`trip_id` | Chuẩn hóa **`demo_sample_3000.{csv,parquet}`** (`3,000` dòng x `39` cột, `2,476` **`Trip_Hash_ID`**, `1,691` **`Vessel_Hash_ID`**, đủ `600` dòng mỗi khoảng trong `5` khoảng rời), **không chứa `mmsi`/`trip_id` thô** | Bảo vệ dữ liệu tàu theo quy chuẩn bút danh hóa & phục vụ đủ 5 khung giờ trên Demo |

---

## 2. Nhật ký các đợt đồng bộ & xử lý sự cố gần nhất

1. **Kernel 1 (`kienvo134/ds317-acctempo-psi-wape-demo3000`) & Chuẩn hóa `demo_sample_3000` mới:**
   - Khắc phục lỗi `NameError: name 'json' is not defined` khi xuất audit của `demo_sample_3000` (`DS317_AccTEMPO_PSI_WAPE_Demo3000.ipynb`), sau đó TV03 tái trích xuất bản cân bằng đủ `5` khoảng rời (`600` dòng/khoảng) dùng hoàn toàn `Vessel_Hash_ID` và `Trip_Hash_ID` (`has_raw_mmsi = false`, `has_raw_trip_id = false`).
   - Tích hợp trọn vẹn kết quả **AccTEMPO** (`V3_Leak_Control`: `M1 = 0.6320`, `S_perf = 0.9891`, `S_san = 0.3923`), bảng giám sát **PSI/JSD toàn bộ `97.00M` dòng Q1-Q4**, bảng **`WAPE/MASE` `303` dòng**, hình `fig8_acctempo_diagnostic_plane.{png,pdf}`.
2. **Hợp nhất hệ thống Notebook Module & M7+ Full Exporter (`DS317_Thuc_Nghiem_M7_Plus_3Seeds.ipynb`):**
   - Gộp logic exporter phân mảnh từ `05_Notebook_Xuat_Model_3Seeds/` vào bộ notebook chuẩn hóa `03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_{00_Baseline,M1..M8,M7_Plus}_3Seeds.ipynb` và `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/ds317-ket-hop-cac-module-3seeds.ipynb`.
   - Khắc phục triệt để lỗi **`OSError: [Errno 28] No space left on device`** xảy ra ở bước nén zip cuối trên Kaggle của `liem2006/ds317-m7-plus-dl-3seeds`: tắt `SAVE_PARTIAL_ZIP_PER_SEED = False` và `SAVE_FINAL_ZIP = False`, bổ sung `_safe_optional_export_zip`.
   - Tải và xác thực **SHA-256 `100%`** toàn bộ **`248/248` file (`8,000.91 MB`)** từ `liem2006/ds317-m7-plus-dl-3seeds` và **`196/196` file (`3,843.26 MB`)** từ `tuankietquach/ds317-m7-plus-gbdt-3seeds`, gộp thành bộ kết quả 7 mô hình M7+ (`5,292` all runs, `588` summary rows, `735` Holm summary rows với **`663/735` cặp `9/9` Holm `p < 0.05`**) và cập nhật `m7_plus_demo_calibrator_seed42_fold3.joblib`.
3. **Tổng hợp Benchmark 5 Khoảng Rời (`[0,24]h`, `(24,48]h`, `(48,72]h`, `(72,168]h`, `>168h`) & Công bố 2 Kaggle Datasets:**
   - Xây dựng 5 CPU Shards (`Horizon5_01..05`) stream trực tiếp từ `49` notebook gốc (`18,144` metric rows + `52,920` Wilcoxon rows) và gộp cùng M7+ 7 mô hình qua `DS317_Tong_Hop_Dataset_5_Khoang_Thoi_Gian_3Seeds.ipynb`.
   - Công bố **Dataset 1 (`v2`):** `kienvo134/ds317-5horizons-benchmark-3seeds` (`21,672` run rows, `2,408` summary rows, `6,615` Holm rows + `m7_plus_*_12strata`).
   - Công bố **Dataset 2:** `kienvo134/ds317-m7-plus-3seeds-artifacts` (`412` files, `11,282.50 MB` đã kiểm chứng SHA-256).
4. **Nâng cấp & Tinh gọn Web Demo Streamlit (`Thanh_Vien_02_DoVanLoc/app.py`):**
   - Cập nhật giao diện theo sơ đồ Use Case (`Demo_User_Flow.drawio`, `Dac_Ta_Use_Case_Web_Demo.docx`): tinh gọn còn 2 tab tác nghiệp (`Điều độ Cầu Bến` và `Thống kê Đội tàu`), cố định suy luận theo mô hình mạnh nhất **`C3_Full_Log1p - XGBoost`** kèm bộ hiệu chuẩn `M7+`, hỗ trợ đủ 5 khoảng rời (`H1..H4`), tự động zoom bản đồ theo cụm cảng, hỗ trợ cột `Trip_Hash_ID` của `demo_sample_3000` mới và ghi chú minh bạch tham số mô phỏng `Self_Reported_Offset_h` (`rng(42)`). Kiểm thử `AppTest` đạt `0` exception.
