# CHƯƠNG 5. KẾT QUẢ THỰC NGHIỆM TỔNG HỢP, KIỂM ĐỊNH THỐNG KÊ, KHOẢNG AN TOÀN VÀ HIỆU QUẢ ĐẦU TƯ (ROI)

Chương này tổng hợp kết quả cuối cùng của hệ thống dự báo thời gian cập bến tàu biển (ETA - *Estimated Time of Arrival*) trên đồ án *DS317.R11* (tập dữ liệu AIS đã *bút danh hóa*). Giao thức đánh giá dùng 3 mốc mở rộng theo thời gian (*Fold 1*: Q1 dự báo Q2; *Fold 2*: Q1-Q2 dự báo Q3; *Fold 3*: Q1-Q3 dự báo Q4) nhân 3 hạt giống ngẫu nhiên (42, 100, 999), tạo thành 9 lượt chạy độc lập. Toàn bộ mô hình đều dùng chung quy tắc cô lập tiền xử lý (chỉ học tham số trên tập huấn luyện, không rò rỉ dữ liệu tương lai).

*Giải thích nhanh thuật ngữ chính:* *MAE* (*Mean Absolute Error*) là sai số tuyệt đối trung bình (giờ, càng nhỏ càng tốt). *WAPE* (*Weighted Absolute Percentage Error*) là tỷ lệ phần trăm sai số tuyệt đối có trọng số theo tổng thời gian thực tế. *MASE* (*Mean Absolute Scaled Error*) là tỷ lệ sai số của mô hình so với cách đoán cơ sở bằng trung vị (< 1 nghĩa là tốt hơn đoán trung vị). *CV%* là hệ số biến thiên giữa 9 lượt chạy (độ lệch chuẩn chia trung bình, đo độ ổn định). *Log1p* là phép biến đổi lấy logarit `ln(1 + y)` để nén đuôi dài của biến mục tiêu. *GBDT* là nhóm mô hình cây quyết định tăng cường độ dốc (`XGBoost`, `CatBoost`, `LightGBM`); *DL* là nhóm mô hình học sâu (`Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`).

*Ghi chú minh bạch về ranh giới nguồn số liệu:* Các bảng kết hợp lõi `C0-C3`, `WAPE/MASE`, độ ổn định 9 lượt và Đợt 24-27 đều lấy từ kết quả đã chạy lại sau khi cập nhật thời tiết NOAA RTMA `q1..q4` (*Real-Time Mesoscale Analysis* - dữ liệu khí tượng phân giải cao). Riêng các bảng phân rã chi tiết 5 khoảng rời, kiểm định Wilcoxon-Holm và `M7+` 12 tầng trích từ `benchmark_5horizons_mean_std.csv`, `m7_plus_summary_12strata.csv`, `benchmark_5horizons_wilcoxon_holm.csv` và `m7_plus_wilcoxon_holm_12strata.csv` được sinh vào mốc *pre-RTMA 2026-12-10* (trước đợt chạy lại RTMA). Báo cáo giữ rõ ranh giới này và không trộn chéo hai nguồn trong cùng một phép đối chiếu.

## 5.1. Kết quả kết hợp đa module C0-C3, WAPE/MASE và độ ổn định 9 lượt (sau RTMA q1..q4)

Hệ thống so sánh hai cấp tổ hợp đặc trưng chính trên cùng nền `M1/M2/M3/M4/M8` (57 đặc trưng): *C2_Plus_M4_M8* (dự báo trực tiếp theo thang giờ, giữ lợi thế ở chuyến viễn dương dài ngày) và *C3_Full_Log1p* (dự báo theo thang `log1p`, tối ưu cửa sổ tác nghiệp cầu bến `<= 168h`, tức 7 ngày). Mốc so sánh là `C0_Baseline` (20 đặc trưng nền, 0 module bổ sung).

Bảng 5.1. Hiệu năng tổng hợp C0, C2, C3 trên 9 lượt chạy sau RTMA q1..q4 (đơn vị MAE: giờ)

