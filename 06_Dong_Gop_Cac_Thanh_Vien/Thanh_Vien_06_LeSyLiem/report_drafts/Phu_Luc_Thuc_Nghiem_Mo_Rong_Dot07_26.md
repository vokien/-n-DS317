# PHỤ LỤC. THỰC NGHIỆM MỞ RỘNG ĐỢT 07-26, KIỂM SOÁT RÒ RỈ VÀ TRUY XUẤT DỮ LIỆU

Phụ lục này tóm lược gọn mạch thực nghiệm mở rộng ngoài báo cáo chính từ *Đợt 07 đến Đợt 26* của đồ án *DS317.R11* (tập dữ liệu AIS đã *bút danh hóa*), giải trình các nhánh đã dừng do kiểm soát rò rỉ dữ liệu, cung cấp bảng đối chứng `3 fold x 7 mô hình` (và `9` mô hình bài báo của Đợt 16) sau cập nhật thời tiết *NOAA RTMA q1..q4*, đồng thời hướng dẫn cách truy xuất nhanh toàn bộ tệp nguồn.

## A.1. Tổng hợp vai trò và vị trí các đợt thực nghiệm 07-23

Các đợt thực nghiệm được tổ chức nối tiếp trên cùng bộ chia 3 mốc mở rộng thời gian (*Fold 1*: Q1->Q2, *Fold 2*: Q1-Q2->Q3, *Fold 3*: Q1-Q3->Q4), mã băm kiểm thử `eval_sha256` khớp 100% ở cả 9/9 cặp `(fold, seed)` (ngoại trừ Đợt 07 chỉ chạy Q1 và Đợt 08 chạy riêng Q4).

Bảng A.1. Tóm tắt chuỗi thực nghiệm mở rộng Đợt 07-23 (thư mục `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/`)

| Đợt | Thư mục mã nguồn | Vai trò chính | Trạng thái & kết luận tóm tắt |
| :--- | :--- | :--- | :--- |
| 07 | `07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1` | Dò siêu tham số Optuna trên Q1 (25 trial x 9 mô hình bài báo) | Hoàn tất; cấp tham số đầu vào cho Đợt 15-16 (không thay Eval Q4) |
| 08 | `08_Ensemble_C3` | Trộn dự báo từ trọng số sẵn có trên Q4 (`Fold 3`, `seed 42`) | Hoàn tất cục bộ; chuyển hướng sang đánh giá đủ 3 fold |
| 09 | `09_C3_XGBoost_Experiments` | Hiệu chỉnh phần dư, ablation M3, thử hàm mục tiêu `quantile` | Hoàn tất; `quantile_log` mạnh ở H1; hiệu chỉnh dịch điểm làm tăng MAE |
| 10 | `10_C3_Parallel` | Ablation M8 (`off/c10/full`) và đường dừng `macro_hours`/`pooled_hours` | Hoàn tất; phát hiện dừng theo giờ giảm mạnh sai số chặng 24-168h |
| 11 | `11_C3_Structural` | Đặc trưng tiếp cận bến 5 bản tin (`approach`) và `soft_gate 24h` | Hoàn tất; không vượt rõ C3 gốc |
| 12 | `12_C3_ETA` | Phần dư vật lý (`physical`), lịch sử 60 phút, phân tầng `ordinal` | Hoàn tất; `physical` và `ordinal` đều kém hơn C3 |
| 13 | `13_C3_History` | Cửa sổ lịch sử AIS nhân quả 3h, 6h, 12h | Hoàn tất; `hist3h` cải thiện nhẹ nhóm cây |
| 14 | `14_C3_Four_Horizons` | Đặc trưng GPS 60 phút và trộn 2 mốc dừng (`two_checkpoint`) | Hoàn tất; đặt nền móng cho trộn đa mốc ở Đợt 24 |
| 15 | `15_SOTA_Expanding` | Tái lập 9 mô hình bài báo trên 20 đặc trưng nền (3 fold) | Hoàn tất; dùng làm đối chứng không có C3/RTMA |
| 16 | `16_C3_Paper_Models` | Chạy 9 mô hình bài báo trên nền `C3` (68 job, RF 15 mảnh CPU) | Hoàn tất sau RTMA `q1..q4` (chi tiết tại Bảng A.2) |
| 17 | `17_C3_ETA_Refinement` | Checkpoint ngắn, chờ gần bến (`waiting`), RF 350 cây (33 mảnh) | Hoàn tất; `rf_blend_by_pred` hữu ích cho học sâu |
| 18 | `18_C3_Pipeline_Upgrade` | Trọng số ETA, độ tin cậy AIS, trộn theo mức bất đồng checkpoint | Hoàn tất; `disagreement_grouped_mix` giảm MAE cả 3 fold |
| 19 | `19_C3_Linear_Ensemble` | Trung bình đều 5 nguồn và hồi quy tuyến tính `OLS` tự do | Hoàn tất; `OLS` bùng nổ sai số; trung bình đều `2+3+4`, `3+5` ổn |
| 20 | `20_C3_OLS_Fit` | Thử học `OLS` từ dự báo trong mẫu (`Fit`) | *Dừng (`BATCH_SUSPENDED`), loại khỏi xếp hạng* |
| 21 | `21_C3_Optuna_Transfer` | Optuna `RandomSampler` 30 trial Fold 1 chuyển sang Fold 2-3 | Hoàn tất (`15/15` job); thắng baseline trên 12/12 ô khoảng x fold |
| 22 | `22_C3_Optuna_TPE` | Optuna `TPE` tuần tự 30 trial XGBoost trên Fold 1 | Hoàn tất (`30/30` trial); `Val_ES = 17.7911h` |
| 23 | `23_C3_Optuna_TPE_Folds23` | Mở rộng `TPE` Fold 2-3 cho XGBoost và Random Forest | XGB hoàn tất (`19.384 / 19.989h`); *RF TPE dừng ở 2/30* |

