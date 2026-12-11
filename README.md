# DS317 - Khai Phá Dữ Liệu Trong Doanh Nghiệp (Nhóm 03 - DS317.R11)

Kho lưu trữ tổng hợp toàn bộ bài tập, tài liệu quản lý, mã nguồn tiền xử lý, kịch bản thực nghiệm Ablation 7 Module, báo cáo phân tích và kết quả thực nghiệm chính thức của **Nhóm 03** cho đề tài **Dự báo Thời gian Đến Cảng (Vessel ETA Prediction)** trên dữ liệu **NOAA AIS 2025** kết hợp thời tiết **NOAA RTMA 2025**.

---

## 1. Giới Thiệu Đề Tài & Kiến Trúc Thực Nghiệm

- **Bài toán:** Dự báo thời gian hành trình còn lại đến khi cập cảng (`Target_Hours`, đơn vị giờ) đối với tàu hàng (`Cargo`, VesselType `70-79`) và tàu chở dầu (`Tanker`, VesselType `80-89`) tại vùng biển Hoa Kỳ năm 2025.
- **Dữ liệu sử dụng:**
  - **NOAA AIS 2025 (Full Year, Q1-Q4):** `320,776,922` bản ghi thô gốc (`pre-split`) -> `208,622,888` bản ghi thô sau chia quý (`01_ban_tho_18_thuoc_tinh`: `161,303,132` Q1-Q3 + `47,319,756` Q4) -> `96,998,859` bản ghi đã chuẩn hóa (`03_ban_tien_xu_ly_27_thuoc_tinh`: `72,806,385` Q1-Q3 + `24,192,474` Q4).
  - **NOAA RTMA 2025 Sidecar:** Dữ liệu thời tiết hàng hải phục vụ Module 4 (`M4_RTMA`).
