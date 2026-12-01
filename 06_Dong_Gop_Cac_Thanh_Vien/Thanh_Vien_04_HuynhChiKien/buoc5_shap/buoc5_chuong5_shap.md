# CHƯƠNG 5 (PHẦN ĐÓNG GÓP): GIẢI THÍCH MÔ HÌNH BẰNG TREE SHAP (B0, M3, M4 - FOLD 3 / Q4)

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Notebook tái lập trên Kaggle:** [`kaggle_shap_b0_m3_m4_fold3.ipynb`](kaggle_shap_b0_m3_m4_fold3.ipynb)
- **Bộ kết quả trích xuất:** [`buoc5_shap_outputs/`](buoc5_shap_outputs/) (từ `results.zip` chạy Kaggle)

---

## 5.Z.1. Thiết lập tính Tree SHAP, phạm vi dữ liệu và kiểm tra tính cộng

Để giải thích đóng góp của từng đặc trưng lên dự báo thời gian còn lại (`Target_Hours`), phần này sử dụng **Tree SHAP gốc của CatBoost** (`CatBoostRegressor.get_feature_importance(Pool(X), type='ShapValues')`) trên cùng quý kiểm thử mù **Fold 3 (`Eval_Q = Q4`)** cho 3 cấu hình cây:
1. **`B0 + CatBoost`** (`00_baseline_b0_CatBoost_fold3.cbm`, `20` đặc trưng): cấu hình đường cơ sở.
2. **`M3 EXP6_ALL + CatBoost`** (`m3_features_exp6_all_CatBoost_fold3.cbm`, `40` đặc trưng = `20` gốc + `20` biến tương tác M3 nhóm `G1-G5`).
3. **`M4 RTMA_32 + CatBoost`** (`m4_rtma_rtma_32_CatBoost_fold3.cbm`, `32` đặc trưng = `20` gốc + `12` biến thời tiết NOAA RTMA 2025).

Cả 3 cấu hình đều sử dụng **`target_mode = "raw"`** (không biến đổi `log1p`), nên toàn bộ giá trị SHAP có **đơn vị trực tiếp là giờ**.

**Phân biệt rõ phạm vi hai tập mẫu sử dụng:**
- **Tập đánh giá MAE (toàn tập Eval Fold 3 / Q4):** Gồm **`3,482,238` dòng** trên tầng `All`, trong đó tầng `LE_168h` có **`2,794,859` dòng** (`0 < y_true < 24`: `1,180,163` dòng; `24 <= y_true < 72`: `958,968` dòng; `72 <= y_true <= 168`: `655,728` dòng) và tầng `GT_168h` có `687,379` dòng. Mọi chỉ số MAE báo cáo trong bảng dưới đây đều tính trên toàn tập Eval Q4 này.
- **Mẫu tính SHAP (mẫu phân tầng cân bằng trong `LE_168h`):** Lấy không hoàn lại với `seed = 42` từ `LE_168h` của Fold 3 (`Q4`) đúng **`1,000` mẫu cho mỗi nhóm chân trời** (`0 < y_true < 24`, `24 <= y_true < 72`, `72 <= y_true <= 168`), tạo thành bộ **`3,000` mẫu** dùng chung cho cả 3 cấu hình. Các giá trị `mean |SHAP|` và biểu đồ Bar/Beeswarm chỉ phản ánh **đóng góp lên dự báo của mô hình trên bộ `3,000` mẫu khảo sát cân bằng này** (không đại diện cho phân bố thô có đuôi dài `GT_168h` và không suy diễn thành quan hệ nhân quả vật lý tuyệt đối).

#### Bảng 5.SHAP.1: Xác minh tái lập MAE (toàn Fold 3 / Q4) và kiểm tra tính cộng Tree SHAP (`3,000` mẫu cân bằng `LE_168h`)