## A.2. Kiểm soát rò rỉ dữ liệu và các nhánh đã dừng

Trong quá trình mở rộng thực nghiệm, hai nhánh sau được chủ động ngắt để bảo vệ tính trung thực khoa học và tối ưu tài nguyên tính toán:
- *Đợt 20 (`20_C3_OLS_Fit` - trạng thái `BATCH_SUSPENDED`):* Thiết kế ban đầu cho 5 mô hình đã huấn luyện suy luận ngược trên chính tập `Fit` để làm đầu vào học trọng số `OLS` (*Ordinary Least Squares* - hồi quy bình phương tối thiểu). Khi phát hiện rủi ro rò rỉ dữ liệu trong mẫu (*in-sample leakage*, mô hình tầng 2 thiên vị nguồn bị khớp quá mức trên `Fit`), nhóm đã dừng ngay quá trình gửi bài tại `35/51` notebook CPU, đánh dấu treo `16` lượt còn lại và *loại bỏ hoàn toàn Đợt 20 khỏi mọi bảng xếp hạng hiệu năng*. Ghi nhận lưu tại tệp `20_C3_OLS_Fit/BATCH_SUSPENDED`.
- *Nhánh `Random Forest TPE` thuộc Đợt 23:* Hai phiên dò siêu tham số cho Random Forest trên Fold 2 và Fold 3 đã bị người dùng dừng tại mốc *2/30 trial* (`trial 1` lần lượt đạt `Val_ES = 17.8043h` và `17.0095h`) vì chi phí thời gian CPU quá cao so với lợi ích biên, nhằm tập trung toàn bộ tài nguyên cho 7 mô hình cốt lõi trong Đợt 24-26. Do chưa hoàn tất dò tham số, nhánh này không chạy đánh giá `Eval`.

## A.3. Bảng tóm lược 3 fold sau cập nhật RTMA q1..q4 (Đợt 16, Đợt 25 và Đợt 26)

