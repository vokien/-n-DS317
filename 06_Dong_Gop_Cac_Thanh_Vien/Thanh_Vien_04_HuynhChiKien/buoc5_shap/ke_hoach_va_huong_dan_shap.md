# BƯỚC 5 (SHAP / XAI): THIẾT KẾ CẤU HÌNH, NOTEBOOK KAGGLE VÀ HƯỚNG DẪN XÁC NHẬN

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Thư mục sản phẩm:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc5_shap/`
- **Trạng thái thực thi SHAP hiện tại:** **CHƯA CHẠY (đang chờ chạy trên Kaggle)** vì trên máy cục bộ thiếu toàn bộ 4 nguồn đầu vào nặng bị `.gitignore` chặn: `03_ban_tien_xu_ly_27_thuoc_tinh/q1..q4.parquet`, `weather_rtma_2025_sidecar/*.parquet`, `runner1_saved_models.zip` và `runner2_saved_models.zip`. Chỉ đánh dấu SHAP đã hoàn thành sau khi chạy `kaggle_shap_b0_m3_m4_fold3.ipynb` trên Kaggle, thu được PNG/PDF/CSV đầu ra và đạt kiểm tra tính cộng.

---

## 1. Lựa chọn 3 cấu hình cây trên cùng Fold 3 (`Q4`, Blind Test)

Cả 3 cấu hình đều sử dụng **`CatBoost`** trên **`Fold_3 (Eval_Q = Q4)`** và cùng **`target_mode = "raw"`** (không biến đổi `log1p`), bảo đảm toàn bộ giá trị Tree SHAP có **đơn vị trực tiếp là giờ** và giải thích tác động lên dự báo `Target_Hours` của mô hình trên cùng một quý kiểm thử.

| Vai trò giải thích | Cấu hình (`Experiment` / `Variant` / `Model`) | Checkpoint `.cbm` & Gói ZIP nguồn | Số đặc trưng & Thang đầu ra | Tiêu chí chọn từ CSV nguồn | Các biến trọng tâm sẽ giải thích |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **1. Baseline (Nền tảng)** | `00_Baseline` / `B0` / `CatBoost` (`Fold_3`, `Q4`) | `00_baseline_b0_CatBoost_fold3.cbm` (`runner1_saved_models.zip`) | `20` cột, `raw` (giờ) | Đường cơ sở chuẩn trên `Q4` (`All = 104.7367h`, `LE_168h = 23.5878h`, đã tái lập khớp `< 5.68e-14h` với `00_baseline_b0_folds.csv`). | `Dist_To_Berth_NM`, `sog`, `berth_lon`, `berth_lat`, `cog_sin/cos`, `length`, `width`, `draft`, `Is_Tanker`. |
| **2. Biến tương tác M3** | `M3_Features` / `EXP6_ALL` / `CatBoost` (`Fold_3`, `Q4`) | `m3_features_exp6_all_CatBoost_fold3.cbm` (`runner1_saved_models.zip`) | `40` cột (`20` gốc + `20` biến M3), `raw` (giờ) | Đạt `All MAE` tốt nhất của `CatBoost` toàn dự án (`110.1599h`, $\Delta = -3.5916\text{h}$ so B0; trên `Fold_3 Q4`: `101.1748h`, `LE_168h = 22.3850h`) và chứa đầy đủ cả 5 nhóm biến M3 (`G1-G5`). | `v_closing`, `v_cross`, `approach_cos/sin`, `bearing_to_berth`, `delta_lon/lat`, `eta_kinematic_hours`, `eta_closing_hours`, `log_dist_to_berth`, `acc_sog`, `rot_approx`, `dist_rate_ratio`, `sog_rolling_mean_3/std_3`, `drift_cos/sin`, `wetted_surface_proxy`, `slenderness_ratio`, `block_draft_ratio`. |
| **3. Thời tiết RTMA M4** | `M4_RTMA` / `RTMA_32` / `CatBoost` (`Fold_3`, `Q4`) | `m4_rtma_rtma_32_CatBoost_fold3.cbm` (`runner2_saved_models.zip`) | `32` cột (`20` gốc + `12` biến RTMA), `raw` (giờ) | **Đứng #1 toàn bộ 7 mô hình trên `Fold_3 Q4`** với `103.6572h`, `LE_168h = 23.2603h` (TB 3 fold `All = 113.7550h`; đã có trọng số `.cbm` mới trong `runner2_saved_models.zip` (`70.69 MB`), chỉ cần chạy lại nhánh SHAP `M4` trên Kaggle nếu muốn tái sinh bảng SHAP cho trọng số mới `103.6572h`) và `Q4` có độ phủ RTMA `100.00%` (`weather_missing_flag = 1` chỉ `0.76%`). | `rtma_headwind_knots`, `rtma_crosswind_knots`, `rtma_WIND_knots`, `rtma_GUST_knots`, `rtma_PRES_hpa`, `rtma_TMP_C`, `rtma_DPT_C`, `rtma_VIS_nm`, `rtma_wdir_sin/cos`, `rtma_domain`, `weather_missing_flag`. |

---

## 2. Thiết kế lấy mẫu phân tầng (`3,000` mẫu `LE_168h`, `Fold_3 / Q4`, `seed = 42`)

Trên tập Eval `Fold_3 (Q4)` sau `Module1OutlierFilter.transform_eval` (`3,482,238` dòng toàn cục, trong đó `LE_168h` có `2,794,859` dòng):
- Phân bổ quần thể `LE_168h` trên `Q4`:
  - `0 < y_true < 24`: `1,180,163` dòng (`42.23%`)
  - `24 <= y_true < 72`: `958,968` dòng (`34.31%`)
  - `72 <= y_true <= 168`: `655,728` dòng (`23.46%`)
- **Quy tắc lấy mẫu phân tầng trong `kaggle_shap_b0_m3_m4_fold3.ipynb`:** Lấy cân bằng **`1,000` mẫu/nhóm** (`np.random.default_rng(42)`, không hoàn lại) -> tổng **`3,000` mẫu** dùng chung cùng chỉ số `sel_idx` cho cả 3 cấu hình `B0`, `M3 EXP6_ALL`, `M4 RTMA_32`, bảo đảm mỗi nhóm chân trời có trọng số đại diện ngang nhau khi vẽ SHAP Summary Bar và Beeswarm.

---

## 3. Input cần gắn trên Kaggle và tiêu chí xác nhận chạy đạt

### 3.1. 4 Input cần gắn cho `kaggle_shap_b0_m3_m4_fold3.ipynb`
1. `kienvo134/noaa-ais-2025-full-year-tin-x-l-nn-tng` (cung cấp `03_ban_tien_xu_ly_27_thuoc_tinh/q1..q4.parquet` để fit lại đúng `Module2Imputer` trên `df_fit` của Fold 3 và tạo ma trận đặc trưng Eval Q4).
2. `kienvo134/dataset-noaa-rtma-2025` (cung cấp `weather_rtma_2025_sidecar/*.parquet` cho `Module4RTMAWeatherEnricher`).
3. Kaggle Output `kienvo134/4-th-nghi-m-u` (chứa `runner1_saved_models.zip` với `00_baseline_b0_CatBoost_fold3.cbm` và `m3_features_exp6_all_CatBoost_fold3.cbm`).
4. Kaggle Output `kienvo134/4-th-nghi-m-cu-i` (chứa `runner2_saved_models.zip` với `m4_rtma_rtma_32_CatBoost_fold3.cbm`).

### 3.2. Đầu ra tự động và tiêu chí xác nhận đạt
Khi chạy xong notebook trên Kaggle, thư mục `/kaggle/working/buoc5_shap_outputs/` sẽ xuất:
- `shap_summary_bar_<tag>.png` (`300 DPI`) & `.pdf` cho cả 3 cấu hình.
- `shap_beeswarm_<tag>.png` (`300 DPI`) & `.pdf` cho cả 3 cấu hình.
- `shap_feature_ranking_<tag>.csv` (thứ hạng, `mean_abs_shap_hours`, `mean_shap_hours`, `std_shap_hours`).
- `shap_additivity_check.csv` với **2 điều kiện đạt bắt buộc**:
  1. **Tái lập dự báo Fold 3:** `fold3_n == 3,482,238` và `|fold3_mae_all_repro - fold3_mae_all_csv| < 1e-4` giờ cho từng cấu hình.
  2. **Tính cộng Tree SHAP (`additivity_pass == True`):** `max(|base_value + sum(SHAP) - model.predict(X)|) < 1e-4` giờ trên cả `3,000` mẫu cho cả 3 cấu hình.

---

## 4. Khung 3 nhận xét dự kiến cho Slide Phần 7 (điền số liệu sau khi chạy Kaggle)

*(Lưu ý: Các khung dưới đây là dàn ý cấu trúc gắn với thiết kế thực nghiệm; các con số `mean(|SHAP|)` cụ thể sẽ chỉ được điền sau khi có `shap_feature_ranking_*.csv` và `shap_additivity_check.csv` đạt kiểm tra từ Kaggle.)*

1. **Nền tảng vật lý ở `B0 + CatBoost` (`20` đặc trưng, `raw` giờ):** Kiểm chứng vai trò dẫn dắt của cự ly tới bến (`Dist_To_Berth_NM`) và vận tốc (`sog`) lên dự báo thời gian còn lại; đánh giá xem cự ly lớn đẩy dự báo tăng mạnh còn vận tốc cao kéo dự báo giảm tương ứng hay không.
2. **Đóng góp của biến tương tác động học ở `M3 EXP6_ALL + CatBoost` (`40` đặc trưng):** Định lượng mức độ thay thế/bổ sung của các biến tương tác M3 (`v_closing`, `eta_closing_hours`, `eta_kinematic_hours`, `log_dist_to_berth`, `acc_sog`) so với các biến thô `Dist_To_Berth_NM` và `sog`, gắn với mức giảm MAE `Fold_3 Q4` từ `104.74h -> 101.17h` (`LE_168h`: `23.59h -> 22.39h`).
3. **Đóng góp của yếu tố thời tiết ở `M4 RTMA_32 + CatBoost` (`32` đặc trưng):** Định lượng tác động biên của các biến khí tượng RTMA (`rtma_headwind_knots`, `rtma_crosswind_knots`, `rtma_WIND_knots`, `rtma_GUST_knots`, `rtma_PRES_hpa`) trên `Q4` (độ phủ `100%`, MAE `104.74h -> 103.82h`), làm rõ nhóm biến gió ngược/gió ngang ảnh hưởng chủ yếu ở chặng xa bờ.