| Cấu hình (`CatBoost`, `Fold_3 / Q4`) | Checkpoint `.cbm` | Số đặc trưng | `Fold 3 N` (Eval) | MAE `All` tái lập / CSV (giờ) | MAE `LE_168h` tái lập / CSV (giờ) | Mẫu SHAP (`n`) | `base_value` (giờ) | Sai lệch cộng lớn nhất (giờ) | Kết luận tính cộng (`< 1e-4`h) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`B0` (Baseline)** | `00_baseline_b0_CatBoost_fold3.cbm` | 20 | 3,482,238 | `104.7367` / `104.7367` | `23.5878` / `23.5878` | 3,000 | 64.8096 | `1.3e-5` (`0.000013`) | **ĐẠT (`True`)** |
| **`M3 EXP6_ALL`** | `m3_features_exp6_all_CatBoost_fold3.cbm` | 40 | 3,482,238 | `101.1748` / `101.1748` | `22.3850` / `22.3850` | 3,000 | 64.8096 | `2.4e-5` (`0.000024`) | **ĐẠT (`True`)** |
| **`M4 RTMA_32`** | `m4_rtma_rtma_32_CatBoost_fold3.cbm` | 32 | 3,482,238 | `103.8242` / `103.8242` | `23.2659` / `23.2659` | 3,000 | 64.8096 | `3.0e-5` (`0.000030`) | **ĐẠT (`True`)** |

*Nguồn:* [`buoc5_shap_outputs/shap_additivity_check.csv`](buoc5_shap_outputs/shap_additivity_check.csv) (đối chiếu khớp trong dung sai với `05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/results/00_baseline_b0_folds.csv`, `m3_features_exp6_all_folds.csv` và `05_Output_Cac_Notebook/08_Runner_Song_Song_2_M4_M5_M6_M7/results/m4_rtma_rtma_32_folds.csv`).

---

## 5.Z.2. Phân tích SHAP cho cấu hình Baseline `B0 + CatBoost` (`20` đặc trưng)

- **Thứ hạng đóng góp nổi bật** (nguồn: [`shap_feature_ranking_b0_catboost_fold3.csv`](buoc5_shap_outputs/shap_feature_ranking_b0_catboost_fold3.csv), hình Bar [`shap_summary_bar_b0_catboost_fold3.png`](buoc5_shap_outputs/shap_summary_bar_b0_catboost_fold3.png) và Beeswarm [`shap_beeswarm_b0_catboost_fold3.png`](buoc5_shap_outputs/shap_beeswarm_b0_catboost_fold3.png)):
  - **`Dist_To_Berth_NM` đứng hạng 1/20** với `mean |SHAP| = 50.4852` giờ (~`50.49` giờ), bỏ xa toàn bộ các đặc trưng còn lại (`berth_lon` hạng 2 đạt `5.6314` giờ, `draft` hạng 3 đạt `5.2620` giờ, `longitude` hạng 4 đạt `4.3668` giờ).
  - **`sog` đứng hạng 5/20** với `mean |SHAP| = 4.1707` giờ (~`4.17` giờ).
- **Diễn giải chiều tác động từ Beeswarm `B0`:**
  - Với **`Dist_To_Berth_NM`**, phân tách màu rất đơn điệu: các mẫu có cự ly nhỏ (màu xanh) mang giá trị SHAP âm mạnh (kéo dự báo `Target_Hours` giảm xuống dưới `base_value = 64.81` giờ, tới khoảng `-90` giờ), trong khi các mẫu ở xa cảng (màu đỏ) đẩy dự báo tăng mạnh sang phía dương (vượt `+300` đến `+400` giờ ở các điểm cực trị).
  - Với **`sog`**, chiều tác động ngược lại và phù hợp trực giác vật lý: vận tốc cao (màu đỏ) chủ yếu tạo SHAP âm (kéo thời gian dự báo giảm xuống tới khoảng `-85` giờ), còn vận tốc thấp (màu xanh) nằm về phía SHAP dương (kéo dài thời gian dự báo đến bến).

---

## 5.Z.3. Phân tích SHAP cho cấu hình `M3 EXP6_ALL + CatBoost` (`40` đặc trưng)

