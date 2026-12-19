# TV04 cập nhật kết quả RTMA Q1-Q4 (Đợt ưu tiên 1 & 2)

[Đối chiếu RTMA Q1-Q4 (PR #40 / 0d54634 và PR #42 / 5bf548d)](../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

## TV05 và TV06 - Chương 5

Dùng bản gộp `Chuong_05_M1_M2_M4_M8_SHAP.docx` hoặc `Chuong_05_M1_M2_M4_M8_SHAP.md` (không lấy hai tệp lẻ lưu trữ cũ `buoc3_chuong5_m1_m2.md` và `buoc5_shap/buoc5_chuong5_shap.md`). Bảng 5.2, 5.3 và 5.7 ghi rõ mốc nguồn pre-RTMA 2026-12-10 (`benchmark_5horizons`, M1/M2/M8 không dùng RTMA). Bảng 5.4 và 5.5 cập nhật đầy đủ sau RTMA Q1-Q4: với CatBoost, C2 đạt MAE toàn tập 106,611 giờ và WAPE 71,971%; C3 đạt MAE 21,038 giờ trong 168 giờ cuối; với XGBoost, C3 đạt 20,945 giờ trong 168 giờ cuối. Thứ hạng SHAP Fold 3, seed 42 giữ nguyên (`max |delta mean_abs_shap| = 2,63e-11`).

## TV07 - Phần 4

AccTEMPO V2_Enriched_M3_M4 đạt M1 trung bình 0,8188 +/- 0,0011, tăng 0,0494 so với bản cũ (0,7694) và cao hơn V1_Prep27_Clean (0,8144). Dùng hình `fig8_acctempo_diagnostic_plane.png` mới đã đồng bộ từ PR #40.

## TV07 - Phần 6

Hình `fig3.png` tách bạch hoàn toàn hai nguồn (không trộn số `benchmark_5horizons` pre-RTMA 2026-12-10 với bảng `09_/10_` mới): bảng nhiệt 5 khoảng giữ nguyên 100% nguồn `benchmark_5horizons_mean_std.csv` (pre-RTMA 2026-12-10, đánh dấu `(*)` cho M4, C2, C3), còn phần đối chiếu sau RTMA Q1-Q4 của M4, C1, C2, C3 đặt tách riêng ở đáy hình theo cùng nguồn `09_/10_` và `combined_3seed_mean_std.csv` (PR #40 / `0d54634`). Hình `fig3_delta_ablation_m1_m7.png` là bản cột 2 tầng (`All` và `<=168h`) sau RTMA Q1-Q4 gốc của nhóm.

Đợt 24 sau RTMA Q1-Q4 (78 cấu hình): CatBoost trộn theo mức bất đồng (`cat_tpe_disagreement_grouped_mix`) dẫn đầu Fold 1 và 2 với MAE gộp `<=168h` lần lượt 19,840 và 18,788 giờ (Fold 3 đạt 19,702 giờ). XGBoost trộn hai checkpoint (`xgb_tpe_two_checkpoint`) dẫn đầu Fold 3 với 19,679 giờ. Trong nhóm 1-checkpoint `macro_hours`, XGBoost sau TPE đạt 19,988, 19,384 và 19,989 giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Đợt 27 Demo sau RTMA Q1-Q4: `CatBoost | quantile_log` có MAE gộp trong 168 giờ cuối lần lượt 20,869, 19,696 và 20,272 giờ theo Fold 1, 2 và 3 (`0-24h`: 4,139, 3,383 và 3,295 giờ).

Đợt ưu tiên 2 (PR #42 / `f15adaa` / `5bf548d`, đã chạy lại hoàn tất trên RTMA Q1-Q4 với 100,00% khớp nhóm hợp lệ và 0 sai lệch `eval_sha256`, gồm Đợt 16 54/54 thư mục, Đợt 25 87/87 notebook và Đợt 26 99/99 notebook + 1.836 dòng offline):
- Tóm lược Đợt 25: `pooled_hours` tiệm cận `macro_hours`; lịch sử AIS 3 giờ (`hist3h`) cải thiện nhẹ `mae_log` cho GBDT (`CatBoost` 21,675 / 20,246 / 20,749 giờ; `LightGBM` 21,641 / 20,568 / 20,771 giờ theo Fold 1/2/3); `physical` (25,078-29,739 giờ) và `ordinal` (20,704-24,631 giờ) đều tăng sai số và đặt ở Phụ lục.
- Tóm lược Đợt 26 (đối chiếu mở rộng cho TV07): trên đủ 7 mô hình, `quantile_log` vượt `c3_mae_log` (`CatBoost` Fold 2 đạt 19,696 giờ, `LightGBM` 19,737 giờ, `TFT` 20,294 giờ) và `rf_blend_by_pred` cải thiện nhóm học sâu (`TFT` Fold 2 đạt 19,586 giờ), nhưng không cấu hình nào vượt qua cấu hình TPE dẫn đầu Đợt 24. Các hướng `cal_*`, `weighted`, `soft_gate` và `ols_full` (100,851-152,607 giờ) đều kém hơn trên cả 7 mô hình và đặt ở Phụ lục.

Bảng `time_group_4horizons_fold3_seed42.csv` gộp khoảng 24-72 giờ, chỉ dùng để đối chiếu riêng Q4 (Fold 3, seed 42).
