# TV04 | Chú thích hình và phạm vi số liệu (5 khoảng rời & đối chiếu sau RTMA Q1-Q4)

Các khoảng tính bằng giờ theo `Target_Hours`: H1 `[0,24]`, H2a `(24,48]`, H2b `(48,72]`, H3 `(72,168]`, H4 trên 168 giờ. Engine v2.1 dùng seeds `42, 100, 999`. Hình 5 và 6 trình bày riêng Fold 3, seed 42.

## EDA 1 | Số bản ghi theo tháng

PREP_27 có 5,48 triệu bản ghi vào tháng 2 và 10,72 triệu vào tháng 5. Khi tổng hợp sai số theo từng bản ghi, tháng 5 đóng góp gần gấp đôi tháng 2. Cần theo dõi thêm hiệu năng theo quý để nhận diện biến động theo thời gian.

## EDA 2 | Khoảng cách và thời gian còn lại

Trong mẫu 320.000 bản ghi PREP_27, nhóm dưới 25 hải lý có trung vị 2,92 giờ và trung bình 58,45 giờ. Chênh lệch lớn cho thấy một số hành trình gần bến vẫn kéo dài. Khi chốt lịch cho tàu ở gần cảng, cần xem thêm khoảng dự báo. Mẫu này chỉ dùng để phân tích khoảng cách.

## EDA 3 | Cơ cấu bản ghi theo mã loại tàu

Mã 70 và 80 chiếm khoảng 73,64% số bản ghi PREP_27. Khi đánh giá trên toàn bộ dữ liệu, hai mã này có ảnh hưởng lớn. Nên đối chiếu thêm sai số của những mã ít gặp trước khi áp dụng cho các nhóm đó.

## EDA 4 | Trạng thái AIS

Tỷ trọng mã 0 tăng từ 58,98% ở RAW_18 lên 98,67% ở PREP_27. Mã 5 và mã 1 không còn bản ghi ở PREP_27. Vì vậy, kết quả thực nghiệm chủ yếu phản ánh các bản ghi ở trạng thái 0. Việc suy rộng sang giai đoạn tàu neo hoặc đã cập bến cần dữ liệu riêng.

## EDA 5 | Phân bố thời gian còn lại theo quý

Trong 96.998.859 bản ghi PREP_27, H1 chiếm 44,68% ở Q1 và 33,08% ở Q2. Tỷ trọng H4 tăng từ 8,88% lên 21,62% giữa hai quý này. Khi so sánh MAE giữa các quý, cần xem cả cơ cấu thời gian dự báo vì H4 có sai số lớn hơn nhiều so với H1. Đơn vị thống kê là bản ghi AIS, một chuyến có thể đóng góp nhiều bản ghi.

## EDA 6 | Tỷ lệ bản ghi thiếu ít nhất một trường

Tỷ lệ được tính bằng 100% trừ `completeness_rec_all_pct` của từng phiên bản. Q1 giảm từ 4,65% xuống 0,46%. Q3 có tỷ lệ thiếu sau xử lý cao nhất, 3,90%. RAW_18 và PREP_27 khác cả số trường và số dòng, nên chênh lệch phản ánh toàn bộ quy trình chọn lọc và xử lý dữ liệu.

## Fig3 | Đóng góp của từng cấu hình CatBoost (5 khoảng rời & tách nguồn sau RTMA Q1-Q4)

Delta MAE bằng MAE thử nghiệm trừ MAE đối chứng, tính bằng giờ. Ô âm cho biết MAE giảm. Bảng nhiệt 5 khoảng trong `fig3.png` giữ nguyên 100% nguồn `benchmark_5horizons_mean_std.csv` (mốc pre-RTMA 2026-12-10; đối chứng B0, riêng M2 dùng V0 và M6 dùng V0c cùng nguồn) và đánh dấu `(*)` ở 3 dòng có RTMA (`M4 RTMA_32`, `C2_Plus_M4_M8`, `C3_Full_Log1p`), không trừ chéo với bảng `09_/10_` mới. M8 EXP2 (không dùng RTMA) giảm MAE trên cả năm khoảng, từ 0,23 giờ ở H1 đến 7,30 giờ ở H4. M7 Adaptive giữ nguyên MAE điểm, cần đánh giá thêm độ bao phủ và độ rộng khoảng.