| Mô hình | C0 All MAE | C2 All MAE | C2 All WAPE / MASE | C3 LE_168h MAE | C3 LE_168h WAPE / MASE | C3 CV% All | C3 CV% LE_168h |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 109.1404 | 106.5993 | 71.96% / 0.8190 | 20.9445 | 47.50% / 0.6647 | 5.69% | 3.22% |
| CatBoost | 109.2108 | 106.6108 | 71.97% / 0.8191 | 21.0378 | 47.71% / 0.6677 | 5.78% | 3.72% |
| LightGBM | 109.2787 | 106.7842 | 72.09% / 0.8204 | 21.1130 | 47.88% / 0.6701 | 5.87% | 3.16% |
| TFT | 110.8330 | 110.3882 | 74.52% / 0.8481 | 21.5108 | 48.78% / 0.6827 | 5.87% | 7.05% |
| Bi-LSTM | 110.2456 | 108.4913 | 73.24% / 0.8335 | 21.8521 | 49.55% / 0.6935 | 6.07% | 6.14% |
| ST-GNN | 110.3789 | 108.7270 | 73.40% / 0.8353 | 22.1004 | 50.12% / 0.7014 | 5.33% | 3.63% |
| PatchTST | 110.8157 | 109.9061 | 74.20% / 0.8444 | 22.2309 | 50.41% / 0.7055 | 5.33% | 4.32% |

Nguồn: `wape_mase_summary_3seeds.csv` và `stability_9runs_fold_seed_3seeds.csv` (đã cập nhật sau RTMA `q1..q4`). Trên toàn tập (`All`), *C2 XGBoost* đạt thấp nhất (`106.5993h`, `WAPE = 71.96%`, `MASE = 0.8190`), sát sau là *C2 CatBoost* (`106.6108h`). Trong cửa sổ tác nghiệp cầu bến `<= 168h` (`LE_168h`), *C3 XGBoost* dẫn đầu (`20.9445h`, `WAPE = 47.50%`, `MASE = 0.6647`), kế đến là *C3 CatBoost* (`21.0378h`) và *C3 LightGBM* (`21.1130h`). Xét độ ổn định 9 lượt (`CV%`), *5/7* mô hình đạt dưới ngưỡng *5%* trên `LE_168h` (`LightGBM 3.16%`, `XGBoost 3.22%`, `ST-GNN 3.63%`, `CatBoost 3.72%`, `PatchTST 4.32%`); hai mô hình chuỗi `Bi-LSTM` (`6.14%`) và `TFT` (`7.05%`) dao động cao hơn. Trên toàn tập `All`, *7/7* mô hình đều có `CV% > 5%` (`5.33% - 6.07%`) do biên độ mùa vụ giữa Q2, Q3 và Q4 thay đổi mạnh, đặc biệt ở nhóm tàu chờ neo dài ngày.

## 5.2. Phân rã 5 khoảng rời và kiểm định Wilcoxon-Holm hai phía (pre-RTMA 2026-12-10)

Để phản ánh đúng quyết định điều độ cảng biển, dữ liệu được tách thành *5 khoảng rời* không chồng lấn: `H1_LE_24h` (`[0, 24]h`, chiếm `33.56%`, phục vụ gọi hoa tiêu và tổ đội bốc dỡ), `H2a_24_48h` (`(24, 48]h`, `17.36%`, khóa ca cẩu bờ), `H2b_48_72h` (`(48, 72]h`, `10.64%`, xếp lịch cầu bến và bãi), `H3_72_168h` (`(72, 168]h`, `17.49%`, khuyến nghị điều tốc *slow-steaming*), và `H4_GT_168h` (`> 168h`, `20.95%`, tàu viễn dương và chờ neo). Tổng `H1..H3` tạo thành tầng tác nghiệp `LE_168h` (`79.05%`).