- **Hiệu năng MAE trên toàn tập Eval `Fold 3 (Q4)`:** Bổ sung `20` biến tương tác M3 giúp `CatBoost` giảm `MAE LE_168h` từ `23.5878` giờ (`B0`) xuống `22.3850` giờ (giảm **`1.2027` giờ**, ~`1.20` giờ trên `2,794,859` dòng) và giảm `MAE All` từ `104.7367` giờ xuống `101.1748` giờ (giảm `3.5619` giờ trên `3,482,238` dòng).
- **Cấu trúc đóng góp SHAP trên `3,000` mẫu cân bằng `LE_168h`** (nguồn: [`shap_feature_ranking_m3_exp6_all_catboost_fold3.csv`](buoc5_shap_outputs/shap_feature_ranking_m3_exp6_all_catboost_fold3.csv), hình Bar [`shap_summary_bar_m3_exp6_all_catboost_fold3.png`](buoc5_shap_outputs/shap_summary_bar_m3_exp6_all_catboost_fold3.png) và Beeswarm [`shap_beeswarm_m3_exp6_all_catboost_fold3.png`](buoc5_shap_outputs/shap_beeswarm_m3_exp6_all_catboost_fold3.png)):
  - **Ba đặc trưng dẫn đầu:** `log_dist_to_berth` (hạng 1, `21.4739` giờ), `Dist_To_Berth_NM` (hạng 2, `15.2800` giờ) và `eta_kinematic_hours` (hạng 3, `7.5623` giờ). Ngay sau đó là `eta_closing_hours` (hạng 4, `7.2017` giờ), `block_draft_ratio` (hạng 5, `4.4457` giờ) và `v_closing` (hạng 7, `4.0996` giờ).
  - **Diễn giải hướng từ Beeswarm `M3`:** Khi có các biến tương tác M3, gánh nặng dự báo không còn dồn đơn độc vào `Dist_To_Berth_NM` (`50.49` giờ ở `B0` giảm xuống `15.28` giờ ở `M3`) mà được phân bổ sang các đặc trưng phi tuyến và động học hướng bến: `log_dist_to_berth`, `eta_kinematic_hours` và `eta_closing_hours` đều cho chiều tác động thuận (giá trị cao màu đỏ đẩy SHAP dương, giá trị thấp màu xanh kéo SHAP âm), còn `v_closing` cho chiều ngược (vận tốc tiến thẳng vào cảng lớn màu đỏ kéo SHAP âm, rút ngắn dự báo; ngược lại `v_closing` thấp màu xanh đẩy SHAP dương).

---

## 5.Z.4. Phân tích SHAP cho cấu hình `M4 RTMA_32 + CatBoost` (`32` đặc trưng)

- **Hiệu năng MAE trên toàn tập Eval `Fold 3 (Q4)`:** Bổ sung `12` biến thời tiết NOAA RTMA giúp `CatBoost` giảm `MAE All` từ `104.7367` giờ xuống `103.8242` giờ (`-0.9125` giờ) và `MAE LE_168h` từ `23.5878` giờ xuống `23.2659` giờ (`-0.3219` giờ).
- **Vị trí các biến RTMA trên `3,000` mẫu cân bằng `LE_168h`** (nguồn: [`shap_feature_ranking_m4_rtma32_catboost_fold3.csv`](buoc5_shap_outputs/shap_feature_ranking_m4_rtma32_catboost_fold3.csv), hình Bar [`shap_summary_bar_m4_rtma32_catboost_fold3.png`](buoc5_shap_outputs/shap_summary_bar_m4_rtma32_catboost_fold3.png) và Beeswarm [`shap_beeswarm_m4_rtma32_catboost_fold3.png`](buoc5_shap_outputs/shap_beeswarm_m4_rtma32_catboost_fold3.png)):
  - Toàn bộ top 15 trên hình Bar và Beeswarm của `M4` vẫn là các biến hình học/quỹ đạo gốc (`Dist_To_Berth_NM` hạng 1 đạt `51.6256` giờ, `berth_lon` hạng 2 đạt `5.8192` giờ, `draft` hạng 3 đạt `4.5948` giờ, `sog` hạng 8 đạt `3.4969` giờ); **không có biến RTMA nào lọt vào top 15**.
  - Biến thời tiết có `mean |SHAP|` lớn nhất là **`rtma_DPT_C` (nhiệt độ điểm sương)** ở **hạng `16/32`** với `1.2748` giờ (~`1.27` giờ), tiếp theo là `rtma_TMP_C`, `rtma_PRES_hpa` và `rtma_headwind_knots` (Bảng 5.SHAP.2). Điều này nhất quán với mức cải thiện biên vừa phải của `CatBoost` khi chỉ cộng thêm thời tiết trên mẫu `LE_168h` Q4: tín hiệu khí tượng đóng vai trò tinh chỉnh phụ trợ sau nhóm cự ly, vị trí cảng và tốc độ tàu.