Mọi giá trị dưới đây là sai số *MAE* (giờ, trung bình đều 3 seed `42, 100, 999`) trên tập kiểm thử `Eval` sau cập nhật thời tiết *NOAA RTMA q1..q4*, với `eval_sha256` khớp tuyệt đối 0 sai lệch trên 9/9 cặp `(fold, seed)`.

Bảng A.2. Đợt 16 (`16_C3_Paper_Models`) - 9 mô hình bài báo trên C3 sau RTMA q1..q4 (MAE gộp <= 168h / H1 0-24h, giờ)

| Mô hình bài báo trên C3 | Fold 1 (<=168h) | Fold 1 (0-24h) | Fold 2 (<=168h) | Fold 2 (0-24h) | Fold 3 (<=168h) | Fold 3 (0-24h) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 21.413 | 5.008 | 20.314 | 4.077 | 20.443 | 3.837 |
| LightGBM | 21.508 | 4.991 | 20.387 | 4.092 | 20.766 | 3.927 |
| RandomForest (350 cây) | 21.574 | 4.982 | 20.557 | 4.155 | 20.394 | 3.780 |
| CatBoost | 21.645 | 5.122 | 20.264 | 4.072 | 20.823 | 3.981 |
| BiLSTM_Attention | 23.319 | 6.293 | 21.278 | 5.305 | 21.914 | 6.142 |
| VATP_CNN_Attn_LSTM | 23.981 | 6.747 | 21.493 | 4.325 | 22.351 | 4.836 |
| GRU | 25.369 | 6.911 | 22.331 | 4.685 | 22.870 | 4.614 |
| TCN | 26.053 | 6.477 | 21.742 | 4.197 | 22.758 | 4.500 |
| Stacked_Ensemble_GBDT | 112.748 | 95.267 | 153.682 | 143.865 | 133.367 | 126.949 |

Nguồn: `So_Sanh_Truoc_Sau_RTMA_q1_q4.md` Mục 5.1 và `16_C3_Paper_Models/results/tong_hop_C3_va_cac_mo_hinh_bai_bao.md`. Lưu ý `Stacked_Ensemble_GBDT` không ràng buộc trọng số nên phân kỳ nặng (`112.748 - 153.682h`), tương tự `ols_full` ở Đợt 26.

Bảng A.3. Đợt 25 (`25_C3_Exp10_12_13_6Models`, kèm đối chứng XGBoost) - MAE gộp <= 168h sau RTMA q1..q4 (giờ)

| Mô hình | Fold | m8_c10 (mae_log) | m8_c10 (macro_hours) | m8_c10 (pooled_hours) | hist3h (mae_log) | ordinal | physical |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| LightGBM | F1 / F2 / F3 | 21.826 / 20.593 / 20.923 | 20.278 / 19.754 / 20.633 | 20.306 / 19.756 / 20.628 | 21.641 / 20.568 / 20.771 | 22.170 / 20.704 / 21.035 | 28.335 / 26.917 / 27.429 |
| CatBoost | F1 / F2 / F3 | 21.700 / 20.416 / 20.998 | 20.402 / 19.848 / 20.821 | 20.505 / 19.912 / 20.835 | 21.675 / 20.246 / 20.749 | 22.267 / 20.810 / 21.343 | 28.568 / 26.919 / 27.921 |
| XGBoost | F1 / F2 / F3 | 21.587 / 20.380 / 20.796 | 20.132 / 19.558 / 20.477 | 20.247 / 19.688 / 20.494 | 21.681 / 20.360 / 20.810 | 22.613 / 20.816 / 21.163 | 28.092 / 26.432 / 27.261 |
| Bi-LSTM | F1 / F2 / F3 | 23.143 / 20.555 / 21.858 | 22.766 / 20.326 / 21.474 | 22.766 / 20.326 / 21.474 | 23.273 / 20.629 / 21.538 | 24.631 / 21.715 / 22.277 | 29.000 / 26.002 / 26.708 |
| PatchTST | F1 / F2 / F3 | 22.824 / 21.334 / 22.534 | 23.034 / 21.082 / 22.126 | 23.034 / 21.082 / 22.126 | 23.642 / 21.209 / 22.163 | 23.794 / 22.060 / 23.193 | 29.739 / 26.076 / 27.338 |
| TFT | F1 / F2 / F3 | 22.845 / 20.366 / 21.321 | 21.959 / 20.195 / 21.307 | 21.959 / 20.195 / 21.370 | 23.295 / 21.161 / 21.655 | 23.810 / 22.056 / 23.287 | 28.056 / 25.078 / 26.197 |
| ST-GNN | F1 / F2 / F3 | 23.026 / 21.391 / 21.885 | 23.001 / 20.664 / 21.768 | 23.001 / 20.604 / 21.768 | 23.306 / 21.053 / 22.106 | 24.107 / 21.602 / 22.815 | 28.218 / 25.947 / 26.922 |