Kiểm định *Wilcoxon signed-rank* ghép cặp hai phía theo từng chuyến tàu (`trip_id`), kèm hiệu chỉnh đa kiểm định *Holm-Bonferroni* (`alpha = 0.05`), chỉ xác nhận *có khác biệt có ý nghĩa thống kê ở 9/9 lượt*. Để tránh hiểu nhầm sự khác biệt xấu đi thành cải thiện, Bảng 5.2 luôn tách rõ hai cột: *số mô hình có ý nghĩa 9/9* và *số mô hình trong đó có trung bình giảm* (tức cải thiện thực sự).

Bảng 5.2. So sánh B0 vs C3/C2 theo 5 khoảng rời và kiểm định Wilcoxon-Holm (pre-RTMA 2026-12-10)

| Khoảng thời gian | Tỷ trọng | B0 tốt nhất (MAE) | C3 / C2 tốt nhất (MAE) | C3 vs B0 MAE (9/9 Ý nghĩa / Giảm) | M6 V3_a2.5 vs B0 AsymCost (9/9 Ý nghĩa / Giảm / Tăng) |
| :--- | :---: | :--- | :--- | :---: | :---: |
| All (Toàn tập) | 100.00% | LightGBM: 109.2057h | C2 XGBoost: 106.2176h | 7/7 / 7 giảm | 6/7 / 6 giảm / 0 tăng |
| LE_168h (<= 7 ngày) | 79.05% | Bi-LSTM: 24.2674h | C3 XGBoost: 20.9209h | 7/7 / 7 giảm | 3/7 / 0 giảm / 3 tăng |
| H1_LE_24h [0,24]h | 33.56% | PatchTST: 5.9706h | C3 TFT: 4.0604h | 7/7 / 7 giảm | 7/7 / 0 giảm / 7 tăng |
| H2a_24_48h (24,48]h | 17.36% | TFT: 16.9027h | C3 XGBoost: 14.2145h | 5/7 / 5 giảm | 5/7 / 0 giảm / 5 tăng |
| H2b_48_72h (48,72]h | 10.64% | Bi-LSTM: 29.6070h | C3 XGBoost: 25.8693h | 2/7 / 2 giảm | 2/7 / 0 giảm / 2 tăng |
| H3_72_168h (72,168]h | 17.49% | CatBoost: 61.4839h | C3 CatBoost: 56.5078h | 1/7 / 1 giảm | 1/7 / 1 giảm / 0 tăng |
| H4_GT_168h >168h | 20.95% | LightGBM: 429.6579h | C2 ST-GNN: 419.1441h | 1/7 / 1 giảm | 7/7 / 7 giảm / 0 tăng |

Nguồn: `benchmark_5horizons_mean_std.csv` và `benchmark_5horizons_wilcoxon_holm.csv` (`pre-RTMA 2026-12-10`). *AsymCost* là hàm chi phí bất đối xứng phạt nặng dự báo sớm (trọng số 2.5) vì gây chờ cầu bến và nhân công. *C3* giảm sai số có ý nghĩa ở cả *7/7* mô hình trên `All`, `LE_168h` và `H1_LE_24h` (và đạt >= 5/9 lượt Holm cho cả 7/7 mô hình ở mọi khoảng `H2a..H3`). Riêng *M6 V3_a2.5* (hàm mất mát bất đối xứng phạt dự báo sớm) thể hiện rõ cơ chế đánh đổi theo từng chặng: trên `H4_GT_168h`, *7/7* mô hình đều giảm mạnh cả `AsymCost` (`-37,632.84`) và `MAE` (`-13.6592h`), kéo `AsymCost` toàn tập `All` giảm ở `6/7` mô hình; ngược lại, tại `H1_LE_24h`, *7/7* mô hình đều *tăng* `AsymCost` (`+133.73`) và `MAE` (`+4.4710h`), chỉ cải thiện độ bao phủ phạt biên *Winkler_90* (`7/7` giảm). Vì vậy, *M6* không phù hợp để thay thế trực tiếp dự báo điểm cận cảng.

## 5.3. Khoảng tin cậy an toàn 90% M7 và M7+ Safe Conformal (12 tầng, pre-RTMA 2026-12-10)