- **7 Mô hình đối sánh:** `LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `TFT`, `PatchTST`, `ST-GNN`.
- **Giao thức đánh giá (Engine v2.1 - Chuẩn 3 Seeds `[42, 100, 999]` × 3-Fold Expanding Window, Zero Leakage):**
  - Fold 1: Train `Q1` -> Eval `Q2`
  - Fold 2: Train `Q1+Q2` -> Eval `Q3`
  - Fold 3: Train `Q1+Q2+Q3` -> Eval `Q4`
  - Tách rời `80% Fit / 10% Val_ES / 10% Val_Cal` theo `trip_id`, khôi phục NaN gốc `Q1`; **`49/49` notebook xuất model** (`2,268` lượt kiểm toán parity), **`24` lượt TreeSHAP toàn tập ~3.48M dòng Fold 3** và **`21,924` dòng kiểm định Wilcoxon (`35` cặp đối chứng × `7` mô hình × `9` lượt × `6` tầng: `All`, `LE_168h`, `H1..H4`)**.

---

## 2. Cấu Trúc Thư Mục `DS317_DoAn_Nhom03_TongHop/`

```text
DS317_DoAn_Nhom03_TongHop/
├── README.md                                  # Tài liệu hướng dẫn & tổng quan repo
├── .gitignore                                 # Quy tắc loại trừ dữ liệu nặng & file tạm
├── 00_Quan_Ly_Va_Tai_Lieu_Chung/              # Kế hoạch tổng thể, phân công, định nghĩa hàm & related work
├── 01_Bai_Tap_Ve_Nha_Chinh_Thuc/              # Hồ sơ BT1 -> BT5 chính thức (kèm dữ liệu mẫu BT5 1.55 MB)
│   ├── BT1_Xac_Dinh_Bai_Toan/
│   ├── BT2_Do_Luong_Chat_Luong_Du_Lieu/
│   ├── BT3_Thuyet_Minh_De_Tai/
│   ├── BT4_Cong_Nghe_Khai_Pha_Du_Lieu/
│   └── BT5_Gom_Nhom_Va_Ngoai_Lai/
├── 02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/
│   ├── 01_Pipeline_Tien_Xu_Ly_Va_BTVN/        # Notebooks DS317_01..05 & tổng hợp số liệu BTVN
│   ├── 03_Notebook_Tach_Le_Tung_Module/       # 9 Notebook tách lẻ độc lập chạy 3 seed (00_Baseline + M1..M8, *_3Seeds.ipynb)
│   ├── 04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/  # 2 Notebook đối chứng M8 & kết hợp tích lũy C0..C3 (3 seeds)
│   ├── 05_Notebook_Xuat_Model_3Seeds/         # 49 Notebook xuất tham số, trọng số Fold 3 & detailed_predictions 3-seed
│   └── 06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/  # 11 Notebook TreeSHAP (~3.48M dòng, 24 lượt) & Wilcoxon (35 cặp x 9 lượt)
├── 03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/
│   ├── Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md
│   └── Bao_cao_Modules/                       # Báo cáo chi tiết các module (M3, M5, M6 chuẩn 3-seed)
├── 04_So_Lieu_Kiem_Ke_Va_Bieu_Do/
│   └── Hinh_Anh_Bieu_Do_Chung/                # Biểu đồ EDA, trực quan hóa & thống kê nhận xét
├── 05_Output_Cac_Notebook/                    # Kho tập trung output (9 thư mục con + script kéo & đồng bộ)
│   ├── README.md                              # Bảng ánh xạ notebook -> thư mục output & quy tắc Git
│   ├── keo_artifacts_kaggle_3seeds.py         # Kéo chọn lọc artifacts 49/49 notebook 3-seed từ Kaggle
│   ├── dong_bo_ho_so_nop.py                   # Kiểm kê & đồng bộ file nhẹ sang hồ sơ nộp đồ án
│   ├── 01_DS317_01_Pipeline_Tien_Xu_Ly/ ... 05_DS317_05_Thoi_Tiet_RTMA_2025/
│   ├── 06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/   # 108 file kiểm kê DAMA, benchmark & waterfall
│   ├── 09_Notebook_Tach_Le_Tung_Module/       # Kết quả 3-seed tách lẻ (00_Baseline + M1..M8)
│   ├── 10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/  # Kết quả 3-seed làm giàu (EXP0..EXP4) & kết hợp (C0..C3)
│   └── 11_Phan_Tich_Bo_Sung_3Seeds/           # SHAP 3.48M, Wilcoxon 35 cặp x 9 lượt, PSI/JSD, BT5 clustering, ROI Excel, charts 300 DPI
└── DS317_R11_Nhom03_HoSoNopDoAn/              # Khung 8 thư mục nộp đồ án chuẩn môn học DS317
```

**Tài liệu điều phối & phân công giai đoạn cuối kỳ:**
- [Kế hoạch hoàn thiện và phân công công việc cuối kỳ (Nhóm 03)](00_Quan_Ly_Va_Tai_Lieu_Chung/K%E1%BA%BF%20ho%E1%BA%A1ch%20ho%C3%A0n%20thi%E1%BB%87n%20v%C3%A0%20ph%C3%A2n%20c%C3%B4ng%20c%C3%B4ng%20vi%E1%BB%87c%20cu%E1%BB%91i%20k%E1%BB%B3.md)

---

## 3. Thiết Lập Dữ Liệu Ngoài GitHub (Kaggle & Local)

Do giới hạn dung lượng tệp của GitHub (cảnh báo từ 50 MB và chặn push từ 100 MB), các tệp dữ liệu thô và tệp Parquet trung gian kích thước lớn **không được lưu trong Git** (đã cấu hình trong `.gitignore`):
- `NOAA_AIS_2025_RAW/` (31 tệp `.csv.zst`, 1 tệp `.zip`, 1 tệp `.tif`; tổng `13.15 GB`).
- Các tệp Parquet theo quý `q1.parquet`..`q4.parquet` trong các thư mục phiên bản (`01_ban_tho_18_thuoc_tinh`, `03_ban_tien_xu_ly_27_thuoc_tinh`, ...).
- `weather_rtma_2025_sidecar/` (`*.parquet` thời tiết RTMA 2025).

**Lưu ý ngoại lệ:** Tệp mẫu thực nghiệm BT5 `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT5_Gom_Nhom_Va_Ngoai_Lai/Ket_Qua_Thuc_Nghiem/ais_sample_clustering_outlier.parquet` (`1.55 MB`) vẫn được giữ nguyên trong repo.

Khi chạy trên **Kaggle Notebook**, các notebook thực nghiệm **Engine v2.1 (3 seeds)** tự động tìm dữ liệu tại các đường dẫn đầu vào sau:
- **Bộ dữ liệu AIS Parquet:**
  - `/kaggle/input/noaa-ais-2025-full-year-tin-x-l-nn-tng`
  - `/kaggle/input/datasets/kienvo134/` (tìm đệ quy `/kaggle/input/**/{version_name}/q1.parquet` và `/kaggle/input/**/01_ban_tho_18_thuoc_tinh/q1.parquet`)
- **Bộ dữ liệu thời tiết RTMA 2025:**
  - `/kaggle/input/datasets/kienvo134/dataset-noaa-rtma-2025/`
  - `/kaggle/input/dataset-noaa-rtma-2025/weather_rtma_2025_sidecar`
- **2 Bộ dữ liệu Benchmark 5 Khoảng & M7+ Full Artifacts (Engine v2.1 - 3 Seeds, công bố bổ sung trên Kaggle):**
  - **Dataset 1 - Benchmark 5 khoảng rời (`v2`):** [`kienvo134/ds317-5horizons-benchmark-3seeds`](https://www.kaggle.com/datasets/kienvo134/ds317-5horizons-benchmark-3seeds) (`14` files CSV + Parquet ZSTD, `11.17 MB`) — Tổng hợp toàn bộ **`36` cấu hình gốc + `7` biến thể M7+ × `7` mô hình × `9` lượt `Seed × Fold` × `8` tầng** (`All`, `LE_168h`, `GT_168h`, `H1_LE_24h [0,24]h`, `H2a_24_48h (24,48]h`, `H2b_48_72h (48,72]h`, `H3_72_168h (72,168]h`, `H4_GT_168h >168h`: `21,672` run rows, `2,408` `mean_std` rows, `59,535` Wilcoxon -> `6,615` Holm rows) cùng bộ `m7_plus_*_12strata`.
  - **Dataset 2 - M7+ Safe Conformal 3-Seeds Full Artifacts:** [`kienvo134/ds317-m7-plus-3seeds-artifacts`](https://www.kaggle.com/datasets/kienvo134/ds317-m7-plus-3seeds-artifacts) (`412` files, `11,282.50 MB`, xác thực SHA-256) — Hợp nhất đầy đủ 7 mô hình (`GBDT` + `DL`) cho 7 biến thể M7+ Conformal, bao gồm `results/` (`5,292` run rows, `588` summary rows, `735` Holm rows với **`663/735` đạt `9/9` Holm `p < 0.05`**), `saved_models/`, `parameters/`, `detailed_predictions/` (wide `float32` ZSTD), `execution_flags/`, `m7_plus_demo_calibrator_seed42_fold3.joblib` và `export_manifest.json`.

Nếu chạy cục bộ trên máy cá nhân, thành viên cần đồng bộ các thư mục dữ liệu từ nguồn lưu trữ nhóm (xem liên kết tại `00_Quan_Ly_Va_Tai_Lieu_Chung/Nhom_03.txt`) và đặt cạnh thư mục notebook hoặc trỏ lại biến đường dẫn cấu hình đầu notebook.

---

## 4. Hướng Dẫn Chạy Mã Nguồn

1. **Tiền xử lý & Kiểm kê dữ liệu (tham khảo):**
   - Chạy lần lượt các notebook trong `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/01_Pipeline_Tien_Xu_Ly_Va_BTVN/` (`DS317_01` đến `DS317_05`).
2. **Chạy thực nghiệm từng Module & Kết hợp (Khuyến nghị trên Kaggle GPU T4):**
   - Chạy các notebook 3-seed trong `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/` (`*_3Seeds.ipynb`) và `04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`. Mỗi notebook tự động chạy `SEEDS = [42, 100, 999]`, tính `Mean +/- Std` qua 3-Fold Expanding Window.
3. **Lưu trữ tập trung output & đồng bộ hồ sơ nộp đồ án:**
   - Kéo output chuẩn từ Kaggle bằng `python 05_Output_Cac_Notebook/keo_artifacts_kaggle_3seeds.py`, sau đó kiểm tra bằng `python 05_Output_Cac_Notebook/dong_bo_ho_so_nop.py --dry-run` trước khi đồng bộ sang `DS317_R11_Nhom03_HoSoNopDoAn/`.

---

## 5. Tóm Tắt Kết Quả Nổi Bật (Engine v2.1 - Chuẩn 3 Seeds `42, 100, 999`)

Bảng dưới đây tổng hợp kết quả chính thức từ bộ **3 seeds (`Mean ± Std`)** lưu tại [`05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/`](05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/README.md) và [`05_Output_Cac_Notebook/10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](05_Output_Cac_Notebook/10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md). Chi tiết đầy đủ cho toàn bộ ma trận thực nghiệm được trình bày tại:
- [Báo cáo tổng hợp Ablation & Kết hợp Module (3 Seeds)](03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md)

