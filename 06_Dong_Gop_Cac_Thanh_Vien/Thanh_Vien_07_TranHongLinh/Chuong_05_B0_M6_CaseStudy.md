# CHƯƠNG 5 (BẢN THẢO TV07): KẾT QUẢ BASELINE B0, MODULE M6 VÀ PHÂN TÍCH LỖI CASE STUDY 5 KHOẢNG RỜI

- **Thành viên biên soạn:** Trần Hồng Lĩnh (MSSV: `24520970`, TV07)
- **Mục đích bàn giao:** Gửi TV05 (Nguyễn Hữu Bảo Lộc) ghép trực tiếp vào Chương 5 Báo cáo Đồ án Cuối kỳ (`01_BaoCao/`).
- **Nguồn chân lý đối chiếu:** `baseline_v2_master_summary_mean_std.csv`, `m6_v2_master_summary_mean_std.csv`, `wape_mase_summary_3seeds.csv`, `stability_9runs_fold_seed_3seeds.csv`, `benchmark_5horizons_mean_std.csv`, `benchmark_5horizons_all_runs.csv`, `wilcoxon_summary_9runs_35variants.csv`, `benchmark_5horizons_wilcoxon_holm.csv`, `shap_feature_ranking_all12_2models.csv`, `error_analysis_case_studies_3seeds_fold3.csv` và `So_Sanh_Truoc_Sau_RTMA_q1_q4.md` (sau cập nhật RTMA `q1..q4`, PR #40 / commit `0d54634`).
- **Quy ước nhất quán:** Toàn bộ bảng dùng hệ 5 khoảng rời (`H1_LE_24h`, `H2a_24_48h`, `H2b_48_72h`, `H3_72_168h`, `H4_GT_168h`) kèm 3 tầng tổng (`All`, `LE_168h`, `GT_168h`); 100% định danh tàu sử dụng mã bút danh hóa `Vessel_Hash_ID`; 0 ký tự gạch ngang en/em dash (chỉ dùng `-` ASCII).


## 5.1. Kết quả mô hình cơ sở Baseline B0 trên 7 mô hình (Engine v2.1 - 3 Seeds)

Mốc chuẩn cơ sở Baseline B0 huấn luyện toàn bộ 7 kiến trúc học máy và học sâu (XGBoost, CatBoost, LightGBM, Bi-LSTM, ST-GNN, PatchTST, TFT) trên 20 đặc trưng AIS thuần từ tập PREP_27, đánh giá nghiêm ngặt theo giao thức Expanding Window 3 Folds x 3 Seeds [42, 100, 999] (tổng 63 lượt chạy độc lập). Do Baseline B0 không sử dụng biến thời tiết NOAA RTMA, toàn bộ chỉ số B0 giữ nguyên tính nhất quán tuyệt đối trước và sau đợt đồng bộ RTMA q1..q4. Bảng 5.1 tổng hợp hiệu năng toàn tập (All) và khung điều phối (LE_168h), bao gồm cả độ đo chuẩn hóa theo quy mô WAPE, MASE và độ biến thiên qua 9 lượt chạy.


**Bảng 5.1. Tổng hợp hiệu năng Baseline B0 (20 đặc trưng AIS) trên 7 mô hình (3 Seeds x 3 Folds)**

| Mô hình | MAE All (h) | WAPE All | MASE All | R2 All | LE_168h MAE | WAPE LE168 | MASE LE168 | Underpred | Std 9 lượt (All/LE) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| XGBoost | 109.1404 +/- 3.1548 | 73.68% | 0.8385 | 0.0239 | 24.2287 +/- 0.3602 | 54.94% | 0.7690 | 51.02% | 6.16 / 0.94 |
| CatBoost | 109.2108 +/- 3.7896 | 73.73% | 0.8391 | 0.0275 | 24.4361 +/- 0.2830 | 55.41% | 0.7755 | 51.36% | 6.91 / 1.00 |
| LightGBM | 109.2787 +/- 3.4220 | 73.77% | 0.8396 | 0.0207 | 24.3099 +/- 0.2588 | 55.13% | 0.7715 | 50.21% | 6.50 / 0.99 |
| Bi-LSTM | 110.2456 +/- 3.6418 | 74.42% | 0.8470 | 0.0062 | 24.2674 +/- 0.3701 | 55.03% | 0.7702 | 55.93% | 6.37 / 0.95 |
| ST-GNN | 110.3789 +/- 3.0587 | 74.51% | 0.8480 | 0.0159 | 24.8272 +/- 0.7269 | 56.30% | 0.7879 | 54.21% | 6.03 / 1.23 |
| PatchTST | 110.8157 +/- 3.7863 | 74.81% | 0.8514 | -0.0002 | 24.5884 +/- 0.5270 | 55.76% | 0.7804 | 64.94% | 5.83 / 1.10 |
| TFT | 110.8330 +/- 3.7653 | 74.82% | 0.8515 | 0.0025 | 24.4106 +/- 0.5648 | 55.36% | 0.7747 | 57.49% | 6.17 / 1.06 |

*Nguồn: baseline_v2_master_summary_mean_std.csv, wape_mase_summary_3seeds.csv và stability_9runs_fold_seed_3seeds.csv (Engine v2.1, 3 Seeds x 3 Folds). Cột MAE trình bày Mean +/- Std giữa 3 seeds; cột Std 9 lượt đo độ lệch chuẩn gộp trên 9 cặp (fold, seed).*


**Bảng 5.2. Phân rã sai số MAE (giờ) của Baseline B0 theo 5 khoảng rời trên 7 mô hình**

| Mô hình | H1 [0,24]h | H2a (24,48]h | H2b (48,72]h | H3 (72,168]h | H4 >168h | LE_168h | All |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| XGBoost | 6.6445 | 17.2808 | 29.7068 | 61.9647 | 430.12 | 24.3093 | 109.3237 |
| CatBoost | 6.9561 | 17.2606 | 30.0602 | 61.4839 | 430.08 | 24.3801 | 109.3752 |
| LightGBM | 6.8220 | 17.1432 | 29.6244 | 61.6893 | 429.66 | 24.2795 | 109.2057 |
| Bi-LSTM | 6.2653 | 17.3672 | 29.6070 | 62.4848 | 434.62 | 24.2674 | 110.2456 |
| ST-GNN | 7.3420 | 17.9281 | 30.3035 | 61.8576 | 433.13 | 24.8272 | 110.3789 |
| PatchTST | 5.9706 | 17.7022 | 30.3765 | 63.6809 | 436.18 | 24.5884 | 110.8156 |
| TFT | 6.4880 | 16.9027 | 30.7059 | 62.4746 | 436.84 | 24.4107 | 110.8330 |

*Nguồn: benchmark_5horizons_mean_std.csv (trung bình 9 lượt chạy = 3 Seeds x 3 Folds, sinh ngày 2026-12-10; Baseline B0 không sử dụng RTMA nên không bị ảnh hưởng bởi đợt vá RTMA q1..q4).*


### 5.1.1. Bàn luận hiệu năng Baseline B0 và cơ sở thiết kế các module cải tiến

- **Ưu thế rõ rệt của nhóm cây tăng cường gradient (GBDT) trên dữ liệu bảng AIS:** Cả 3 mô hình GBDT đều dẫn đầu trên toàn tập All với MAE dao động 109.14h - 109.28h (WAPE 73.68% - 73.77%, MASE 0.8385 - 0.8396), vượt nhóm 4 mô hình học sâu (110.25h - 110.83h) hơn 1.0 - 1.7 giờ. XGBoost đạt MAE All thấp nhất (109.1404 +/- 3.1548h) và MAE LE_168h thấp nhất (24.2287 +/- 0.3602h, WAPE 54.94%, MASE 0.7690), trong khi CatBoost đạt hệ số xác định cao nhất ở cả tầng All (R2 = 0.0275) lẫn tầng LE_168h (R2 = 0.0576) và chi phí bất đối xứng thấp nhất (AsymCost = 176,153.90).
- **Hiệu năng cạnh tranh ở cận cảng nhưng bất ổn về thiên lệch của nhóm Deep Learning:** Tại khoảng cận cảng H1_LE_24h, PatchTST (5.9706h) và Bi-LSTM (6.2653h) đạt MAE rất cạnh tranh so với GBDT (6.64h - 6.96h), nhưng lại hứng chịu tỷ lệ dự báo sớm rất cao (PatchTST Underpred = 64.94%, TFT = 57.49%, Bi-LSTM = 55.93%) và sai số đuôi dài H4_GT_168h lớn hơn (434.6h - 436.8h), kéo AsymCost toàn tập lên 179,910 - 181,191.
- **Ba nút thắt cốt lõi cần giải quyết từ mốc B0:** (1) Sai số tăng vọt theo cấp số nhân từ H1 (6.0 - 7.3h) qua H2a (~17.3h), H2b (~30.0h), H3 (~62.0h) tới H4 (~430 - 437h), cho thấy cần kỹ thuật đặc trưng động học (M3), biến đổi mục tiêu log1p (M5) và kết hợp C3; (2) Tỷ lệ dự báo sớm > 50% trên 7/7 mô hình ở hàm mất mát đối xứng tạo rủi ro chi phí cầu bến cao, đặt ra yêu cầu khảo sát hàm mất mát bất đối xứng M6; (3) Độ rộng dải tin cậy toàn cục trên B0 còn quá lớn (>1,028h), đòi hỏi lớp hiệu chuẩn Conformal thích nghi M7 và M7+.

## 5.2. Kết quả thực nghiệm Module M6 - Hàm mất mát bất đối xứng (Asymmetric Loss)

Module M6 đánh giá tác động của việc phạt nặng lỗi dự báo sớm (Underprediction) hơn lỗi dự báo trễ (Overprediction) thông qua 6 mức hệ số phạt alpha thuộc {0.0 (V0c), 0.5 (A0.5), 1.0 (V1), 1.5 (V2), 2.0 (A2.0), 2.5 (V3)} trên đầy đủ 7 mô hình x 3 Seeds x 3 Folds (378 lượt chạy) theo chuẩn Engine v2.1 Zero-Leakage (đã vá eval_metric = loss_fn cho CatBoost Expectile và metric = None cho LightGBM custom objective). Do M6 chạy thuần trên 20 đặc trưng AIS nền (không ghép RTMA), toàn bộ kết quả dưới đây giữ nguyên sau đợt vá RTMA q1..q4.


**Bảng 5.3. Xu hướng dịch chuyển chỉ số theo 6 mức phạt alpha trên 3 mô hình tiêu biểu (ST-GNN, CatBoost, XGBoost)**

| Biến thể | Mô hình | MAE All (h) | R2 All | Underpred (%) | AsymCost (w=2.5) | LE_168h MAE |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| V0c_a0.0 | ST-GNN | 110.5745 +/- 3.1583 | 0.0163 | 53.65% | 177,833.71 | 25.2283 |
| V0c_a0.0 | CatBoost | 109.9296 +/- 3.6107 | 0.0209 | 49.91% | 177,348.21 | 24.7283 |
| V0c_a0.0 | XGBoost | 109.5498 +/- 3.5342 | 0.0200 | 49.77% | 177,510.08 | 24.2881 |
| A0.5_a0.5 | ST-GNN | 110.5061 +/- 2.7965 | 0.0313 | 50.80% | 174,624.01 | 26.7078 |
| A0.5_a0.5 | CatBoost | 110.4870 +/- 4.2195 | 0.0306 | 46.42% | 175,279.24 | 26.5232 |
| A0.5_a0.5 | XGBoost | 109.9258 +/- 3.4920 | 0.0275 | 47.44% | 175,894.92 | 25.6061 |
| V1_a1.0 | ST-GNN | 111.2409 +/- 2.7906 | 0.0383 | 47.65% | 173,067.55 | 28.3940 |
| V1_a1.0 | CatBoost | 111.0500 +/- 3.6220 | 0.0387 | 44.49% | 173,512.87 | 28.0683 |
| V1_a1.0 | XGBoost | 110.1358 +/- 3.9064 | 0.0356 | 45.73% | 174,200.80 | 26.7069 |
| V2_a1.5 | ST-GNN | 111.4314 +/- 2.8104 | 0.0480 | 46.60% | 170,964.44 | 29.4896 |
| V2_a1.5 | CatBoost | 111.4900 +/- 4.4487 | 0.0455 | 42.94% | 172,053.78 | 29.3588 |
| V2_a1.5 | XGBoost | 110.4087 +/- 3.8383 | 0.0406 | 44.81% | 173,146.21 | 27.5915 |
| A2.0_a2.0 | ST-GNN | 111.8639 +/- 2.7180 | 0.0522 | 44.95% | 169,921.65 | 30.5143 |
| A2.0_a2.0 | CatBoost | 111.9703 +/- 3.9836 | 0.0517 | 41.92% | 170,702.08 | 30.5879 |
| A2.0_a2.0 | XGBoost | 110.8348 +/- 3.8547 | 0.0430 | 43.90% | 172,599.98 | 28.4385 |
| V3_a2.5 | ST-GNN | 112.3245 +/- 2.5749 | 0.0571 | 42.78% | 168,766.84 | 31.6735 |
| V3_a2.5 | CatBoost | 112.6077 +/- 4.3473 | 0.0557 | 40.73% | 169,712.74 | 31.8392 |
| V3_a2.5 | XGBoost | 111.2395 +/- 3.7487 | 0.0470 | 42.61% | 171,663.27 | 29.4090 |

*Nguồn: m6_v2_master_summary_mean_std.csv (Trung bình 3 Seeds x 3 Folds; bảng đầy đủ cả 42 cấu hình được lưu tại Bao_cao_Thuc_nghiem_Module_M6.docx và Phụ lục).*


**Bảng 5.4. Đối chiếu toàn bộ 7 mô hình giữa V0c_a0.0 (đối xứng) và V3_a2.5 (phạt nặng) theo 5 khoảng rời**

| Biến thể | Mô hình | H1 [0,24]h | H2a (24,48]h | H2b (48,72]h | H3 (72,168]h | H4 >168h | AsymCost All |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| V0c_a0.0 | ST-GNN | 7.64 (27.6%) | 18.88 (43.3%) | 31.22 (53.5%) | 61.69 (67.1%) | 432.5 (92.8%) | 177,834 |
| V0c_a0.0 | CatBoost | 7.18 (20.6%) | 17.54 (39.1%) | 30.60 (52.6%) | 62.01 (63.7%) | 431.3 (92.6%) | 177,348 |
| V0c_a0.0 | TFT | 7.86 (30.0%) | 18.17 (43.2%) | 32.10 (53.4%) | 64.48 (65.6%) | 430.9 (92.6%) | 177,510 |
| V0c_a0.0 | Bi-LSTM | 6.69 (26.3%) | 17.48 (43.1%) | 29.74 (56.0%) | 62.96 (69.6%) | 433.1 (92.1%) | 178,613 |
| V0c_a0.0 | XGBoost | 6.98 (19.2%) | 17.26 (38.8%) | 29.73 (53.1%) | 61.53 (64.5%) | 431.2 (92.5%) | 177,544 |
| V0c_a0.0 | LightGBM | 7.04 (19.3%) | 17.19 (38.9%) | 29.82 (53.3%) | 61.70 (64.9%) | 430.6 (92.4%) | 177,620 |
| V0c_a0.0 | PatchTST | 6.61 (64.1%) | 18.24 (54.8%) | 31.63 (62.7%) | 65.38 (71.3%) | 436.1 (92.1%) | 180,916 |
| V3_a2.5 | ST-GNN | 12.76 (14.6%) | 26.59 (29.3%) | 39.78 (41.3%) | 68.12 (56.4%) | 416.6 (88.5%) | 168,767 |
| V3_a2.5 | CatBoost | 11.76 (10.3%) | 26.07 (27.6%) | 40.68 (40.5%) | 70.71 (54.4%) | 417.4 (89.0%) | 169,713 |
| V3_a2.5 | TFT | 12.50 (14.0%) | 25.59 (30.4%) | 40.56 (42.3%) | 69.23 (57.0%) | 417.1 (89.5%) | 169,874 |
| V3_a2.5 | Bi-LSTM | 10.82 (13.4%) | 24.02 (31.0%) | 35.88 (45.2%) | 65.88 (60.1%) | 419.8 (89.4%) | 171,167 |
| V3_a2.5 | XGBoost | 10.60 (13.5%) | 24.43 (28.2%) | 36.61 (42.6%) | 65.87 (56.7%) | 420.1 (90.0%) | 171,765 |
| V3_a2.5 | LightGBM | 11.40 (10.6%) | 24.66 (27.7%) | 36.09 (42.0%) | 65.40 (56.9%) | 420.0 (90.2%) | 171,952 |
| V3_a2.5 | PatchTST | 7.95 (42.0%) | 22.51 (40.6%) | 36.38 (50.7%) | 68.59 (62.3%) | 424.0 (89.0%) | 173,749 |

*Nguồn: benchmark_5horizons_mean_std.csv (3 Seeds x 3 Folds). Mỗi ô H1..H4 trình bày MAE (giờ) kèm tỷ lệ dự báo sớm Underprediction_pct (%) trong ngoặc đơn.*


**Bảng 5.5. Kiểm định thống kê Wilcoxon Holm cho M6 V3_a2.5 trên 9 lượt chạy (tách rõ mốc đối chiếu)**

| Mốc & Dạng chi phí | Mô hình | Delta Mean | Trip Win (%) | Median p_Holm | Sig Trip (/9) | Sig Row (/9) |
| :--- | :--- | ---: | ---: | ---: | :---: | :---: |
| vs V0c (tuyến tính) | ST-GNN | -9.12 | 48.26% | 0.4032 | 4/9 | 9/9 |
| vs V0c (tuyến tính) | CatBoost | -6.15 | 49.08% | 0.0090 | 5/9 | 9/9 |
| vs V0c (tuyến tính) | TFT | -7.47 | 49.45% | 0.0018 | 7/9 | 9/9 |
| vs V0c (tuyến tính) | Bi-LSTM | -7.55 | 50.88% | 7.30e-07 | 7/9 | 9/9 |
| vs V0c (tuyến tính) | XGBoost | -5.19 | 49.79% | 0.0331 | 5/9 | 9/9 |
| vs V0c (tuyến tính) | LightGBM | -4.97 | 49.46% | 0.0090 | 5/9 | 9/9 |
| vs V0c (tuyến tính) | PatchTST | -9.51 | 64.68% | 2.94e-35 | 9/9 | 9/9 |
| vs B0 (bậc hai) | ST-GNN | -9,190.69 | 47.70% | 8.93e-10 | 9/9 | 9/9 |
| vs B0 (bậc hai) | CatBoost | -7,079.71 | 48.94% | 3.67e-17 | 9/9 | 9/9 |
| vs B0 (bậc hai) | TFT | -10,889.18 | 50.01% | 1.21e-15 | 9/9 | 9/9 |
| vs B0 (bậc hai) | Bi-LSTM | -8,742.83 | 49.60% | 3.02e-16 | 8/9 | 9/9 |
| vs B0 (bậc hai) | XGBoost | -5,155.63 | 49.04% | 4.25e-13 | 9/9 | 9/9 |
| vs B0 (bậc hai) | LightGBM | -5,255.66 | 49.49% | 3.13e-20 | 9/9 | 9/9 |
| vs B0 (bậc hai) | PatchTST | -7,441.71 | 49.59% | 1.24e-15 | 9/9 | 9/9 |

*Nguồn: wilcoxon_summary_9runs_35variants.csv (chi phí bất đối xứng tuyến tính asym_cost_w2_5, đối chiếu V0c_a0.0) và benchmark_5horizons_wilcoxon_holm.csv (chi phí bất đối xứng bậc hai AsymCost_w2_5, đối chiếu B0).*


### 5.2.1. Bàn luận cơ chế đánh đổi, giải thích SHAP và hàm ý thiết kế hệ thống của Module M6

- **Hiệu quả đơn điệu và ý nghĩa thống kê vững chắc:** Trên cả 7/7 mô hình, khi tăng alpha từ 0.0 lên 2.5, tỷ lệ báo sớm Underpred và chi phí bất đối xứng AsymCost giảm liên tục. Tại V3_a2.5, ST-GNN đạt AsymCost thấp nhất 168,766.84 (-5.10% so với V0c 177,833.71), CatBoost đạt 169,712.74 (-4.31%, giảm Underpred từ 49.91% xuống 40.73%, tức -9.18 điểm phần trăm) và TFT đạt 169,873.56 (-4.30%). Kiểm định Wilcoxon Holm trên AsymCost bậc hai (vs B0) xác nhận ý nghĩa thống kê tuyệt đối 9/9 lượt trên 6/7 mô hình (Bi-LSTM đạt 8/9), và trên toàn bộ 7/7 mô hình ở mức dòng (Sig Row = 9/9) khi đối chiếu tuyến tính với V0c_a0.0.
- **Đánh đổi giữa giảm rủi ro báo sớm và độ chính xác dự báo điểm trên 5 khoảng rời:** Tại tầng LE_168h, việc dịch dự báo lên phía an toàn giúp cắt giảm mạnh Underpred (CatBoost tại H1_LE_24h giảm một nửa từ 20.6% còn 10.3%; H2a từ 39.1% còn 27.6%; H2b từ 52.6% còn 40.5%), nhưng đánh đổi bằng việc tăng MAE LE_168h từ 24.29h - 25.91h lên 28.38h - 31.84h. Trái lại, ở đuôi dài H4_GT_168h (nơi dự báo đối xứng vốn bị thiếu nặng), dịch chuyển lên trên làm giảm cả MAE (CatBoost 431.3h -> 417.4h) lẫn AsymCost. Phân tích TreeSHAP trên 3.48 triệu dòng Eval Fold 3 xác nhận Dist_To_Berth_NM giữ hạng 1 và tăng Mean |SHAP| từ 61.90h (M6_V2_catboost) lên 65.49h (M6_V3_catboost) và 83.01h (M6_V3_xgboost), theo sau là sog và draft.
- **Vai trò kinh tế và cách tích hợp kiến trúc:** Trong mô hình kinh tế cảng biển (Maritime_Logistics_ROI_Model_3Seeds.xlsx), mức giảm 9.18% rủi ro dự báo sớm của M6 CatBoost V3 đóng góp khoảng 198,345 USD/năm lợi ích ròng. Tuy nhiên, để tránh làm suy giảm độ chính xác dự báo điểm ở cận cảng H1 (<=24h), kiến trúc đề xuất của nhóm tách riêng dự báo điểm tối ưu (C3_Full_Log1p / Đợt 24 TPE / Đợt 27 CatBoost quantile_log) khỏi lớp bảo vệ biên bất đối xứng bằng hiệu chuẩn khoảng tin cậy M7+ E4_Asym_Norm (0.030/0.070).

## 5.3. Phân tích lỗi Case Study theo 5 khoảng rời và bản chất phân tầng 168 giờ

Nhằm giải mã bản chất chênh lệch sai số hơn một bậc độ lớn giữa tầng điều phối LE_168h (~20 - 24 giờ) và tầng đuôi dài H4_GT_168h (~430 - 436 giờ), mục này đối chiếu phân rã 5 khoảng rời trên tập Eval Fold 3 (Quý 4/2025, 3.48 triệu bản ghi) giữa Baseline B0 và hệ thống kết hợp C3_Full_Log1p, đồng thời phân tích sâu 20 trường hợp sai số cực trị (đã bút danh hóa toàn bộ MMSI sang Vessel_Hash_ID theo Luật 91/2025/QH15).


**Bảng 5.6. Phân rã 5 khoảng rời và 3 tầng tổng tại Fold 3 (Quý 4/2025, Seed 42): Baseline B0 vs C3_Full_Log1p**

| Cấu hình | Mô hình | Khoảng / Tầng | N (dòng) | Tỷ trọng | MAE (h) | R2 | Within 3h | Underpred |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00_Baseline | CatBoost | All | 3,482,238 | 100.00% | 103.6695 | 0.0105 | 15.73% | 55.57% |
| 00_Baseline | CatBoost | LE_168h | 2,794,859 | 80.26% | 22.8856 | 0.1940 | 19.48% | 46.16% |
| 00_Baseline | CatBoost | H1_LE_24h | 1,180,178 | 33.89% | 6.2740 | -0.6097 | 37.24% | 31.39% |
| 00_Baseline | CatBoost | H2a_24_48h | 582,151 | 16.72% | 16.4156 | -7.4279 | 10.66% | 42.19% |
| 00_Baseline | CatBoost | H2b_48_72h | 376,809 | 10.82% | 28.1824 | -23.4046 | 5.87% | 57.12% |
| 00_Baseline | CatBoost | H3_72_168h | 655,721 | 18.83% | 55.4838 | -5.7785 | 3.18% | 69.96% |
| 00_Baseline | CatBoost | H4_GT_168h | 687,379 | 19.74% | 432.1338 | -1.3181 | 0.46% | 93.82% |
| 00_Baseline | XGBoost | All | 3,482,238 | 100.00% | 104.5779 | 0.0009 | 17.11% | 54.53% |
| 00_Baseline | XGBoost | LE_168h | 2,794,859 | 80.26% | 23.2746 | 0.1434 | 21.23% | 44.87% |
| 00_Baseline | XGBoost | H1_LE_24h | 1,180,178 | 33.89% | 5.9386 | -0.5552 | 41.08% | 28.62% |
| 00_Baseline | XGBoost | H2a_24_48h | 582,151 | 16.72% | 16.5570 | -7.8708 | 11.22% | 43.14% |
| 00_Baseline | XGBoost | H2b_48_72h | 376,809 | 10.82% | 28.4035 | -24.3914 | 6.09% | 57.48% |
| 00_Baseline | XGBoost | H3_72_168h | 655,721 | 18.83% | 57.4930 | -6.2490 | 3.07% | 68.38% |
| 00_Baseline | XGBoost | H4_GT_168h | 687,379 | 19.74% | 435.1540 | -1.3383 | 0.37% | 93.84% |
| C3_Full_Log1p | XGBoost | All | 3,477,993 | 100.00% | 102.5630 | 0.0053 | 23.83% | 57.61% |
| C3_Full_Log1p | XGBoost | LE_168h | 2,791,765 | 80.27% | 20.7978 | 0.2504 | 29.57% | 48.48% |
| C3_Full_Log1p | XGBoost | H1_LE_24h | 1,178,974 | 33.90% | 3.9400 | 0.1360 | 58.80% | 30.39% |
| C3_Full_Log1p | XGBoost | H2a_24_48h | 581,521 | 16.72% | 14.0647 | -5.6502 | 13.70% | 49.76% |
| C3_Full_Log1p | XGBoost | H2b_48_72h | 376,401 | 10.82% | 25.5986 | -19.6661 | 7.95% | 61.22% |
| C3_Full_Log1p | XGBoost | H3_72_168h | 654,869 | 18.83% | 54.3667 | -5.5355 | 3.47% | 72.58% |
| C3_Full_Log1p | XGBoost | H4_GT_168h | 686,228 | 19.73% | 435.2064 | -1.3332 | 0.46% | 94.74% |
| C3_Full_Log1p | CatBoost | All | 3,477,993 | 100.00% | 102.7755 | 0.0024 | 23.35% | 57.30% |
| C3_Full_Log1p | CatBoost | LE_168h | 2,791,765 | 80.27% | 20.7904 | 0.2569 | 28.99% | 48.06% |
| C3_Full_Log1p | CatBoost | H1_LE_24h | 1,178,974 | 33.90% | 4.0107 | 0.1518 | 57.09% | 30.03% |
| C3_Full_Log1p | CatBoost | H2a_24_48h | 581,521 | 16.72% | 13.8715 | -5.3664 | 14.38% | 49.38% |
| C3_Full_Log1p | CatBoost | H2b_48_72h | 376,401 | 10.82% | 25.9039 | -19.7449 | 8.16% | 61.79% |
| C3_Full_Log1p | CatBoost | H3_72_168h | 654,869 | 18.83% | 54.2039 | -5.4837 | 3.36% | 71.43% |
| C3_Full_Log1p | CatBoost | H4_GT_168h | 686,228 | 19.73% | 436.3135 | -1.3402 | 0.39% | 94.92% |

*Nguồn: benchmark_5horizons_all_runs.csv (chuẩn 5 khoảng rời ngày 2026-12-10), đã đối chiếu khớp tuyệt đối các tầng All, LE_168h, H1_LE_24h, H3_72_168h, H4_GT_168h với time_group_4horizons_fold3_seed42.csv bản cập nhật sau RTMA q1..q4 (commit 0d54634). Trên trung bình 3 seeds Fold 3 sau RTMA q1..q4 (So_Sanh_Truoc_Sau_RTMA_q1_q4.md Mục 3.2), C3_Full_Log1p XGBoost đạt 3.946h (H1) / 14.266h (H2a) / 25.823h (H2b) / 55.779h (H3) / 20.796h (LE_168h); Đợt 24 TPE hạ LE_168h Fold 3 xuống 19.679h (xgb_tpe_two_checkpoint) và 19.702h (cat_tpe_disagreement_grouped_mix); Đợt 27 Demo (CatBoost quantile_log) hạ H1 Fold 3 xuống 3.295h.*


**Bảng 5.7. Danh sách 20 Case Study sai số cực trị tại Fold 3 (10 case LE_168h và 10 case GT_168h, bút danh hóa Vessel_Hash_ID)**

| Case | Tầng | Vessel_Hash_ID | Loại tàu | Dist (NM) | SOG | True (h) | B0_Cat (h) | C3_XGB (h) | Delta C3-B0 | Nhóm lỗi |
| :--- | :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| CASE_01 | LE_168h | VESSEL_998DA0BE79 | Tanker | 1070.11 | 1.6 | 164.17 | 340.85 | 450.91 | +110.06 | Overpred_LE168 |
| CASE_02 | LE_168h | VESSEL_AE476EF701 | Tanker | 1469.53 | 11.5 | 150.23 | 423.91 | 429.54 | +5.64 | Overpred_LE168 |
| CASE_03 | LE_168h | VESSEL_4F11C50995 | Cargo | 941.20 | 3.5 | 151.17 | 268.23 | 424.22 | +155.99 | Overpred_LE168 |
| CASE_04 | LE_168h | VESSEL_34F009B805 | Tanker | 1749.15 | 13.5 | 134.63 | 454.07 | 388.67 | -65.40 | Overpred_LE168 |
| CASE_05 | LE_168h | VESSEL_0BE18CB7A3 | Cargo | 2271.49 | 9.1 | 141.74 | 379.71 | 387.26 | +7.54 | Overpred_LE168 |
| CASE_06 | LE_168h | VESSEL_6E4F439D89 | Cargo | 675.46 | 14.8 | 76.46 | 188.64 | 312.61 | +123.97 | Overpred_LE168 |
| CASE_07 | LE_168h | VESSEL_F86A5F1610 | Cargo | 2266.68 | 11.7 | 126.34 | 361.18 | 357.48 | -3.69 | Overpred_LE168 |
| CASE_08 | LE_168h | VESSEL_F86A5F1610 | Cargo | 2267.03 | 11.7 | 125.74 | 337.28 | 348.83 | +11.55 | Overpred_LE168 |
| CASE_09 | LE_168h | VESSEL_D8E1B45639 | Tanker | 688.39 | 6.1 | 101.02 | 228.38 | 312.38 | +84.00 | Overpred_LE168 |
| CASE_10 | LE_168h | VESSEL_7CC5BFAD74 | Tanker | 1700.03 | 17.5 | 101.15 | 127.88 | 309.86 | +181.98 | Overpred_LE168 |
| CASE_11 | GT_168h | VESSEL_BBD6EFAFD9 | Tanker | 0.34 | 2.0 | 1850.53 | 18.14 | 0.49 | +17.66 | Underpred_GT168 |
| CASE_12 | GT_168h | VESSEL_E243520E76 | Cargo | 1133.30 | 6.7 | 1857.34 | 62.51 | 57.95 | +4.56 | Underpred_GT168 |
| CASE_13 | GT_168h | VESSEL_C926B325D3 | Cargo | 1.51 | 12.8 | 1774.11 | 13.42 | 0.93 | +12.49 | Underpred_GT168 |
| CASE_14 | GT_168h | VESSEL_361EBA32A3 | Cargo | 386.49 | 11.5 | 1827.52 | 79.70 | 58.36 | +21.34 | Underpred_GT168 |
| CASE_15 | GT_168h | VESSEL_4F00FE14BD | Tanker | 48.78 | 1.8 | 1739.78 | 25.81 | 11.01 | +14.80 | Underpred_GT168 |
| CASE_16 | GT_168h | VESSEL_1BEAB6232A | Tanker | 395.71 | 11.4 | 1790.08 | 103.15 | 63.34 | +39.81 | Underpred_GT168 |
| CASE_17 | GT_168h | VESSEL_AB092CC018 | Tanker | 0.07 | 1.9 | 1717.53 | 13.73 | 0.55 | +13.17 | Underpred_GT168 |
| CASE_18 | GT_168h | VESSEL_C5CDC034C9 | Cargo | 549.89 | 9.8 | 1774.37 | 90.80 | 73.55 | +17.25 | Underpred_GT168 |
| CASE_19 | GT_168h | VESSEL_77AA6D16D3 | Cargo | 0.11 | 1.5 | 1646.22 | 2.18 | 0.29 | +1.89 | Underpred_GT168 |
| CASE_20 | GT_168h | VESSEL_D5B0C0078B | Tanker | 0.25 | 3.9 | 1635.81 | 12.25 | 0.33 | +11.92 | Underpred_GT168 |

*Nguồn: error_analysis_case_studies_3seeds_fold3.csv (Fold 3, Seed 42). Delta C3-B0 = |err_C3_XGBoost| - |err_B0_CatBoost|. Toàn bộ 20/20 bản ghi cực trị đều có covered_90_C3_XGB = False (nằm ngoài dải phủ 90%).*


### 5.3.1. Cơ chế sai số vật lý - hàng hải và giới hạn quan sát thông tin tại ngưỡng 168 giờ

- **Trong tầng điều phối LE_168h (CASE_01 đến CASE_10 - toàn bộ thuộc H3_72_168h, không có case nào ở H1 hoặc H2a):** Các bản ghi sai số lớn nhất (dự báo thừa +208.7h đến +286.7h) xuất phát từ 3 cơ chế vật lý cụ thể: (i) Giảm tốc tạm thời ở cự ly rất xa (CASE_01: 1,070.1 NM, SOG = 1.6 kn; CASE_03: 941.2 NM, SOG = 3.5 kn; CASE_09: 688.4 NM, SOG = 6.1 kn) làm biến eta_kinematic_prior = Dist/max(SOG, 1.0) vọt lên 269 - 669 giờ, khiến C3 kéo dự báo lên 312 - 451h trước khi tàu tăng tốc trở lại; (ii) Hiệu ứng kéo về đuôi dài trên các chuyến viễn dương > 1,450 NM chạy ổn định (CASE_02, 04, 05, 07, 08, 10, tiêu biểu CASE_10 chạy thẳng 1,700 NM ở 17.5 kn mất 101.15h nhưng bị kéo dự báo lên 309.86h do phân phối huấn luyện ở cự ly > 1,500 NM chịu ảnh hưởng lớn của đuôi dài >168h); và (iii) Sai lệch giữa đường chim bay Haversine với mẫu hành lang tuyến cụm lịch sử (CASE_06: 675.5 NM, 14.8 kn, True = 76.46h vs C3 = 312.61h). Tuy nhiên, tất cả đều là dự báo thừa ở mốc > 3 ngày trước khi cập bến và nhanh chóng hội tụ về sai số ~3.94h (C3) hoặc ~3.30h (Đợt 27) khi tàu tiến vào vùng cận cảng H1.
- **Trong tầng đuôi dài H4_GT_168h (CASE_11 đến CASE_20 - thời gian chờ thực tế 68 đến 77 ngày):** Sai số thiếu cực sâu (-1,635h đến -1,850h) bắt nguồn từ 2 hiện tượng không quan sát được qua tín hiệu AIS tức thời: (i) Nghịch lý sát cầu bến (CASE_11, 13, 17, 19, 20): tàu chỉ cách bến 0.07 - 1.51 NM (130 mét - 2.8 km) nên C3 dự báo hợp lý 0.29h - 0.93h, nhưng y_true lên tới 1,636 - 1,851h vì tàu đi ngang cảng, neo chờ lệnh thương mại ngoài bến hoặc thực hiện vòng tuyến khác rồi mới quay lại buộc bến chuẩn (status == 5.0, sog < 0.5 kn) sau hơn 2 tháng; (ii) Hành trình đa chặng / chờ neo dài ngày ngoài khơi (CASE_12, 14, 15, 16, 18 ở cự ly 48.8 - 1,133.3 NM): tàu dầu Tanker thả neo chờ giá hoặc tàu hàng Cargo ghé cảng trung gian ngoài vùng dữ liệu trước khi quay vào bến đích.
- **Kết luận bản chất phân tầng 168 giờ:** Chính 19.73% bản ghi H4_GT_168h (MAE ~435h, R2 = -1.33, Underpred ~94.7%) đã tạo nên ngưỡng sàn MAE All ~102 - 109h do giới hạn khả năng quan sát thông tin (information observability bound) của AIS công khai. Vì vậy, việc đánh giá năng lực vận hành của hệ thống phải đặt trọng tâm vào 4 khoảng thuộc tầng LE_168h (80.27% lưu lượng Fold 3 / 81.21% toàn tập PREP_27) - nơi C3_Full_Log1p giảm MAE H1_LE_24h xuống 3.94h (-33.65% so với B0), tăng Within 3h từ 41.08% lên 58.80%, và tiếp tục đạt bước tiến mạnh qua Optuna TPE Đợt 24 và CatBoost quantile_log Đợt 27, đồng thời sử dụng khoảng tin cậy M7+ để cảnh báo bất định ở vùng xa bờ.