Khung *Conformal Prediction* (dự báo khoảng an toàn phi tham số, mục tiêu bao trùm 90% giá trị thực tế) đo bằng 4 chỉ số: *PICP_90* (tỷ lệ điểm thực nằm trong khoảng, cần >= 90%), *MPIW* (độ rộng trung bình của khoảng tính bằng giờ, càng hẹp càng dễ lập lịch), *Winkler* (điểm phạt kết hợp cả độ rộng lẫn lỗi trượt biên), và *Exp_Berth_Cost_USD* (chi phí giữ cầu bến kỳ vọng quy đổi theo USD). Phương án cũ *M7_Adaptive* (`E0`) vẫn tạo khoảng quá rộng (~928h ở `LE_168h`). Nâng cấp *M7+ E4_Asym_Norm_0.030_0.070* chuẩn hóa sai số theo độ bất định từng chặng và tách bất đối xứng hai đuôi (3% dưới / 7% trên).

Bảng 5.3. So sánh M7 cũ (E0_M7_Adaptive) và M7+ (E4_Asym_Norm), trung bình 7 mô hình (pre-RTMA 2026-12-10)

| Tầng đánh giá | E0 PICP_90 | E0 MPIW (h) | E0 ExpCost (USD) | E4 PICP_90 | E4 MPIW (h) | E4 ExpCost (USD) | Giảm ExpCost |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| H1_LE_24h | 91.23% | 785.55 | 107,641.63 | 95.62% | 134.52 | 18,587.27 | -82.73% |
| H2a_24_48h | 95.64% | 995.56 | 136,349.09 | 96.28% | 270.22 | 37,296.07 | -72.65% |
| H2b_48_72h | 96.45% | 1,058.39 | 145,478.79 | 94.76% | 394.95 | 55,004.99 | -62.19% |
| H3_72_168h | 93.56% | 1,054.04 | 147,383.29 | 87.05% | 629.98 | 90,943.70 | -38.29% |
| LE_168h | 93.42% | 928.36 | 127,905.82 | 93.75% | 309.10 | 43,619.82 | -65.90% |
| H4_GT_168h | 83.48% | 1,041.12 | 190,289.59 | 68.89% | 1,194.16 | 276,640.18 | +45.38% (Cảnh báo) |
| Regime_Active_LE168 | 94.73% | 896.13 | 122,649.76 | 93.62% | 131.77 | 19,369.67 | -84.21% |
| All (Toàn tập) | 91.33% | 952.23 | 141,063.53 | 88.56% | 496.06 | 92,573.01 | -34.37% |

Nguồn: `m7_plus_summary_12strata.csv` và `m7_plus_wilcoxon_holm_12strata.csv` (`pre-RTMA 2026-12-10`). Trên cửa sổ tác nghiệp `LE_168h`, *E4_Asym_Norm* thu hẹp độ rộng khoảng gấp *3 lần* (`928.36h -> 309.10h`), nâng bao phủ lên `93.75%` và cắt giảm `Exp_Berth_Cost_USD` *-65.90%* (`127,905.82 -> 43,619.82 USD`). Kiểm định Wilcoxon-Holm toàn bộ 5 biến thể `M7+` (735 tổ hợp = 5 biến thể x 7 mô hình x 7 tầng x 3 độ đo) ghi nhận *663/735* tổ hợp khác biệt có ý nghĩa 9/9 lượt, gồm *570* tổ hợp *giảm* (cải thiện) và *93* tổ hợp *tăng* (xấu đi). Gần như toàn bộ trường hợp tăng của `E1/E3/E4` nằm tại tầng `H4_GT_168h` (7/7 mô hình). Do đó, *quy tắc vận hành bắt buộc* là chỉ bật `E4_Asym_Norm` trong phạm vi `<= 168h` (và tàu đang hành trình thật `Regime_Active`); với tầng `H4_GT_168h` phải giữ `E0_M7_Adaptive` (`190,289.59 USD`).

![So sánh hiệu quả khoảng an toàn M7+ Conformal trên 7 mô hình tại tầng LE_168h](../../../Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/fig9_m7_plus_3seeds_7models.png)