Nguồn: `25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md` (`87/87` job, `594` dòng Eval). Ghi chú: các hàng đối chứng đơn mô hình `XGBoost` được đọc trực tiếp từ đợt gốc `10/12/13` để đủ `7` mô hình.

Bảng A.4. Đợt 26 (`26_C3_Remaining_6Models`, đủ 7 mô hình) - MAE gộp <= 168h sau RTMA q1..q4 (giờ)

| Mô hình | Fold | c3_mae_log | quantile_log | rf_blend_by_pred | disagreement_grouped_mix | eq_3+5 | ols_full |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| LightGBM | F1 / F2 / F3 | 21.826 / 20.593 / 20.923 | 20.748 / 19.737 / 20.231 | 20.043 / 19.028 / 19.726 | 19.895 / 18.951 / 19.769 | 20.294 / 19.305 / 19.706 | 112.333 / 152.607 / 131.513 |
| CatBoost | F1 / F2 / F3 | 21.700 / 20.416 / 20.998 | 20.869 / 19.696 / 20.272 | 19.992 / 18.911 / 19.720 | 19.866 / 18.872 / 19.836 | 20.208 / 19.263 / 19.688 | 112.028 / 150.516 / 131.332 |
| XGBoost | F1 / F2 / F3 | 21.587 / 20.380 / 20.796 | 21.438 / 20.284 / 20.445 | 19.949 / 18.896 / 19.730 | 19.903 / 18.856 / 19.715 | - | 113.947 / 151.047 / 129.967 |
| Bi-LSTM | F1 / F2 / F3 | 23.143 / 20.555 / 21.858 | 22.717 / 20.582 / 21.143 | 21.601 / 19.848 / 20.611 | 22.705 / 20.271 / 21.322 | 21.547 / 19.911 / 20.534 | 105.245 / 150.266 / 131.594 |
| PatchTST | F1 / F2 / F3 | 22.824 / 21.334 / 22.534 | 22.810 / 21.039 / 21.437 | 21.669 / 20.301 / 20.954 | 22.616 / 20.865 / 22.142 | 21.577 / 20.285 / 20.913 | 105.835 / 149.546 / 133.148 |
| TFT | F1 / F2 / F3 | 22.845 / 20.388 / 21.321 | 23.606 / 20.294 / 21.790 | 21.372 / 19.586 / 20.667 | 22.049 / 20.143 / 21.283 | 21.282 / 19.674 / 20.451 | 100.851 / 151.258 / 132.703 |
| ST-GNN | F1 / F2 / F3 | 23.026 / 21.391 / 21.885 | 22.671 / 20.533 / 21.516 | 21.887 / 20.116 / 20.748 | 22.891 / 20.582 / 21.657 | 21.704 / 20.103 / 20.679 | 102.973 / 150.457 / 133.296 |

