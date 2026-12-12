# NỘI DUNG BÀN GIAO CHO SLIDE PHẦN 7: GIẢI THÍCH MÔ HÌNH XAI (TREE SHAP ~3.48M DÒNG)

- **Người cung cấp:** Huỳnh Chí Kiên (MSSV: `24520880`)
- **Người nhận tích hợp Slide:** Trần Hồng Lĩnh (Chủ trì 10 phần Slide)
- **Nguồn số liệu xác minh:** [`11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/shap_additivity_check_all12_2models.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/shap_additivity_check_all12_2models.csv) (`24/24` lượt trên toàn tập Eval Fold 3).

## 1. Ba Ý Chính Trình Bày Trên Slide
1. **Quy mô kiểm chứng toàn tập (không còn mẫu con):** Chạy TreeSHAP cho cả `CatBoost` và `XGBoost` trên toàn bộ **`3,482,238` dòng (`B0..M8`) / `3,477,993` dòng (`C1..C3`)** Eval Fold 3 (Q4). `CatBoost` đạt cộng tính `< 3.30e-12` trên `12/12` cấu hình; `XGBoost log1p` đạt `< 1.79e-5` (`3/3`).
2. **Định luật vật lý chuyển dịch từ cự ly thô (`B0`) sang đặc trưng động học & chuỗi quá khứ (`M3`/`M8`/`C2`):**
   - Ở `B0 CatBoost`, `Dist_To_Berth_NM` chiếm áp đảo (`53.96h`), theo sau là `berth_lon` (`8.68h`) và `draft` (`5.85h`).
   - Khi sang `C2_Plus_M4_M8 CatBoost` (`57` feats), tín hiệu được chia sẻ hợp lý sang `Dist_To_Berth_NM` (`22.02h`), `log_dist_to_berth` (`14.25h`) và `eta_kinematic_prior` (`8.40h`).
3. **Thang `log1p` trên `C3_Full_Log1p XGBoost` tập trung chính xác vào hành trình gần-trung hạn (`LE_168h`):**
   - Các biến `Dist_To_Berth_NM` (`0.386`), `eta_kinematic_prior` (`0.285`) và `log_dist_to_berth` (`0.280`) dẫn đầu đóng góp, đưa `LE_168h MAE` Fold 3 của `C3 XGBoost` xuống **`20.7978h`**.

## 2. Hình Vector PDF (`300 DPI`) Khuyên Dùng
- `shap_beeswarm_B0_catboost.pdf` vs `shap_beeswarm_C2_catboost.pdf` & `shap_summary_bar_C3_xgboost.pdf` (lưu tại [`buoc5_shap_outputs/`](buoc5_shap_outputs/)).