Hình 5.1. So sánh độ rộng MPIW, điểm phạt Winkler (alpha = 0.10) và tỷ lệ bao phủ PICP_90 giữa E0_M7_Adaptive và các biến thể M7+ trên 7 mô hình tại tầng tác nghiệp LE_168h (nguồn: m7_plus_summary_12strata.csv, pre-RTMA 2026-12-10).

## 5.4. Thực nghiệm mở rộng trọng tâm sau RTMA q1..q4 (Đợt 24, 25, 26 và 27 Demo)

Sau khi khóa bộ chuẩn lõi, nhóm chạy mở rộng có kiểm soát trên cùng `eval_sha256` (khớp 100% ở cả 9/9 cặp `fold x seed`, `0` sai lệch sau RTMA `q1..q4`) nhằm tìm cấu hình tốt nhất cho `<= 168h` bằng *Optuna TPE* (thuật toán dò siêu tham số theo xác suất Bayes), trộn nhiều mốc dừng (*checkpoint*), và hàm mất mát trung vị *quantile_log* (`Quantile:alpha=0.5` trên `log1p`).

Bảng 5.4. Cấu hình dẫn đầu Đợt 24 (7 baseline) và Đợt 27 Demo (sau RTMA q1..q4, MAE gộp <= 168h, giờ)

| Thực nghiệm / Mô hình đại diện | Vai trò | Fold 1 (<=168h) | Fold 2 (<=168h) | Fold 3 (<=168h) | Ghi chú H1 (0-24h) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| cat_tpe_disagreement_grouped_mix | Trộn đa mốc (Đợt 24) | 19.840 | 18.788 | 19.702 | 5.183 / 4.408 / 4.155 |
| lgb_c3_disagreement_grouped_mix | Trộn đa mốc (Đợt 24) | 19.895 | 18.951 | 19.769 | 5.156 / 4.416 / 4.035 |
| xgb_tpe_two_checkpoint | Trộn 2 mốc (Đợt 24) | 20.038 | 19.056 | 19.679 | 5.471 / 4.383 / 4.152 |
| xgb_tpe_macro_hours | 1 checkpoint (Đợt 24) | 19.988 | 19.384 | 19.989 | 5.309 / 5.009 / 4.599 |
| tft_c3_disagreement_grouped_mix | DL dẫn đầu (Đợt 24) | 22.049 | 20.143 | 21.163 | 5.011 / 3.413 / 3.929 |
| patchtst_tpe_three_checkpoint | DL đa mốc (Đợt 24) | 22.036 | 20.219 | 21.528 | 5.146 / 3.610 / 4.532 |
| bilstm_tpe_disagreement_grouped_mix | DL đa mốc (Đợt 24) | 22.300 | 20.230 | 21.234 | 4.933 / 3.850 / 4.288 |
| stgnn_tpe_three_checkpoint | DL đa mốc (Đợt 24) | 22.362 | 20.593 | 21.454 | 5.367 / 4.241 / 4.348 |
| CatBoost \| quantile_log (Đợt 27 Demo) | Trọng số Demo E2E | 20.869 | 19.696 | 20.272 | 4.139 / 3.383 / 3.295 |

Nguồn: `tong_hop_mae_full.md` (Đợt 24) và `Ban_Giao_CatBoost_Quantile_Demo.md` / `So_Sanh_Truoc_Sau_RTMA_q1_q4.md` (Đợt 27 Demo). Với bài toán chọn *một checkpoint duy nhất* dễ triển khai, `xgb_tpe_macro_hours` dẫn đầu toàn bộ 7 mô hình ở cả 3 fold (`19.988 / 19.384 / 19.989h`). Khi cho phép trộn nội bộ các mốc dừng cùng một mô hình, `cat_tpe_disagreement_grouped_mix` thắng Fold 1 và Fold 2 (`19.840 / 18.788h`), còn `xgb_tpe_two_checkpoint` thắng Fold 3 (`19.679h`). Riêng *Đợt 27 Demo* (`CatBoost | quantile_log`, 1 mô hình duy nhất, kích thước `1.24 MB`) được đóng gói cho ứng dụng minh họa nhờ đặc biệt mạnh ở vùng cận cảng `0-24h` (`4.139 / 3.383 / 3.295h`); khi chạy kiểm chứng trực tiếp trên 3,000 dòng `demo_sample_3000.parquet` đạt `H1 MAE = 0.26h`, `<= 168h MAE = 22.27h`, bao phủ `M7+ E4_Asym_Norm = 99.33%` (`MPIW = 330.63h`, thời gian suy luận `268.3 ms`, `0` NaN).