| Hạng mục / Module | Biến thể & Mô hình tiêu biểu | Chỉ số nổi bật (`Mean ± Std`, 3 Seeds × 3 Folds) | Ý nghĩa kỹ thuật |
| :--- | :--- | :--- | :--- |
| **Baseline B0 (`All`)** | `XGBoost` .. `TFT` (7 mô hình) | `MAE_All` `109.1404 ± 3.1548h` (`XGB`) .. `110.8330 ± 3.7653h` (`TFT`) | Thiết lập chuẩn đối chứng Zero-Leakage trên tập Eval chuẩn |
| **Baseline B0 (`LE_168h`)** | 7 mô hình (`y_true <= 168h`, `79.05%` Eval) | `MAE` `24.2287 ± 0.3602h` (`XGB`) .. `24.8272 ± 0.7269h` (`ST-GNN`) | Dự báo hành trình ngắn/trung hạn ổn định, độ phủ cao |
| **M3 - Tạo đặc trưng** | `EXP1_G1_Berth` (`CatBoost`) | `MAE_All = 106.2916h` (`-2.9192h` vs B0), `LE_168h = 23.4310h` (`R2 = 0.1303`) | Bộ động học hướng cảng mang lại mức giảm lỗi mạnh nhất ở M3 |
| **M4 - Thời tiết RTMA** | `RTMA_32` (`TFT`) | `MAE_All = 107.6600h` (`-3.1730h`), `Std` giảm `3.77h -> 0.73h` | Khí tượng RTMA giúp `TFT` ổn định mạnh giữa các seed |
| **M5 - Chọn lọc & `log1p`** | `ST1_mi16_log1p` / `T1_all20_log1p` (`CatBoost`) | `LE_168h MAE = 21.6887h` (`ST1 Cat`, `R2 = 0.1777`), `21.7168h` (`T1 Cat`) | Biến đổi mục tiêu `log1p` hạ sâu sai số tầng điều độ `<= 168h` |
| **M6 - Mất mát bất đối xứng** | `V3_a2.5` (`CatBoost` / `ST-GNN` vs `V0c`) | `CatBoost AsymCost = 169,712.74`, `Under_pct = 40.73%` (`-9.18 pp` vs `V0c`) | Giảm tỷ lệ dự báo sớm gây trễ cầu bến trên cả `7/7` mô hình |
| **M7 - Khoảng tin cậy thích ứng** | `M7_Adaptive` (8 cụm, 7 mô hình) | `MPIW = 948.37h - 956.26h`, `PICP_90 All = 90.90% - 91.57%` (`LE_168h` `92.97% - 93.67%`) | Thu hẹp dải tin cậy `77.6h - 87.0h` so với `M7_Global` mà giữ độ phủ `> 90%` |
| **M8 - Chuỗi quá khứ `C10`** | `EXP2_TH2b_C10` (`CatBoost` / `XGBoost`) | `Cat MAE_All = 107.2588 ± 3.7419h` (`9/9` Sig, `p = 1.15e-49`), `XGB LE = 23.3905h` | Thắng `3/3` seeds trên cả `7/7` mô hình với Wilcoxon theo `trip_id` |
| **Kết hợp `C2` & `C3`** | `C2_Plus_M4_M8` (`Cat`) / `C3_Full_Log1p` (`XGB`) | `C2 Cat MAE_All = 106.1229 ± 4.2787h` (`R2 0.0619`); **`C3 XGB LE_168h = 20.8892 ± 0.3608h`** (`R2 0.2237`, `9/9`) | Phối hợp đa module lập kỷ lục cả toàn cục `All` lẫn điều phối `LE_168h` |
| **M7+ Safe Conformal (`12` strata)** | `E4_Asym_Norm_0.030_0.070` (7 mô hình) | `H1..H3` (`<=168h`): `MPIW` giảm còn `134.52h..629.98h` (vs `785.55h..1,054.04h`), `663/735` cặp `9/9` Holm `p < 0.05` | Thu hẹp mạnh dải dự đoán & giảm chi phí cảng có kiểm soát cho `79.05%` lưu lượng `<=168h` |
| **Benchmark 5 Khoảng Rời** | `H1 [0,24]h` .. `H4 >168h` (`36+7` cấu hình) | `C3` dẫn đầu `H1..H3` (`TFT 4.060h`, `XGB 14.214h / 25.869h`, `Cat 56.508h`); `T1 Cat` dẫn đầu `H4` (`415.835h`) | Phân tách rạch ròi ưu thế `log1p` ở `<=168h` và giới hạn đuôi dài `>168h` |