#### Bảng 5.SHAP.2: Các biến thời tiết RTMA đứng đầu trong `M4 RTMA_32 + CatBoost` (`3,000` mẫu cân bằng `LE_168h`, Fold 3 / Q4)

| Hạng (`/32`) | Tên biến RTMA | Ý nghĩa vật lý | `mean |SHAP|` (giờ) | `mean SHAP` (giờ) | `std SHAP` (giờ) |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **16** | `rtma_DPT_C` | Nhiệt độ điểm sương 2 m | **1.2748** | +0.4781 | 2.0057 |
| 17 | `rtma_TMP_C` | Nhiệt độ không khí 2 m | 0.9279 | +0.2581 | 1.4455 |
| 19 | `rtma_PRES_hpa` | Áp suất khí quyển bề mặt | 0.6934 | -0.0294 | 1.1884 |
| 21 | `rtma_headwind_knots` | Gió cản dọc hướng mũi tàu | 0.4618 | -0.0175 | 0.7069 |
| 23 | `rtma_wdir_cos` | Thành phần cos hướng gió | 0.3314 | -0.0791 | 0.4995 |
| 24 | `rtma_WIND_knots` | Tốc độ gió duy trì 10 m | 0.1561 | -0.0139 | 0.2081 |

*Nguồn:* [`buoc5_shap_outputs/shap_feature_ranking_m4_rtma32_catboost_fold3.csv`](buoc5_shap_outputs/shap_feature_ranking_m4_rtma32_catboost_fold3.csv).

---

## 5.Z.5. Lưu ý diễn giải học thuật
- Giá trị SHAP trong mục này định lượng **đóng góp của từng đặc trưng vào đầu ra dự báo `Target_Hours` của mô hình CatBoost** trên `3,000` mẫu phân tầng cân bằng trong `LE_168h` của `Fold 3 (Q4)`. Kết quả không được diễn giải là quan hệ nhân quả vật lý độc lập ngoài phạm vi dữ liệu và mô hình khảo sát.
- Liên kết đầy đủ tới các tệp PDF vector (phục vụ chèn báo cáo Word/LaTeX và Slide):
  - B0: [`shap_summary_bar_b0_catboost_fold3.pdf`](buoc5_shap_outputs/shap_summary_bar_b0_catboost_fold3.pdf), [`shap_beeswarm_b0_catboost_fold3.pdf`](buoc5_shap_outputs/shap_beeswarm_b0_catboost_fold3.pdf)
  - M3: [`shap_summary_bar_m3_exp6_all_catboost_fold3.pdf`](buoc5_shap_outputs/shap_summary_bar_m3_exp6_all_catboost_fold3.pdf), [`shap_beeswarm_m3_exp6_all_catboost_fold3.pdf`](buoc5_shap_outputs/shap_beeswarm_m3_exp6_all_catboost_fold3.pdf)
  - M4: [`shap_summary_bar_m4_rtma32_catboost_fold3.pdf`](buoc5_shap_outputs/shap_summary_bar_m4_rtma32_catboost_fold3.pdf), [`shap_beeswarm_m4_rtma32_catboost_fold3.pdf`](buoc5_shap_outputs/shap_beeswarm_m4_rtma32_catboost_fold3.pdf)