*Tóm lược Đợt 25 (mở rộng Thực nghiệm 10, 12, 13 cho 6 mô hình còn lại, 87/87 job, 594 dòng Eval):* Tiêu chí dừng sớm `pooled_hours` (theo MAE giờ gộp `<= 168h`) giúp `LightGBM` và `CatBoost` tiệm cận sát `macro_hours` (ví dụ `LightGBM Fold 3`: `20.628h` so với `20.633h`), còn với 4 mô hình DL hai tiêu chí này thường trùng cùng một vòng dừng. Mở rộng cửa sổ lịch sử AIS nhân quả lên 3 giờ (`hist3h`) cải thiện nhẹ nhóm cây ở mốc `mae_log` (`CatBoost Fold 2: 20.246h`, `Fold 3: 20.749h`). Ngược lại, hai nhánh phần dư vật lý (`physical`: `25.078 - 29.739h`) và phân tầng thứ tự (`ordinal`: `20.704 - 24.631h`, cắt chéo thứ tự hàm phân phối `CDF` từ `6.77%` đến `38.15%`) đều kém hơn hẳn nên bị loại bỏ khỏi hướng triển khai.

*Tóm lược Đợt 26 (hoàn tất nhánh còn lại 09, 11, 14, 17, 18, 19, 99/99 job và 3,735 dòng Eval):* Hàm mất mát `quantile_log` vượt `c3_mae_log` ở *6/7* mô hình trên mỗi fold (*18/21* cặp mô hình-fold) nhưng không vượt được nhóm *TPE + macro_hours / trộn đa checkpoint* của Đợt 24. Cơ chế trộn với *Random Forest* theo ETA dự báo (`rf_blend_by_pred`) giúp hạ đáng kể sai số của nhóm DL ở Fold 2-3 (ví dụ `TFT`: `19.586h` ở Fold 2 và `20.667h` ở Fold 3). Ngược lại, hồi quy tuyến tính không ràng buộc `ols_full` bị bùng nổ sai số nghiêm trọng trên cả 7 mô hình (`100.851 - 152.607h`), củng cố kết luận chỉ giữ nhóm cấu hình GBDT đã chuẩn hóa từ Đợt 24 (và `CatBoost | quantile_log` Đợt 27 cho Demo).

## 5.5. Quy đổi tài chính và hiệu quả đầu tư (ROI) cảng biển theo 5 khoảng rời

Giá trị kinh tế được quy đổi từ mức giảm sai số thực tế ở từng khoảng thời gian sang chi phí vận hành cảng biển trong kịch bản trung tâm *Base* (*2,400 lượt tàu cập cảng/năm*, chi phí duy trì hạ tầng *MLOps* - vận hành mô hình học máy là *150,000.00 USD/năm*). Các tham số chi phí tham chiếu gồm công nhân bốc dỡ *ILWU* (`56.85 USD/giờ/người`, tổ 12 người), chi phí lưu tàu hàng `22,500 USD/ngày` và tàu dầu *Tanker* `55,000 USD/ngày` (tỷ trọng Tanker `32.41%`).

Bảng 5.5. Phân rã 8 đòn bẩy kinh tế năm (kịch bản Base, 2,400 lượt/năm; nguồn pre-RTMA 2026-12-10 cho 5 khoảng & M7)

