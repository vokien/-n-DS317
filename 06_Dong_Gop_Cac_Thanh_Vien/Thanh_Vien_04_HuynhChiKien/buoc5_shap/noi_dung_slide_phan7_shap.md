# NỘI DUNG BÀN GIAO CHO SLIDE PHẦN 7: GIẢI THÍCH MÔ HÌNH XAI (TREE SHAP)

- **Người cung cấp:** Huỳnh Chí Kiên (MSSV: `24520880`)
- **Người nhận tích hợp Slide:** Trần Hồng Lĩnh (Chủ trì 10 phần Slide)
- **Nguồn số liệu xác minh:** [`buoc5_shap_outputs/shap_additivity_check.csv`](buoc5_shap_outputs/shap_additivity_check.csv) và 3 tệp `shap_feature_ranking_*.csv`

---

## 1. Tiêu đề Slide gợi ý
**Giải thích Mô hình Dự báo ETA bằng Tree SHAP (CatBoost - Fold 3 / Q4)**

---

## 2. Ba ý chính trình bày trên Slide

1. **Nền tảng vật lý nhất quán ở Baseline (`B0`, `20` đặc trưng):**
   - `Dist_To_Berth_NM` dẫn đầu tuyệt đối (`mean |SHAP| = 50.49` giờ): cự ly xa đẩy dự báo tăng mạnh, cự ly gần kéo dự báo giảm sâu.
   - `sog` đứng hạng `5/20` (`4.17` giờ) với chiều ngược lại: tàu chạy nhanh (đỏ) kéo giảm thời gian dự báo còn lại.
2. **Biến tương tác động học M3 (`EXP6_ALL`, `40` đặc trưng) phân bổ lại tín hiệu và hạ sai số:**
   - Ba biến dẫn đầu là `log_dist_to_berth` (`21.47` giờ), `Dist_To_Berth_NM` (`15.28` giờ) và `eta_kinematic_hours` (`7.56` giờ), tiếp theo là `eta_closing_hours` (`7.20` giờ) và `v_closing` (`4.10` giờ).
   - Trên toàn tập Eval `Q4`, `M3 EXP6_ALL` giúp `CatBoost` giảm `MAE LE_168h` khoảng **`1.20` giờ** (`23.59h -> 22.39h`) và `MAE All` giảm `3.56` giờ (`104.74h -> 101.17h`).
3. **Biến thời tiết RTMA (`M4 RTMA_32`, `32` đặc trưng) đóng vai trò tinh chỉnh phụ trợ ngoài Top 15:**
   - Trên `Q4` (độ phủ RTMA `100%`), `MAE All` giảm `0.91` giờ (`104.74h -> 103.82h`), `LE_168h` giảm `0.32` giờ (`23.59h -> 23.27h`).
   - Biến thời tiết mạnh nhất là **`rtma_DPT_C` (điểm sương)** ở hạng **`16/32`** (`1.27` giờ), theo sau là `rtma_TMP_C` (`0.93` giờ, hạng 17), `rtma_PRES_hpa` (`0.69` giờ, hạng 19) và `rtma_headwind_knots` (`0.46` giờ, hạng 21).

---

## 3. Hình PDF khuyên dùng & Bảng nhỏ cho M4

- **Ưu tiên 2 hình Beeswarm đặt cạnh nhau (trái: B0, phải: M3):**
  1. [`buoc5_shap_outputs/shap_beeswarm_b0_catboost_fold3.pdf`](buoc5_shap_outputs/shap_beeswarm_b0_catboost_fold3.pdf) *(hoặc bản PNG `300 DPI` cùng tên)*
  2. [`buoc5_shap_outputs/shap_beeswarm_m3_exp6_all_catboost_fold3.pdf`](buoc5_shap_outputs/shap_beeswarm_m3_exp6_all_catboost_fold3.pdf) *(hoặc bản PNG `300 DPI` cùng tên)*
- **Với M4 (vì biến RTMA nằm ngoài Top 15 trên hình):** Dùng hộp tóm tắt 1 dòng hoặc bảng nhỏ 4 dòng đặt ở góc dưới slide thay vì chèn thêm hình thứ 3 gây rối:

| Biến thời tiết RTMA (M4) | Hạng (`/32`) | `mean |SHAP|` (giờ) |
| :--- | :---: | :---: |
| `rtma_DPT_C` (Điểm sương) | 16 | 1.27 |
| `rtma_TMP_C` (Nhiệt độ) | 17 | 0.93 |
| `rtma_PRES_hpa` (Áp suất) | 19 | 0.69 |
| `rtma_headwind_knots` (Gió cản) | 21 | 0.46 |

---

## 4. Chú thích chân Slide (Footnote bắt buộc)
`Tree SHAP gốc của CatBoost (target_mode = raw, đơn vị: giờ) trên Fold 3 (Q4, Blind Test), 3,000 mẫu phân tầng cân bằng trong LE_168h (1,000 mẫu mỗi nhóm <24h, 24-72h, 72-168h; seed=42). Kiểm tra tính cộng đạt cho cả 3 cấu hình (sai lệch tối đa <= 3.0e-5 giờ). MAE báo cáo tính trên toàn tập Eval Q4 (3,482,238 dòng All; 2,794,859 dòng LE_168h).`