Phần đối chiếu sau RTMA Q1-Q4 được trình bày tách riêng ở đáy hình `fig3.png` theo đúng cùng nguồn `09_/10_` và `combined_3seed_mean_std.csv` (PR #40 / `0d54634`): `C0-C3` so với `C0` trên `All` lần lượt là `+0,00`, `-2,70`, `-2,60`, `-2,21` giờ; delta so với `B0` cùng nguồn `09_/10_` của CatBoost lần lượt là `M4` (`All +0,16`, `<=168h -0,19`, `>168h +1,57` giờ), `C2` (`-2,60`, `-1,04`, `-8,34` giờ) và `C3` (`-2,21`, `-3,40`, `+2,42` giờ).

## Fig5 | Phân bố sai số có dấu

Sai số bằng thời gian dự báo trừ thời gian thực. Biểu đồ hiển thị phân vị 1 đến 99 của hai mẫu gộp ở từng khoảng (nguồn Fold 3, seed 42, pre-RTMA 2026-12-10). Thống kê trong CSV dùng toàn bộ mẫu. Tại H4, trung vị sai số của B0 CatBoost là -279,35 giờ và của C3 XGBoost là -283,45 giờ. Cả hai có xu hướng dự báo tàu đến sớm ở nhóm này, cần thận trọng khi dùng để bố trí cầu cảng dài hạn.

## Fig6 | MAE và tỷ lệ dự báo lệch tối đa 3 giờ

Ở H1, B0 XGBoost đạt MAE 5,94 giờ và Within_3h 41,08%, còn C3 XGBoost đạt 3,94 giờ và 58,80% (nguồn `benchmark_5horizons_all_runs.csv` Fold 3, seed 42, mốc pre-RTMA 2026-12-10). Tại H4, MAE tương ứng là 435,15 và 435,21 giờ. Trục MAE dùng thang log. Hình 5 và 6 so sánh các tập đánh giá riêng, có số dòng khác nhau giữa B0 và C3. Kết luận về ý nghĩa thống kê cần dùng bảng ghép cặp.

## Fig9 M7+ | Độ bao phủ, độ rộng và chi phí cầu cảng

Mỗi hình ứng với một mô hình trong `m7plus.csv` (M7+ không dùng RTMA). Đường tham chiếu độ bao phủ là 90%. Với CatBoost tại H1, E4 Asym Norm đạt PICP 95,22%, MPIW 134,25 giờ và chi phí kỳ vọng 18.519,56 USD. Tại H4, PICP giảm còn 69,03% và chi phí lên 276.030,18 USD, cao hơn E0 Adaptive ở mức 189.683,04 USD. Khi đưa vào slide ROI, ghi rõ tên mô hình hoặc phạm vi tổng hợp.

### Hình tổng hợp dùng cho ROI và slide

Hình `fig9_m7plus_7models` lấy trung bình số học của bảy mô hình trong từng khoảng. E4 Asym Norm có chi phí kỳ vọng lần lượt 18.587, 37.296, 55.005, 90.944 và 276.640 USD từ H1 đến H4. Đây là mức chi phí, không phải khoản tiết kiệm. Ở H3, độ bao phủ chỉ đạt 87,05%, thấp hơn mục tiêu 90% dù chi phí thấp hơn E0 Adaptive. Ở H4, E4 vừa có chi phí cao hơn E0 Adaptive (190.290 USD), vừa có độ bao phủ thấp hơn (68,89% so với 83,48%). Kết quả ủng hộ việc đánh giá từng khoảng riêng trước khi chọn phương án điều độ.

## Bộ biểu đồ gốc Engine v2.1 của nhóm (`generate_charts_and_roi_3seeds.py`, đồng bộ `origin/main`)

| Tệp hình ảnh | Nội dung chính | Ghi chú nguồn sau RTMA Q1-Q4 |
| :--- | :--- | :--- |
| `fig1_engine_v2_architecture.png` / `.pdf` | Sơ đồ kiến trúc Engine v2.1 (3 Seeds `[42, 100, 999]`, `80/10/10` tách theo `trip_id`, `M1-M8`, `C0-C3`, Demo). | Không đổi. |
| `fig2_b0_7models_stratified.png` / `.pdf` | So sánh `MAE (Mean +/- Std)` 7 mô hình ở Baseline `B0` trên `All` và `LE_168h`. | `B0` không dùng RTMA; `XGBoost All 109.1404h`, `LE_168h 24.2287h`. |
| `fig3_delta_ablation_m1_m7.png` / `.pdf` | Biểu đồ cột Delta MAE 2 tầng (`All`, `LE_168h`) của `M1-M8`, `C2`, `C3` từ bảng `09_/10_`. | Đã cập nhật sau RTMA Q1-Q4 trên `origin/main` (`C2 CatBoost -2.600h / -1.039h`; `C3 XGBoost -1.973h / -3.284h`, `LE_168h = 20.9445h`). |
| `fig4_m6_m7_specialized_metrics.png` / `.pdf` | Chỉ số chuyên biệt `M6` (`AsymCost_w2_5` vs `Underprediction_pct`) và `M7` (`MPIW` & `PICP`). | `M6`, `M7` không dùng RTMA. |
| `fig7_dama_quarterly_before_after_6dims.png` / `.pdf` | Kiểm toán DAMA 6 chiều trước (`RAW_18`) và sau tiền xử lý (`PREP_27`) theo 4 quý `Q1-Q4`. | Không đổi. |
| `fig8_acctempo_diagnostic_plane.png` / `.pdf` | Mặt phẳng chẩn đoán AccTEMPO (`V0..V3`). | Đã cập nhật sau RTMA Q1-Q4 (`V2_Enriched_M3_M4 M1 = 0.8188 +/- 0.0011`, vượt `V1 0.8144`). |

## Nguồn và tái lập

- EDA 1-4 dùng các bảng tháng, mẫu khoảng cách, mã tàu và trạng thái trong `05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung` của nhóm. Đây là bộ hình mới thay cho các hình EDA 100 DPI. Các tệp CSV đi kèm giữ nguyên tên nguồn.
- EDA 5-6 dùng `CPU01_EDA` và `dama_quarterly_before_after_summary.csv`. `Fig3` và `Fig6` dùng `CPU02` với `benchmark_5horizons_mean_std.csv` (mốc pre-RTMA 2026-12-10), `combined_3seed_mean_std.csv` (sau RTMA Q1-Q4) và `benchmark_5horizons_all_runs.csv`.
- `Fig5` dùng `CPU03_Fig5_FromSource`. Tệp `fig5.csv` lưu thống kê tổng hợp. Muốn vẽ lại đường phân bố cần dự báo từng dòng của hai cấu hình. Chạy `generate_buoc4_fig5_fig6.py` với tham số là thư mục chứa hai tệp dự báo trong `seed_42`, hoặc chạy notebook `CPU03` với AIS và RTMA.
- Các hình theo mô hình dùng `CPU04_M7plus` và `m7_plus_summary_12strata.csv`. Hình tổng hợp dùng `m7plus.csv`. Chạy `python Ma_nguon/ve_bieu_do.py` để dựng lại EDA 1-6, `Fig3`, `Fig6` và `Fig9` từ `Du_lieu`. Cần `pandas`, `numpy` và `matplotlib`.

## Cập nhật RTMA Q1-Q4 cho Phần 4 và Phần 6 (Đợt ưu tiên 1 & 2)

AccTEMPO `V2_Enriched_M3_M4` đạt M1 trung bình `0,8188 +/- 0,0011`, tăng `0,0494` so với bản cũ (`0,7694`) và cao hơn `V1_Prep27_Clean` (`0,8144`).

![AccTEMPO](fig8_acctempo_diagnostic_plane.png)

Với CatBoost, C2 đạt MAE toàn tập `106,611` giờ và WAPE `71,971%`. C3 đạt MAE `21,038` giờ trong 168 giờ cuối (`C3 XGBoost` đạt `20,945` giờ). Thứ hạng SHAP Fold 3, seed 42 giữ nguyên (`max |delta mean_abs_shap| = 2,63e-11`).

![Đợt 24](Dot24_C3_TPE.png)

Trong 78 cấu hình Đợt 24 sau cập nhật RTMA Q1-Q4, CatBoost trộn theo mức bất đồng dẫn đầu Fold 1 và 2 với MAE `19,840` và `18,788` giờ (Fold 3 đạt `19,702` giờ). XGBoost trộn hai checkpoint dẫn đầu Fold 3 với `19,679` giờ. Trong nhóm `macro_hours`, XGBoost sau TPE đạt `19,988`, `19,384` và `19,989` giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Ở Đợt 27 sau cập nhật RTMA Q1-Q4, `CatBoost quantile_log` có MAE gộp trong 168 giờ cuối lần lượt là `20,869`, `19,696` và `20,272` giờ theo thứ tự Fold 1, 2 và 3 (`0-24h`: `4,139`, `3,383` và `3,295` giờ).

[Đối chiếu RTMA Q1-Q4 đầy đủ Đợt ưu tiên 1 & 2 (PR #40 / 0d54634 và PR #42 / f15adaa / 5bf548d)](../../../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

Đợt ưu tiên 2 (PR #42 / `f15adaa`) đã hoàn tất chạy lại trên RTMA Q1-Q4 cho Đợt 16 (`54/54` thư mục), Đợt 25 (`87/87` notebook) và Đợt 26 (`99/99` notebook + `1.836` dòng offline). Ở Đợt 25, `pooled_hours` tiệm cận `macro_hours`, lịch sử AIS 3 giờ (`hist3h`) cải thiện nhẹ `mae_log` cho GBDT (`CatBoost` `21,675 / 20,246 / 20,749` giờ; `LightGBM` `21,641 / 20,568 / 20,771` giờ), còn `physical` (`25,078-29,739` giờ) và `ordinal` (`20,704-24,631` giờ) đều tăng sai số. Ở Đợt 26 (đối chiếu mở rộng cho TV07), `quantile_log` vượt `c3_mae_log` trên cả 7 mô hình (`CatBoost` Fold 2 đạt `19,696` giờ, `LightGBM` `19,737` giờ, `TFT` `20,294` giờ) và `rf_blend_by_pred` cải thiện nhóm học sâu (`TFT` Fold 2 đạt `19,586` giờ), nhưng không cấu hình nào vượt cấu hình TPE dẫn đầu Đợt 24; các hướng `cal_*`, `weighted`, `soft_gate` và `ols_full` (`100,851-152,607` giờ) đều kém hơn và đặt ở Phụ lục.
