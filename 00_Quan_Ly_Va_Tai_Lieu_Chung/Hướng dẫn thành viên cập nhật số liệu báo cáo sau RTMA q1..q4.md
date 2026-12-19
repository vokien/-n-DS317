# Hướng dẫn thành viên cập nhật số liệu và hoàn thiện báo cáo sau RTMA `q1..q4`

- **Phạm vi dữ liệu chuẩn mới:** Toàn bộ các thực nghiệm sử dụng thời tiết NOAA RTMA 2025 đã chạy lại và kiểm chứng khớp **`100.00%` nhóm hợp lệ** trên `kienvo134/dataset-noaa-rtma-2025` (`weather_rtma_2025_sidecar/q1..q4.parquet` + `rtma_sidecar_manifest.json`), `eval_sha256` khớp tuyệt đối `0` sai lệch:
  - **Đợt ưu tiên 1 (Báo cáo chính & Demo — `75` notebook, PR #40 / `0d54634` + `0069881`):** `M4_RTMA`, `C2_Plus_M4_M8`, `C3_Full_Log1p`, Đợt 24 (`7` Baseline trên `C3`), Đợt 27 (`CatBoost | quantile_log` Demo), `AccTEMPO` (`V2_Enriched_M3_M4`), `3` notebook SHAP (`M4/C2/C3`), `WAPE/MASE`, `Stability 9 lượt`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx`, `experiment_log.csv`, `demo_app/`.
  - **Đợt ưu tiên 2 (Phụ lục & SOTA — `254` job + `1,836` dòng offline, PR #42 / `f15adaa`):** `16_C3_Paper_Models` (`54/54` thư mục), Đợt 25 (`87/87` notebook), Đợt 26 (`99/99` notebook + offline `.npz`).
- **Tài liệu gốc đối chiếu (Single Source of Truth):**
  - Bảng đối chiếu Trước vs Sau RTMA `q1..q4` đầy đủ cả 2 đợt: [So_Sanh_Truoc_Sau_RTMA_q1_q4.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)
  - Báo cáo tổng hợp 7 module (đã cập nhật): [Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md)
  - Nhật ký thực nghiệm tổng hợp (đã cập nhật): [Nhật ký toàn bộ thực nghiệm dự báo ETA.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Nhật%20ký%20toàn%20bộ%20thực%20nghiệm%20dự%20báo%20ETA.md)
  - Bảng `24/25/26`: [tong_hop_mae_full.md (Đợt 24)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md), [tong_hop_mae_exp25.md (Đợt 25)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md), [tong_hop_mae_exp26.md (Đợt 26)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md), [tong_hop_C3_va_cac_mo_hinh_bai_bao.md (Đợt 16)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/16_C3_Paper_Models/results/tong_hop_C3_va_cac_mo_hinh_bai_bao.md)
  - Phân công gốc & phân tách Báo cáo chính (`30-50` trang) vs Phụ lục (`M7+` trở đi): [Phân công hoàn thiện BTVN và Đồ án cuối kỳ.md](Phân%20công%20hoàn%20thiện%20BTVN%20và%20Đồ%20án%20cuối%20kỳ.md) & [Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md](Hướng%20dẫn%20cập%20nhật%20phân%20công%20theo%20các%20thực%20nghiệm%20mới%20từ%20M7+.md)

---

## 1. Bảng Tra Cứu Nhanh Số Liệu Cốt Lõi (Trước RTMA -> Sau RTMA `q1..q4`)

> **Lưu ý:** Các phần **KHÔNG dùng RTMA** (`00_Baseline`, `M1`, `M2`, `M3`, `M5`, `M6`, `M7`, `M7+`, `M8`, `15_SOTA_Expanding`, DAMA `96,998,859`, `Drift PSI/JSD`, `BT1/BT3/BT4/BT5`) **giữ nguyên**, không cần sửa.

| Hạng mục / Chỉ số | Trước RTMA `q1..q4` | Sau RTMA `q1..q4` (Dùng cho Báo cáo & Slide) | Ghi chú thay đổi kết luận |
| :--- | :--- | :--- | :--- |
| **`M4_RTMA (RTMA_32)` dẫn đầu `All`** | `TFT 107.6600 ± 0.7326h` | **`CatBoost 109.3746 ± 3.5151h`**, `LightGBM 109.4342h`, `XGBoost 109.4956h` (`TFT 111.6732h`) | Bỏ kết luận cũ "`TFT` giảm Std còn `0.73h`"; ở `LE_168h` M4 thì `PatchTST 24.0893h`, `XGB 24.1169h`, `LGB 24.1593h`. |
| **`C2_Plus_M4_M8` dẫn đầu `All`** | `CatBoost 106.1229 ± 4.2787h` (`R2 0.0619`) | **`XGBoost 106.5993 ± 3.3704h`** (`LE 23.0304h`), **`CatBoost 106.6108 ± 3.4547h`** (`R2 0.0565`, `AsymCost 170,835.25`) | Hai mô hình GBDT tương đương nhau ở `All`; `CatBoost` vẫn giữ `R2_All` cao nhất và `AsymCost` thấp nhất. |
| **`C3_Full_Log1p` dẫn đầu `LE_168h`** | `XGBoost 20.8892 ± 0.3608h` (`All 106.8563h`) | **`XGBoost 20.9445 ± 0.3513h`** (`R2 0.2211`, `All 107.1672h`, `9/9`), `CatBoost 21.0378h`, `LightGBM 21.1130h` | Kỷ lục `LE_168h` vẫn là `C3 XGBoost` (`~20.94h`), `CatBoost` vẫn giữ `LE_168h R2 = 0.2264` cao nhất. |
| **`WAPE / MASE` (`C3` & `C2`)** | `C3 XGB LE168: 47.37% / 0.6630`; `C2 Cat All: 71.64% / 0.8153` | **`C3 XGB LE168: 47.50% / 0.6647`**; **`C2 XGB All: 71.96% / 0.8190`** (`C2 Cat: 71.97% / 0.8191`) | Trích từ `wape_mase_summary_3seeds.csv` mới (`0d54634`). |
| **`AccTEMPO V2_Enriched_M3_M4`** | `M1 = 0.7694` (`S_perf 0.8238`, `S_san 0.7074`) | **`M1 = 0.8188 ± 0.0011`** (`S_perf 0.8612`, `S_san 0.7659`, vượt `V1 0.8144`) | Vá khớp RTMA `q1..q4` giúp `V2` thực sự vượt mốc sạch `V1_Prep27_Clean`. |
| **Đợt 24 (`7` Baseline trên `C3`, Gộp ≤168h Fold 1/2/3)** | `cat_tpe_disagreement_grouped_mix`: `19.840 / 18.671 / 19.690h` | `cat_tpe_disagreement_grouped_mix`: **`19.840 / 18.788 / 19.702h`**; `xgb_tpe_macro_hours`: **`19.988 / 19.384 / 19.989h`**; `xgb_tpe_two_checkpoint`: **`20.038 / 19.056 / 19.679h`** | Thứ hạng giữ nguyên: 1-checkpoint = `xgb_tpe_macro_hours`; đa checkpoint = `cat_tpe_disagreement_grouped_mix` / `xgb_tpe_two_checkpoint`. |
| **Đợt 27 Demo (`CatBoost \| quantile_log`)** | `0–24h`: `4.138 / 3.379 / 3.295h`; `≤168h`: `20.876 / 19.600 / 20.272h` | `0–24h`: **`4.139 / 3.383 / 3.295h`**; `≤168h`: **`20.869 / 19.696 / 20.272h`** | Trọng số và calibrator `demo_app/` đã cập nhật tại `Ban_Giao_CatBoost_Quantile_Demo.md`. |
| **Đợt 16 (`16_C3_Paper_Models`) & Đợt 25–26** | `Đ26 CatBoost \| quantile_log` Fold 2: `19.600h`; `ols_full`: `103.6–151.0h` | `Đ26 CatBoost \| quantile_log` Fold 2: **`19.696h`** (`TFT \| rf_blend`: **`19.586h`**); `ols_full`: **`100.9–152.6h`** | Kết luận Đợt 16/25/26 giữ nguyên; dùng bảng chi tiết ở Phụ lục. |
| **SHAP Fold 3 (~3.48M dòng)** | Top-3 không đổi | `max \|delta mean_abs_shap\| = 2.63e-11` | Thứ hạng đặc trưng giữ nguyên 100%. |
| **`benchmark_5horizons/` & `wilcoxon_35variants`** | Sinh ngày `2026-12-10` | Chưa chạy lại `Horizon5_*` / `Wilcoxon_01..05` trên RTMA `q1..q4` | Khi trích bảng `benchmark_5horizons_mean_std.csv` hoặc `wilcoxon_summary_9runs_35variants.csv` **bắt buộc ghi chú nguồn pre-RTMA `2026-12-10`**, không trộn số với bảng `09_/10_` mới. |

---

## 2. Hướng Dẫn Sửa Chi Tiết Cho Từng Thành Viên (`TV01..TV07`)

### 2.1. TV01 - Võ Đình Kiên (Nhóm trưởng & Tổng duyệt)

- **Phụ trách:** Chương 5 phần `M4_RTMA` + tổng hợp cuối, Chương 7 (phối hợp TV05), Báo cáo rủi ro Big Data, chốt mô hình triển khai cuối cùng cho `demo_app/`, kiểm duyệt cổng cuối cùng.
- **Việc cần làm:**
  1. Thống nhất với TV02 phương án mô hình hiển thị chính thức trên `demo_app/` (giữa `c3_full_catboost_quantile` đã giao trọng số 3-seed + `M7+` calibrator trong [Ban_Giao_CatBoost_Quantile_Demo.md](../DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/Ban_Giao_CatBoost_Quantile_Demo.md) hoặc cấu hình Đợt 24 `cat_tpe_disagreement_grouped_mix` / `xgb_tpe_macro_hours`) và ghi rõ căn cứ chọn vào Chương 5–6.
  2. Khi rà soát bản ghép Word/PDF cuối cùng (`01_BaoCao/`), kiểm tra `0` dấu `–`/`—` (chỉ dùng `-` ASCII), đúng `30-50` trang nội dung chính (Mục 7+ phụ nằm trong Phụ lục), và kiểm tra TV03/TV04/TV05/TV06/TV07 đã xóa sạch các số cũ (`107.6600`, `106.1229`, `20.8892`, `0.7694`, `71.64%`, `47.37%`).

### 2.2. TV02 - Đỗ Văn Lộc (`TV02-D1-02`, `TV02-D2-02`, `TV02-D2-03`, `TV02-D2-04`)

- **Tệp liên quan:** [DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/config.yaml](../DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/config.yaml), [07_Demo/](../DS317_R11_Nhom03_HoSoNopDoAn/07_Demo/README.md), [08_QuanLyNhom/](../DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md), bản thảo Chương 1 & Chương 6 trong `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc/`.
- **Việc cần sửa:**
  1. **`TV02-D1-02` & Chương 6 (`TV02-D2-02`):** Trọng số và calibrator `demo_app/` đã được đồng bộ sau RTMA `q1..q4` ở PR #40 (`experiment_log.csv` Tab 4 cũng đã cập nhật mới ở PR #42). Khi viết Chương 6, mô tả đúng các ứng viên trong `config.yaml` (bao gồm `c3_full_catboost_quantile` — MAE H1 `<=24h` trên `demo_sample_3000.parquet` đạt `0.26h`, `<=168h` đạt `22.27h`, `M7+ E4` phủ `99.33%` với `MPIW = 330.63h`, hoặc cấu hình chốt với TV01 từ Đợt 24).
  2. **`TV02-D2-03` (`07_Demo/`):** Dùng đúng phiên bản `demo_app` & trọng số mới sau RTMA `q1..q4` để chụp ảnh màn hình các tab theo sơ đồ use case và quay `Demo_Video_Nhom03.mp4` (`<= 3` phút), sau đó gửi ngay cho **TV07** chèn Phần 8/9 Slide.
  3. **`TV02-D2-04` (`08_QuanLyNhom/`):** Hoàn thiện Biên bản họp từ [Mau_Bien_Ban_Hop_Nhom.md](../DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/Mau_Bien_Ban_Hop_Nhom.md) (đã cập nhật số mới), Nhật ký thực nghiệm tổng hợp, `Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md` và Bảng đánh giá đóng góp cuối kỳ.

### 2.3. TV03 - Quách Tuấn Kiệt (`TV03-D1-04`, `TV03-D1-05`, `TV03-D1-06`, `TV03-D2-01`, `TV03-D2-02`, `TV03-D2-03`)

- **Tệp liên quan:** [Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md) & `.docx`, [Chuong_05_Phan_Module_M3_Feature_Engineering.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Chuong_05_Phan_Module_M3_Feature_Engineering.md) & `.docx`, [Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet/Noi_Dung_Slide_Phan_03_Tai_San_Du_Lieu_Va_DAMA.md), [04_Data/README.md](../DS317_R11_Nhom03_HoSoNopDoAn/04_Data/README.md), [DS317_R11_Nhom03_HoSoNopDoAn/README.md](../DS317_R11_Nhom03_HoSoNopDoAn/README.md).
- **Việc cần sửa:**
  1. **`TV03-D2-01` (Chương 3 Dữ liệu/DAMA) & `TV03-D2-02` (Slide Phần 3):** Thay toàn bộ số `AccTEMPO V2_Enriched_M3_M4` cũ (`0.7694`) sang bản mới **`M1_mean = 0.8188 +/- 0.0011` (`S_perf = 0.8612`, `S_san = 0.7659`, vượt `V1_Prep27_Clean = 0.8144`)**, chèn lại hình `fig8_acctempo_diagnostic_plane` mới từ `06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/charts/`. Nếu đồng bộ lại `BT2` (`TV03-D1-04`) thì áp dụng cùng bộ số và hình này.
  2. **`TV03-D1-05`:** Kiểm tra và sửa dứt điểm lỗi chính tả `"Mã Gia Kiệt"` -> **`"Võ Đình Kiên"`** ở dòng 151 trong `Chuong_05_Phan_Module_M3_Feature_Engineering.md` và `.docx`.
  3. **`TV03-D1-06` & `TV03-D2-03`:** Mô tả chính xác cấu trúc mới của sidecar thời tiết trong `04_Data/README.md` là `weather_rtma_2025_sidecar/q1..q4.parquet` + `rtma_sidecar_manifest.json` (bản `5b` của Kiệt đã ghép đủ 15 shard, không còn `train/test.parquet`); cập nhật số đếm notebook thực tế trong `DS317_R11_Nhom03_HoSoNopDoAn/README.md` (không giữ số cũ `86`, bổ sung đủ tới `27_CatBoost_Quantile_Demo_Export/`).

### 2.4. TV04 - Huỳnh Chí Kiên (`TV04-D1-03`, `TV04-D2-02`, `TV04-D2-03`)

- **Tệp liên quan:** [chu_thich_bieu_do.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/chu_thich_bieu_do.md) *(đã cập nhật phần `.md`)*, [buoc3_chuong5_m1_m2.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc3_chuong5_m1_m2.md), [buoc5_chuong5_shap.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc5_chuong5_shap/buoc5_chuong5_shap.md) và các tệp `.docx` / `.png` trong `Thanh_Vien_04_HuynhChiKien/`.
- **Việc cần sửa:**
  1. **Viết Chương 5 phần `M4 (RTMA_32)`, `M8` và kiểm tra `fig3`/`fig8` (`TV04-D1-03`, `TV04-D2-02`):** Lấy số liệu mới nhất từ `m4_v2_master_summary_mean_std.csv` (`CatBoost 109.3746h`, `LightGBM 109.4342h`, `XGBoost 109.4956h`, `PatchTST LE168 24.0893h`) và [So_Sanh_Truoc_Sau_RTMA_q1_q4.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md), tuyệt đối không dùng kết luận cũ `TFT 107.6600h`. Kiểm tra và cập nhật lại ảnh `fig3_delta_ablation_m1_m7.png/.pdf` nếu biểu đồ cột còn vẽ theo số trước RTMA `q1..q4`.
  2. **Lưu ý `SHAP` & `benchmark_5horizons`:** Thứ hạng SHAP Fold 3 (`buoc5_shap_outputs/`) đã xác minh giữ nguyên (`max |delta| = 2.63e-11`); riêng biểu đồ 5 khoảng rời (`fig5`, `fig6`, biểu đồ `M7+`) nếu dùng từ `benchmark_5horizons_mean_std.csv` ngày `2026-12-10` thì phải ghi chú rõ nguồn pre-RTMA `q1..q4`.
  3. **`TV04-D2-03`:** Gửi trọn bộ PNG `DPI >= 300` đã đồng bộ (`fig3`, `fig8` mới) cho **TV07** dựng Slide Phần 4, 5, 7.

### 2.5. TV05 - Nguyễn Hữu Bảo Lộc (`TV05-D1-04`, `TV05-D2-01`, `TV05-D2-02`, `TV05-D2-03`)

- **Tệp liên quan:** [Noi_Dung_Slide_Phan_2_va_10.docx](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Noi_Dung_Slide_Phan_2_va_10.docx), [Chuong5_Module_M5.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Chuong5_Module_M5.md) & `.docx`, [Ban_Khai_Bao_Su_Dung_AI.docx](../DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/Ban_Khai_Bao_Su_Dung_AI.docx), `DS317_R11_Nhom03_HoSoNopDoAn/01_BaoCao/`.
- **Việc cần sửa:**
  1. **Sửa ngay tệp Word [Noi_Dung_Slide_Phan_2_va_10.docx](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/Noi_Dung_Slide_Phan_2_va_10.docx):** Đổi tất cả các chỗ ghi `20.89 h` (`C3 XGBoost` trên bảng Tóm tắt / Slide Phần 2 & 10) thành **`20.94 h`** (giữ nguyên `M5 ST1 CatBoost 21.69 h` do M5 không dùng RTMA).
  2. **`TV05-D2-01` (Chương 2 & Chương 7) & `TV05-D2-02` (Tổng biên tập `01_BaoCao/`):**
     - Chỉ trình bày **các thực nghiệm chính** trong `30-50` trang chính (`M7+`, Đợt 24 `Optuna TPE + trộn checkpoint`, Đợt 27 `CatBoost quantile_log`, tóm lược đối chứng SOTA `15-16` và tóm lược Đợt `25-26`); chuyển toàn bộ bảng chi tiết Đợt `07-23` và bảng đầy đủ Đợt `16/25/26` xuống **Phụ lục** theo đúng [Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md](Hướng%20dẫn%20cập%20nhật%20phân%20công%20theo%20các%20thực%20nghiệm%20mới%20từ%20M7+.md).
     - Kiểm soát toàn bộ các con số khi ghép Chương 3, 4, 5, 6, 7 khớp 100% với Bảng Mục 1 ở trên (`AccTEMPO 0.8188`, `M4 CatBoost 109.3746h`, `C2 XGB/Cat 106.5993h / 106.6108h`, `C3 XGB LE168 20.9445h`, `WAPE 47.50% / 71.96%`).
  3. **`TV05-D1-04`:** Thu nhận đủ `7/7` thành viên vào `Ban_Khai_Bao_Su_Dung_AI.docx` và rà sạch dấu `–`/`—`.

### 2.6. TV06 - Lê Sỹ Liêm (`TV06-D1-01`, `TV06-D1-02`, `TV06-D1-03`, `TV06-D2-02`, `TV06-D2-03`, `TV06-D2-04`)

- **Tệp liên quan:** [Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/report_drafts/Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md) *(đã ghi chú nguồn trên `.md`)*, bản thảo `Chuong_04_Phuong_Phap_De_Xuat.*`, `Chuong_05_M7_C0C3_5Khoang_KiemDinh_ROI.*`, `Noi_Dung_Slide_Phan_6_va_8.md`, `Maritime_Logistics_ROI_Model_3Seeds.xlsx`.
- **Việc cần sửa:**
  1. **`TV06-D1-01`, `TV06-D1-02` & `TV06-D2-03`:** Tải và dùng bộ tệp kết quả mới nhất sau RTMA `q1..q4` đã đồng bộ ở PR #40 (`0d54634`) gồm `wape_mase_summary_3seeds.csv`, `stability_9runs_fold_seed_3seeds.csv`, `time_group_4horizons_fold3_seed42.csv`, `wilcoxon_trip_fold3_seed42.csv`, `combined_vs_baseline_3seed_common_rows_delta.csv`, và `Maritime_Logistics_ROI_Model_3Seeds.xlsx` khi hoàn thiện Chương 5 (phần `C0-C3`, `WAPE/MASE`, `Stability 9 lượt`, `ROI`, đối chiếu ngưỡng chấp nhận).
  2. **Ranh giới nguồn pre-RTMA `2026-12-10`:** Nếu trích bảng 5 khoảng rời từ `benchmark_5horizons_mean_std.csv` hoặc `wilcoxon_summary_9runs_35variants.csv` (`2026-12-10`), bắt buộc ghi rõ chú thích *"số liệu phân rã 5 khoảng rời / 35 biến thể sinh ngày 2026-12-10 trước đợt vá RTMA `q1..q4`"* và đối chiếu kèm phần `C2/C3`, Đợt `24/25/26/27` sau RTMA `q1..q4` tại [So_Sanh_Truoc_Sau_RTMA_q1_q4.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md).
  3. **`TV06-D2-02` (Chương 4) & `TV06-D2-04` (Input Slide Phần 6, 8):** Bổ sung mô tả `Optuna TPE` (Đợt `21-24`), trộn bất đồng `disagreement_grouped_mix` (Đợt `18, 24`) và `CatBoost | quantile_log` (Đợt `26-27`) vào Chương 4; cập nhật input Slide Phần 6 & 8 theo đúng bảng số liệu mới (cả `Đợt 24`, `Đợt 27` và tóm lược `16/25/26`). Lưu ý giữ mô tả `experiment_log.csv` khớp thực tế (`303` dòng `Baseline -> C3` đã cập nhật RTMA `q1..q4`; bổ sung `49` dòng `M7+` lên `352` nếu mở rộng schema).

### 2.7. TV07 - Trần Hồng Lĩnh (`TV07-D1-01`, `TV07-D2-01`, `TV07-D2-02`, `TV07-D2-03`)

- **Tệp liên quan:** [Bao_Cao_Phan_Tich_Loi_Case_Study.docx](../06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh/Bao_Cao_Phan_Tich_Loi_Case_Study.docx), `M6_bao_cao.docx`, `DS317_R11_Nhom03_HoSoNopDoAn/02_Slides/DS317_R11_Nhom03_Slides.pptx/.pdf`.
- **Việc cần sửa:**
  1. **`TV07-D2-02` (Thiết kế Slide 10 phần):**
     - **Phần 4 (Dữ liệu & Chất lượng dữ liệu):** Dùng `AccTEMPO V2_Enriched_M3_M4 = 0.8188` và hình `fig8` mới từ TV03/TV04.
     - **Phần 6 (Kết quả thực nghiệm — `3-4` slides):** Dùng toàn bộ số mới sau RTMA `q1..q4`: `C2_Plus_M4_M8 XGBoost 106.5993h / CatBoost 106.6108h`, `C3_Full_Log1p XGBoost 20.9445h` (`WAPE 47.50%`), Đợt 24 (`cat_tpe_disagreement_grouped_mix` `19.840 / 18.788 / 19.702h`, `xgb_tpe_macro_hours` `19.988 / 19.384 / 19.989h`), Đợt 27 Demo (`CatBoost | quantile_log` `4.139 / 3.383 / 3.295h` ở `0-24h`), `M7+ E4` và chỉ thêm 1 gạch đầu dòng tóm kết Đợt 25–26 (`hist3h`, `quantile_log`, `rf_blend_by_pred` cho DL; loại `physical`/`ordinal`/`ols_full`).
     - **Phần 8 (Demo):** Chèn ảnh màn hình & clip Demo mới nhận từ TV02.
  2. **`TV07-D1-01` & `TV07-D2-01` (`Case Study` & Chương 5 B0/M6):** `B0` và `M6` không dùng RTMA nên giữ nguyên; riêng nếu đối chiếu thêm cột `C3_Full_Log1p` trên `Fold 3 Seed 42` trong `Bao_Cao_Phan_Tich_Loi_Case_Study.docx` (`20.7978h`), cần đối soát với `time_group_4horizons_fold3_seed42.csv` mới nhất để đồng bộ hoàn toàn.