| Đòn bẩy giá trị kinh tế | Phạm vi áp dụng | Giá trị gộp (USD/năm) | Tỷ trọng |
| :--- | :--- | :---: | :---: |
| 1a. Giảm chờ nhân công ILWU (C3 XGBoost) | H1_LE_24h [0,24]h | 322,895.52 | 12.01% |
| 1b. Giảm chờ hoa tiêu và tàu lai (C3 XGBoost) | H1_LE_24h [0,24]h | 184,592.87 | 6.86% |
| 1c. Tối ưu khóa ca trực cẩu bờ STS (C3 XGBoost) | H2a_24_48h (24,48]h | 217,947.15 | 8.10% |
| 1d. Điều phối cầu bến và bãi container (C3 XGBoost) | H2b_48_72h (48,72]h | 83,547.72 | 3.11% |
| 1e. Điều tốc slow-steaming giảm phạt lưu tàu demurrage (C3 XGBoost) | H3_72_168h (72,168]h | 314,624.17 | 11.70% |
| 1f. Lập lịch tàu viễn dương (C2_Plus_M4_M8 XGBoost) | H4_GT_168h >168h | 199,277.45 | 7.41% |
| 2. Giảm sự cố trễ cầu bến (M6 V3_a2.5 CatBoost) | Toàn tập (All) | 198,344.88 | 7.38% |
| 3. Thu hẹp đệm an toàn PI90 (M7_Adaptive CatBoost, -102.5947h) | Cửa sổ LE_168h | 1,167,925.19 | 43.43% |
| Tổng lợi ích gộp (Gross) / Chi phí MLOps | Toàn hệ thống | 2,689,154.95 / 150,000.00 | 100.00% |
| Lợi ích ròng (Net) / ROI / Thời gian hoàn vốn | Toàn hệ thống | 2,539,154.95 / 1,692.77% / 0.67 tháng | - |