Nguồn: `26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md` (`99/99` job Kaggle + `1,836` dòng offline = `3,735` dòng Eval). Dấu `-` tại `XGBoost | eq_3+5` thể hiện bản tổng hợp gốc dùng cặp `3+5` cho 6 mô hình bổ sung (bản `XGBoost` gốc xem tại `19_C3_Linear_Ensemble/results/equal_weight_combinations.md`, đạt `19.661h` ở Fold 3). Nhánh `ols_full` bùng nổ trên cả 7 mô hình (`100.851 - 152.607h`) vì dùng sai số bình phương không ràng buộc bao gồm cả chuyến `> 168h`.

## A.4. Hướng dẫn truy xuất nhật ký experiment_log.csv và dữ liệu Đợt 24-26

Toàn bộ kết quả có thể kiểm tra chéo từ các tệp CSV/Markdown chính thức sau (đường dẫn tính từ gốc kho lưu trữ `đồ án - git/`):

Bảng A.5. Bản đồ tệp dữ liệu đối chứng và quy mô dòng

| Tệp dữ liệu | Quy mô | Nội dung và ghi chú ranh giới nguồn |
| :--- | :--- | :--- |
| `05_Output_Cac_Notebook/experiment_log.csv` | `352` dòng | `303` dòng thực nghiệm cốt lõi sau RTMA `q1..q4` (`04_Baseline_Ridge`: 2; `00_Baseline`: 7; `M1`: 21; `M2`: 35; `M3`: 42; `M4`: 7; `M5`: 42; `M6`: 42; `M7`: 14; `M8`: 28; `M8_3Seeds`: 35; `C0-C3`: 28) cộng `49` dòng `M7_Plus_Safe_Conformal` (`7` biến thể x `7` mô hình). Bản sao tại `DS317_R11_Nhom03_HoSoNopDoAn/06_Results/experiment_log.csv`. |
| `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md` | `78` cấu hình | Bảng Markdown đầy đủ `702` dòng đối chiếu 7 mô hình x 3 fold sau RTMA `q1..q4` (không có tệp CSV rời; dùng trực tiếp bảng tổng hợp và `dispatch_state_s1_s2tpe.json`). |
| `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/exp25_6models_eval.csv` | `594` dòng | Dữ liệu thô từng `(fold, seed, model, variant)` của Đợt 25 sau RTMA `q1..q4` (kèm `eval_sha256`, `cdf_crossing_pct`, `brier_24h..168h`); tóm tắt tại `tong_hop_mae_exp25.md`. |
| `02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/exp26_all_eval.csv` | `3,735` dòng | Toàn bộ kết quả Kaggle (`1,899` dòng) và offline (`1,836` dòng) của Đợt 26 sau RTMA `q1..q4`; kèm `exp26_offline_rf_linear.csv`, `exp26_offline_ols_weights.json`, `tong_hop_mae_exp26.md`. |
| `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md` | Toàn hệ | Biên bản đối chiếu trước/sau khi vá thời tiết NOAA RTMA `q1..q4` cho cả 75 notebook chính/demo và 254 job phụ lục (`Đợt 16/25/26`). |
| `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/` | `2,408` + `588` + `6,615` + `735` dòng | Phân rã 5 khoảng rời, `M7+` 12 tầng và kiểm định Wilcoxon-Holm (*lưu ý nguồn `pre-RTMA 2026-12-10`*). |
| `05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx` | `5` sheets | Mô hình tài chính 3 kịch bản (`Conservative`, `Base`, `Optimistic`), ghi rõ không cộng dồn `M7` và `M7+`. |

*Cách lọc nhanh `experiment_log.csv` (ví dụ bằng Excel hoặc Python `pandas`):* lọc cột `Run_Group == "10_Combined_Enrichment/Ket_Hop_Module_3Seeds"` để xem `28` dòng `C0-C3`; lọc `Experiment == "M7_Plus_Conformal"` để xem `49` dòng `M7+`; lọc cột `eval_sha256` trong CSV Đợt 25-26 để xác nhận tính nhất quán của tập kiểm thử trên cả 9 cặp `(fold, seed)`.