---

## 6. Hướng Dẫn Đưa Lên GitHub (Dành Cho Thành Viên Quản Lý Repo)

Thực hiện ngay bên trong thư mục `DS317_DoAn_Nhom03_TongHop/`:

```bash
cd "DS317_DoAn_Nhom03_TongHop"
git init
git branch -M main
git status
git add .
git commit -m "Initialize DS317 Nhom 03 project repository (code, reports, results)"
git remote add origin <URL_REPO_GITHUB_CUA_NHOM>
git push -u origin main
```

Trước khi `git push`, khuyến nghị kiểm tra lại bằng `git status` để chắc chắn không có tệp `.parquet` lớn, `.zst`, hay tệp tạm `catboost_info/` lọt vào staging.


## Kho GitHub dữ liệu đầy đủ - TV03-D1-06

- Repo dữ liệu: [quachtuankiet06-beep/data_DS317](https://github.com/quachtuankiet06-beep/data_DS317).
- Bản phát hành: [ds317-data-v1](https://github.com/quachtuankiet06-beep/data_DS317/releases/tag/ds317-data-v1).
- [Manifest SHA-256 và metadata](https://github.com/quachtuankiet06-beep/data_DS317/blob/main/manifest.json) ghi kích thước, thứ tự các phần, hash ZIP/Parquet, số dòng và schema thực tế.
- Phạm vi: RAW_18 (208.622.888 dòng), PREP_27 (96.998.859 dòng), RTMA train (68.489.376 dòng) và test (24.192.474 dòng). Không bao gồm CSV pre-split 320.776.922 dòng. Đây là dữ liệu đầy đủ giữ định danh nguồn, khác bộ demo đã bút danh hóa.
- Ba ZIP được chia thành 9 phần tối đa 1.900.000.000 byte/asset, lưu trên GitHub Release; không đưa dữ liệu nặng vào lịch sử Git.

Tải và ghép bằng Python 3.9+ (script dùng thư viện chuẩn, nên có ít nhất 45 GB trống khi giữ cả phần tải, ZIP và dữ liệu giải nén):

```bash
git clone https://github.com/quachtuankiet06-beep/data_DS317.git
cd data_DS317
python download_data.py --output downloaded --extract
```

Nếu tải thủ công các phần từ Release vào thư mục `parts`, chạy `python download_data.py --parts-dir parts --output downloaded --offline --extract`. Script xác minh SHA-256 từng phần, ZIP sau ghép và từng Parquet; dừng nếu sai hash. Dữ liệu nằm trong `downloaded/datasets/{RAW_18,PREP_27,weather_rtma_2025_sidecar}`. Xem [hướng dẫn đầy đủ](https://github.com/quachtuankiet06-beep/data_DS317#readme) để tải riêng từng bộ và chạy lại khi gián đoạn.

RTMA train ít hơn PREP_27 Q1-Q3 4.317.009 dòng; cần kiểm tra khóa ghép và dữ liệu thiếu, không ghép theo vị trí hoặc tuyên bố phủ 100%. Số đếm và hash xác nhận cấu trúc/toàn vẹn artifact, không chứng minh dữ liệu đạt DAMA hay không có leakage.