*Ba lưu ý bắt buộc khi đọc mô hình ROI (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`):*
- Thứ nhất, toàn bộ số liệu trên là *ước tính theo kịch bản giả định*, dùng *tỷ trọng bản ghi* (`Share_pct_mean` của 5 khoảng rời) làm biến đại diện (*proxy*) để phân bổ 2,400 lượt tàu cập cảng mỗi năm.
- Thứ hai, Đòn bẩy số 3 (`M7_Adaptive CatBoost = 1,167,925.19 USD/năm`) đã được đồng nhất hoàn toàn phạm vi về cửa sổ tác nghiệp `LE_168h` (`1,027.9834h -> 925.3887h`, thu hẹp `102.5947h` nhân `1,897.312` lượt nhân `6.00 USD/giờ`). Khi kiểm tra *độ nhạy* theo quy mô cảng từ *1,200 đến 4,000 lượt/năm*, lợi ích ròng kịch bản *Base* tăng từ `1,194,577` lên `4,331,925 USD/năm` (hoàn vốn `1.34 - 0.40` tháng); ngay cả khi chiết khấu giảm 35% lợi ích gộp (*Net Thận trọng*), dự án vẫn dương ròng `723,975 - 2,763,251 USD/năm`.
- Thứ ba, *tuyệt đối không cộng dồn (`No Double-Counting`)* giữa Đòn bẩy số 3 (`M7_Adaptive CatBoost = 1,167,925.19 USD/năm`) và mức cắt giảm `Exp_Berth_Cost_USD` của `M7+ E4_Asym_Norm` (`127,905.82 -> 43,619.82 USD`, `-65.90%` trên `LE_168h`). Cả hai đều đo hiệu quả thu hẹp khoảng bất định cầu bến ở hai góc nhìn khác nhau; cộng cả hai sẽ làm phóng đại giá trị kinh tế.

## 5.6. Đối chiếu ngưỡng chấp nhận 2 tầng (khớp BT4 và Chương 4)

Khung nghiệm thu gồm *2 tầng*: Tầng 1 yêu cầu vượt mốc nền `B0`, đạt bao phủ `PICP_90 >= 90%` ở cửa sổ tác nghiệp và độ trễ suy luận *SLA* (`Service Level Agreement` - cam kết chất lượng dịch vụ) dưới `2.0` giây/lượt; Tầng 2 đặt ngưỡng cụ thể theo từng khoảng rời cho nhóm mô hình triển khai chính (*GBDT*).

Bảng 5.6. Đối chiếu kết quả thực nghiệm với ngưỡng chấp nhận 2 tầng (nguồn 5 khoảng rời & M7+: pre-RTMA 2026-12-10; CV%: sau RTMA q1..q4)

| Tầng / Khoảng | Ngưỡng chấp nhận chính | Kết quả tốt nhất đạt được | Trạng thái |
| :--- | :--- | :--- | :--- |
| H1_LE_24h [0,24]h | Vượt B0 (5.97h); MAE <= 5.0h; WAPE <= 45%; Within_3h >= 55%; M7+ PICP >= 90% & MPIW <= 150h | C3 TFT 4.0604h (Within_3h 59.16%); C3 XGB 4.2937h; M7+ E4 PICP 95.62%, MPIW 134.52h | Đạt vượt ngưỡng |
| H2a_24_48h (24,48]h | Vượt B0 (16.90h); MAE <= 15.0h; WAPE <= 42%; M7+ PICP >= 90% & MPIW <= 300h | C3 XGB 14.2145h (WAPE 40.59%); M7+ E4 PICP 96.28%, MPIW 270.22h | Đạt vượt ngưỡng |
| H2b_48_72h (48,72]h | Vượt B0 (29.61h); MAE <= 27.0h; WAPE <= 45%; M7+ PICP >= 90% & MPIW <= 420h | C3 XGB 25.8693h (WAPE 43.88%); M7+ E4 PICP 94.76%, MPIW 394.95h | Đạt vượt ngưỡng |
| H3_72_168h (72,168]h | Vượt B0 (61.48h); MAE <= 58.0h; WAPE <= 53%; giảm có ý nghĩa trước B0 | C3 CatBoost 56.5078h (WAPE 51.58%); C3 XGB 56.5203h; M7+ E4 ExpCost -38.29% | Đạt ngưỡng |
| LE_168h (<= 7 ngày) | Vượt B0 (24.27h); MAE <= 22.0h; WAPE <= 50%; M7+ PICP >= 90% & giảm >= 50% ExpCost | C3 XGB 20.9209h pre-RTMA (20.9445h sau RTMA); M7+ E4 PICP 93.75%, ExpCost -65.90% | Đạt vượt ngưỡng |
| H4_GT_168h >168h | Vượt B0 (429.66h) bằng nhánh không log1p (C2); không bật E4 ở H4 | C2 ST-GNN 419.1441h (WAPE 77.61%); giữ E0_M7_Adaptive (190,289.59 USD) | Đạt có điều kiện |
| Kiểm định, ổn định & SLA | >= 5/7 mô hình thắng 9/9 Holm trên LE_168h; CV% < 5% (GBDT); suy luận < 2.0s | C3 giảm 7/7 (9/9 Holm) ở All/LE_168h/H1; 5/7 mô hình CV% < 5% trên LE_168h; Demo 0.27s | Đạt (nhóm GBDT) |

Kết luận tổng thể Chương 5: với dự báo điểm cửa sổ tác nghiệp `<= 168h`, khuyến nghị triển khai *xgb_tpe_macro_hours* (1 checkpoint) hoặc *cat_tpe_disagreement_grouped_mix* (trộn đa mốc) của Đợt 24, kèm bộ hiệu chuẩn an toàn *M7+ E4_Asym_Norm* chỉ kích hoạt trong `<= 168h` (giữ `E0_M7_Adaptive` cho `H4_GT_168h`). Đối với chuyến viễn dương `> 168h`, chuyển sang nhánh không `log1p` (*C2_Plus_M4_M8*). Chi tiết toàn bộ thực nghiệm mở rộng Đợt `07-26`, kiểm soát rò rỉ dữ liệu và hướng dẫn truy xuất `experiment_log.csv` được trình bày trong Phụ lục đi kèm.
