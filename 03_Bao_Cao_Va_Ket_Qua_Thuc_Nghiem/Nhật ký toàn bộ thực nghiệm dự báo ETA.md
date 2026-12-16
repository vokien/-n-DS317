# Nhật ký toàn bộ thực nghiệm dự báo ETA

Bản tổng hợp cập nhật ngày 15/12/2026. Tài liệu hợp nhất toàn bộ mạch thực nghiệm của đồ án DS317 theo đúng trình tự phát triển: từ các mốc baseline tuyến tính BTVN (`RAW_18`, `BASE_22`, `PREP_27`), bộ chuẩn hóa `Engine v2.1` (`00_Baseline B0`, ablation `M1`–`M8`, kết hợp tích lũy `C1`–`C3`, phân tích bổ sung và `M7+`), cho đến chuỗi tái lập bài báo và nâng cấp `C3` từ Đợt `07` đến Đợt `23`.

**Quy chuẩn báo cáo bảng MAE.** Mọi bảng đối chiếu `Eval` theo bốn khoảng rời sử dụng sáu cột `Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h` (đơn vị giờ), tách riêng **Fold 1**, **Fold 2**, **Fold 3**, lấy trung bình đều ba seed `42`, `100`, `999`. Nếu cấu hình chưa chạy `Eval` hoặc thiếu seed nào sẽ ghi rõ seed thiếu và đánh dấu `chưa đủ dữ liệu`. Các chỉ số toàn cục (`All`, `LE_168h`, `GT_168h`, `PICP`, `MPIW`, `AsymCost`) hoặc chỉ số `Val_ES` dùng để chọn siêu tham số được tách rõ phạm vi khỏi bảng `Eval` 3-seed.

---

## Phần A · Tiền xử lý, Baseline và Ablation 8 Module (`Engine v2.1 · 3 Seeds`)

## 00a. Baseline tuyến tính trên ba phiên bản dữ liệu BTVN (`DS317_04` & `DS317_Tong_Hop_Xuat_So_Lieu_BTVN`)

**Thiết kế.** Thiết lập mốc tối thiểu bằng `Dummy_Median` và `Ridge_Streaming` (`Ridge_Alpha1_RawCC` trong `DS317_04`) trước khi chuyển sang hệ benchmark học máy sâu `Engine v2.1`. Thực nghiệm chạy trên tập kiểm thử theo phiên bản dữ liệu: `01_ban_tho_18_thuoc_tinh` (`RAW_18`: `47.319.756` dòng; hoặc `44.348.487` dòng complete-case ở `DS317_04`), `02_ban_nen_tang_22_thuoc_tinh` (`BASE_22`: `24.192.474` dòng), và `03_ban_tien_xu_ly_27_thuoc_tinh` (`PREP_27`: `24.192.474` dòng).

**Quan sát.**
- Trên complete-case `RAW_18` (`DS317_04`, `44.348.487` dòng): `Dummy_Median_RawCC` đạt `MAE_All = 152,0931h` (`RMSE = 288,9898h`), còn `Ridge_Alpha1_RawCC` đạt `MAE_All = 175,3380h` (`RMSE = 280,7384h`, `R2 = -0,0001`).
- Trên bộ tổng hợp 3 phiên bản BTVN (`benchmark_results_all_versions.csv`): `Ridge_Streaming` giảm `MAE_All` từ `182,7877h` (`RAW_18`) xuống `135,4500h` (`BASE_22`) và `134,2176h` (`PREP_27`, `R2 = 0,1142`), cho thấy tiền xử lý loại bỏ neo đậu và tạo biến hình học khoảng cách cải thiện rõ chất lượng tuyến tính, nhưng mô hình tuyến tính vẫn sai số lớn ở dải ngắn `0–24h` (`57,3181h` ở `PREP_27`).
- **Phạm vi dữ liệu:** Chuỗi BTVN chạy trên tập kiểm thử toàn cục Q1–Q4 (không chia 3 fold × 3 seed theo giao thức `Engine v2.1`), nên thiếu các ô `Eval` tách riêng theo Fold 1–3 và seed `42, 100, 999`.

[Kết quả Ridge RawCC](../05_Output_Cac_Notebook/04_DS317_04_Baseline_Ridge/results/benchmark_results_raw_complete_case.csv) · [So sánh 3 phiên bản BTVN](../05_Output_Cac_Notebook/06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/BENCHMARK_3_VERSIONS/benchmark_results_all_versions.csv) · [MAE theo 5 khoảng BTVN](../05_Output_Cac_Notebook/06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/BENCHMARK_3_VERSIONS/benchmark_by_horizon.csv)

## 00b. Baseline chuẩn `00_Baseline / B0` · Giao thức `Engine v2.1` (3 Seeds × 3 Folds)

**Thiết kế.** Dùng `20` đặc trưng nền (`Num_Features = 20`), chia `80/10/10` (`Fit`/`Val_ES`/`Val_Cal`) hoàn toàn theo `trip_id` để chống rò rỉ dữ liệu, đánh giá trên `Eval` qua `3 fold × 3 seed (42, 100, 999)` với `7` kiến trúc: `XGBoost`, `CatBoost`, `LightGBM`, `Bi-LSTM`, `ST-GNN`, `PatchTST`, `TFT`.

**Quan sát.** Trên bình diện toàn cục `All`, `XGBoost` dẫn đầu về `MAE_All` (`109,1404 ± 3,1548h`) và `LE_168h MAE` (`24,2287 ± 0,3602h`); `CatBoost` theo sát (`All = 109,2108 ± 3,7896h`, `AsymCost = 176.153,90`, `R2_All = 0,0275`). Độ phủ Conformal 90% toàn cục đạt `92,25%–92,55%` (`LE_168h`: `94,14%–94,55%`).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| B0 · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| B0 · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| B0 · LightGBM | 7,530 | 18,177 | 30,703 | 62,159 | 25,142 |
| B0 · PatchTST | 6,774 | 19,629 | 31,858 | 62,810 | 25,455 |
| B0 · ST-GNN | 8,062 | 18,954 | 29,864 | 61,222 | 25,231 |
| B0 · TFT | 6,406 | 18,083 | 32,954 | 64,962 | 25,576 |
| B0 · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| B0 · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| B0 · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| B0 · LightGBM | 6,904 | 16,903 | 29,729 | 64,400 | 24,594 |
| B0 · PatchTST | 5,559 | 17,245 | 30,744 | 66,496 | 24,683 |
| B0 · ST-GNN | 7,346 | 17,952 | 30,316 | 63,013 | 24,815 |
| B0 · TFT | 6,190 | 16,292 | 29,498 | 62,931 | 23,834 |
| B0 · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| B0 · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| B0 · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| B0 · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| B0 · PatchTST | 5,578 | 16,233 | 28,527 | 61,737 | 23,628 |
| B0 · ST-GNN | 6,618 | 16,879 | 30,731 | 61,338 | 24,435 |
| B0 · TFT | 6,868 | 16,332 | 29,666 | 59,530 | 23,822 |
| B0 · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |

## 01. `M1` · Lọc ngoại lai và làm sạch nhiễu AIS (`M1_Outlier`)

**Thiết kế.** Lọc bước nhảy GPS tuần tự nhân quả trong từng `trip_id` ở hai ngưỡng: `m1_a` (vận tốc suy ra `> 45 kn` trong khoảng `(0, 60]` phút, giữ `99,6447%` số dòng và `100%` số chuyến) và `m1_b` (`> 30 kn` đồng thời vượt `max(SOG_t, SOG_{t-1}) > 20 kn`, giữ `99,6313%` số dòng). Đối chiếu trên giao dòng chung `Common_Rows` kèm kiểm định Wilcoxon theo `trip_id` (Holm-Bonferroni).

**Quan sát.** Trên `XGBoost`, `m1_a` giảm nhẹ `MAE_All` (`109,1274 -> 109,0195h`) và `LE_168h` (`-0,1121h` trên `Common_Rows`); trên `Bi-LSTM`, `m1_b` giảm `-0,6169h` trên `Common_Rows All` (thắng `3/3` seed) còn `m1_a` giảm `-0,4771h`.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| m1_a · Bi-LSTM | 6,893 | 19,393 | 32,327 | 63,130 | 25,585 |
| m1_a · CatBoost | 7,582 | 18,500 | 31,901 | 62,467 | 25,463 |
| m1_a · LightGBM | 7,464 | 18,229 | 30,939 | 62,309 | 25,185 |
| m1_a · XGBoost | 7,168 | 18,350 | 31,433 | 61,171 | 24,901 |
| m1_b · Bi-LSTM | 7,176 | 19,007 | 30,990 | 62,481 | 25,289 |
| m1_b · CatBoost | 7,628 | 18,390 | 31,338 | 62,056 | 25,288 |
| m1_b · LightGBM | 7,535 | 18,494 | 30,925 | 62,462 | 25,303 |
| m1_b · XGBoost | 7,354 | 18,458 | 30,949 | 61,038 | 24,902 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| m1_a · Bi-LSTM | 6,047 | 17,334 | 30,518 | 65,689 | 24,692 |
| m1_a · CatBoost | 7,024 | 17,141 | 30,258 | 64,059 | 24,700 |
| m1_a · LightGBM | 6,807 | 16,930 | 29,610 | 64,243 | 24,510 |
| m1_a · XGBoost | 6,835 | 16,936 | 29,433 | 64,827 | 24,631 |
| m1_b · Bi-LSTM | 5,479 | 17,138 | 31,121 | 64,683 | 24,320 |
| m1_b · CatBoost | 7,118 | 17,252 | 30,109 | 64,691 | 24,882 |
| m1_b · LightGBM | 6,904 | 17,037 | 30,016 | 64,634 | 24,717 |
| m1_b · XGBoost | 6,815 | 16,997 | 29,204 | 64,553 | 24,551 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| m1_a · Bi-LSTM | 5,493 | 16,687 | 28,531 | 59,739 | 23,237 |
| m1_a · CatBoost | 6,305 | 16,556 | 28,857 | 58,509 | 23,311 |
| m1_a · LightGBM | 6,086 | 16,362 | 28,631 | 59,060 | 23,274 |
| m1_a · XGBoost | 6,046 | 16,369 | 28,290 | 58,685 | 23,127 |
| m1_b · Bi-LSTM | 5,015 | 16,409 | 28,894 | 60,409 | 23,163 |
| m1_b · CatBoost | 6,319 | 16,548 | 29,572 | 59,340 | 23,593 |
| m1_b · LightGBM | 6,106 | 16,403 | 28,418 | 58,923 | 23,232 |
| m1_b · XGBoost | 5,862 | 16,385 | 28,523 | 59,072 | 23,168 |

## 02. `M2` · Điền khuyết dữ liệu nhân quả (`M2_Impute`)

**Thiết kế.** Đánh giá hai tầng: (1) khôi phục thuộc tính thân vỏ (`Mask-and-Recover` 20 lần lặp) với `cascade_3level` so với `type_min30`/`group`/`global`/`zero`; (2) điền khuyết chuỗi quỹ đạo nhân quả `ffill(limit=6)` theo từng `trip_id` (`V1_Solo_Goc`, `V2_Solo_NoiSuy`, `V3_Solo_HinhHoc`, `V4_Full_Combined`) đối chiếu `V0_Baseline` nội bộ.

**Quan sát.** `cascade_3level` giảm mạnh sai số khôi phục so với `type_min30` (`draft`: `1,6909m -> 1,0601m`; `length`: `42,0608m -> 7,3964m`; `width`: `5,9251m -> 1,0374m`). Trên ETA, khi triệt tiêu nội suy tương lai, tác động đơn lẻ của M2 dao động quanh mốc `B0` (`V3_Solo_HinhHoc CatBoost`: `108,9703h`; `V4_Full_Combined Bi-LSTM`: `109,8007h`), đóng vai trò tiền điều kiện dữ liệu sạch để tính hình học cho `M3`.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0_Baseline · Bi-LSTM | 6,558 | 18,479 | 31,001 | 62,344 | 24,886 |
| V0_Baseline · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| V0_Baseline · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| V3_Solo_HinhHoc · Bi-LSTM | 6,697 | 19,320 | 31,890 | 62,609 | 25,319 |
| V3_Solo_HinhHoc · CatBoost | 7,554 | 18,428 | 31,763 | 62,391 | 25,406 |
| V3_Solo_HinhHoc · XGBoost | 7,339 | 18,494 | 31,129 | 61,127 | 24,959 |
| V4_Full_Combined · Bi-LSTM | 7,564 | 20,580 | 32,742 | 63,516 | 26,288 |
| V4_Full_Combined · CatBoost | 7,717 | 18,715 | 31,287 | 61,962 | 25,379 |
| V4_Full_Combined · XGBoost | 7,406 | 18,609 | 31,030 | 60,970 | 24,967 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0_Baseline · Bi-LSTM | 6,593 | 16,555 | 29,352 | 64,885 | 24,428 |
| V0_Baseline · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| V0_Baseline · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| V3_Solo_HinhHoc · Bi-LSTM | 7,091 | 16,627 | 29,165 | 64,706 | 24,592 |
| V3_Solo_HinhHoc · CatBoost | 7,023 | 17,085 | 29,932 | 64,198 | 24,675 |
| V3_Solo_HinhHoc · XGBoost | 8,273 | 17,056 | 28,742 | 63,728 | 24,919 |
| V4_Full_Combined · Bi-LSTM | 6,497 | 16,631 | 28,675 | 64,472 | 24,224 |
| V4_Full_Combined · CatBoost | 7,101 | 17,187 | 30,293 | 64,283 | 24,801 |
| V4_Full_Combined · XGBoost | 6,630 | 16,780 | 29,240 | 64,731 | 24,470 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0_Baseline · Bi-LSTM | 5,644 | 17,068 | 28,469 | 60,226 | 23,488 |
| V0_Baseline · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| V0_Baseline · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| V3_Solo_HinhHoc · Bi-LSTM | 5,349 | 16,712 | 29,510 | 61,155 | 23,632 |
| V3_Solo_HinhHoc · CatBoost | 6,255 | 16,568 | 29,739 | 59,554 | 23,651 |
| V3_Solo_HinhHoc · XGBoost | 5,974 | 16,419 | 28,755 | 59,210 | 23,288 |
| V4_Full_Combined · Bi-LSTM | 6,018 | 16,353 | 27,177 | 58,453 | 22,916 |
| V4_Full_Combined · CatBoost | 6,381 | 16,545 | 29,069 | 58,554 | 23,394 |
| V4_Full_Combined · XGBoost | 5,969 | 16,458 | 28,766 | 59,158 | 23,288 |

## 03. `M3` · Tạo đặc trưng động học và tương tác (`M3_Features`)

**Thiết kế.** Ablation `6` nhóm biến thể (`378` lượt = `6 × 7 × 3 × 3`): `EXP1_G1_Berth` (27 feats, hướng tiếp cận cảng), `EXP2_G2_Hydrodynamics` (25 feats), `EXP3_G3_NonlinearETA` (23 feats), `EXP4_G4_Differentials` (23 feats), `EXP5_G5_RollingStats` (22 feats), và `EXP6_ALL_Combined` (40 feats).

**Quan sát.** `EXP1_G1_Berth` là nhóm đóng góp mạnh nhất: `CatBoost` giảm `MAE_All` xuống `106,2916 ± 3,6147h` (`-2,9192h` / `-2,67%` vs `B0`, `LE_168h R2 = 0,1303`), `XGBoost` đạt `106,4830h`. `EXP6_ALL_Combined` đạt `LE_168h MAE` tốt nhất nhóm M3 trên `XGBoost` (`23,2350 ± 0,0970h`, `-4,10%`). Hai nhóm `EXP2_G2` và `EXP5_G5` đứng riêng ít tạo lợi ích.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_G1_Berth · CatBoost | 7,079 | 17,872 | 30,277 | 59,567 | 24,258 |
| EXP1_G1_Berth · XGBoost | 6,861 | 18,475 | 30,395 | 59,168 | 24,229 |
| EXP3_G3_NonlinearETA · CatBoost | 7,164 | 18,211 | 30,901 | 60,574 | 24,677 |
| EXP3_G3_NonlinearETA · XGBoost | 6,858 | 17,958 | 30,258 | 60,418 | 24,369 |
| EXP4_G4_Differentials · CatBoost | 7,369 | 17,855 | 30,378 | 60,311 | 24,557 |
| EXP4_G4_Differentials · XGBoost | 7,062 | 17,917 | 29,799 | 58,958 | 24,058 |
| EXP6_ALL_Combined · CatBoost | 7,119 | 18,299 | 30,658 | 59,742 | 24,465 |
| EXP6_ALL_Combined · XGBoost | 6,810 | 18,287 | 30,033 | 58,777 | 24,028 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_G1_Berth · CatBoost | 6,618 | 16,464 | 28,768 | 61,526 | 23,633 |
| EXP1_G1_Berth · XGBoost | 6,265 | 16,268 | 28,349 | 62,197 | 23,520 |
| EXP3_G3_NonlinearETA · CatBoost | 6,754 | 16,802 | 29,566 | 62,977 | 24,186 |
| EXP3_G3_NonlinearETA · XGBoost | 6,496 | 16,529 | 28,022 | 62,505 | 23,707 |
| EXP4_G4_Differentials · CatBoost | 6,804 | 16,537 | 28,936 | 62,140 | 23,880 |
| EXP4_G4_Differentials · XGBoost | 6,352 | 16,252 | 28,522 | 62,096 | 23,565 |
| EXP6_ALL_Combined · CatBoost | 7,182 | 16,347 | 28,871 | 60,573 | 23,652 |
| EXP6_ALL_Combined · XGBoost | 6,181 | 16,257 | 28,432 | 61,675 | 23,386 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_G1_Berth · CatBoost | 6,340 | 16,162 | 28,527 | 56,732 | 22,809 |
| EXP1_G1_Berth · XGBoost | 5,658 | 15,938 | 27,681 | 57,112 | 22,443 |
| EXP3_G3_NonlinearETA · CatBoost | 6,179 | 16,659 | 28,951 | 57,940 | 23,175 |
| EXP3_G3_NonlinearETA · XGBoost | 5,656 | 16,234 | 27,908 | 58,118 | 22,765 |
| EXP4_G4_Differentials · CatBoost | 6,011 | 16,064 | 28,801 | 57,567 | 22,869 |
| EXP4_G4_Differentials · XGBoost | 5,724 | 16,173 | 28,137 | 57,735 | 22,714 |
| EXP6_ALL_Combined · CatBoost | 5,967 | 16,256 | 28,254 | 56,481 | 22,577 |
| EXP6_ALL_Combined · XGBoost | 5,728 | 15,911 | 27,689 | 56,980 | 22,440 |

## 04. `M4` · Tích hợp thời tiết ngoại sinh NOAA RTMA 2025 (`M4_RTMA`)

**Thiết kế.** Ghép nhân quả `12` biến khí tượng NOAA RTMA (`RTMA_32`, `32` feats) từ sidecar `10.904.427` dòng (nhiệt độ, tốc độ gió, gió giật, gió ngược, gió ngang...), học median điền khuyết chỉ trên tập `Fit`.

**Quan sát.** `TFT` cải thiện mạnh nhất ở tầng toàn cục `All`: `MAE_All` giảm từ `110,8330 ± 3,7653h` xuống `107,6600 ± 0,7326h` (`-3,1730h` / `-2,86%`, `AsymCost` giảm `-5,22%` xuống `171.329,35`), đặc biệt nổi bật ở `>72–168h` của Fold 1 (`57,581h`) và Fold 2 (`55,278h`). Ở tầng `LE_168h`, `LightGBM` (`23,9544h`) và `XGBoost` (`24,0934h`) đều cải thiện so với `B0`.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| RTMA_32 · Bi-LSTM | 7,732 | 18,391 | 33,066 | 65,027 | 26,233 |
| RTMA_32 · CatBoost | 7,942 | 18,059 | 31,019 | 61,858 | 25,266 |
| RTMA_32 · LightGBM | 7,943 | 18,355 | 30,693 | 61,331 | 25,170 |
| RTMA_32 · PatchTST | 6,855 | 17,568 | 30,933 | 63,017 | 24,944 |
| RTMA_32 · ST-GNN | 11,244 | 20,777 | 31,168 | 56,914 | 26,202 |
| RTMA_32 · TFT | 13,912 | 20,849 | 32,056 | 57,581 | 27,580 |
| RTMA_32 · XGBoost | 7,914 | 18,616 | 31,194 | 60,588 | 25,117 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| RTMA_32 · Bi-LSTM | 5,786 | 14,850 | 28,566 | 64,369 | 23,508 |
| RTMA_32 · CatBoost | 6,806 | 16,141 | 28,210 | 61,351 | 23,536 |
| RTMA_32 · LightGBM | 6,707 | 15,893 | 27,785 | 61,197 | 23,338 |
| RTMA_32 · PatchTST | 5,181 | 15,484 | 29,368 | 63,980 | 23,391 |
| RTMA_32 · ST-GNN | 7,475 | 16,015 | 27,728 | 59,977 | 23,420 |
| RTMA_32 · TFT | 9,319 | 16,178 | 27,659 | 55,278 | 23,239 |
| RTMA_32 · XGBoost | 6,548 | 15,943 | 27,928 | 62,144 | 23,513 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| RTMA_32 · Bi-LSTM | 5,961 | 15,870 | 28,651 | 60,866 | 23,530 |
| RTMA_32 · CatBoost | 6,477 | 16,633 | 29,836 | 59,204 | 23,700 |
| RTMA_32 · LightGBM | 6,180 | 16,439 | 28,941 | 58,950 | 23,355 |
| RTMA_32 · PatchTST | 5,581 | 17,551 | 30,558 | 61,827 | 24,201 |
| RTMA_32 · ST-GNN | 6,714 | 17,843 | 31,046 | 61,137 | 24,666 |
| RTMA_32 · TFT | 6,416 | 16,649 | 30,533 | 61,811 | 24,367 |
| RTMA_32 · XGBoost | 5,977 | 16,654 | 29,434 | 59,616 | 23,529 |

## 05. `M5` · Chọn lọc đặc trưng MI và biến đổi mục tiêu `log1p` (`M5_Selection`)

**Thiết kế.** Quét `6` biến thể × `7` mô hình (`378` lượt): rút gọn đặc trưng theo Mutual Information trên thang giờ (`S1_mi16_raw` 16 feats, `S2_mi12_raw` 12 feats), biến đổi mục tiêu `log1p(Target_Hours)` (`T1_all20_log1p`, `ST1_mi16_log1p`, `ST2_mi12_log1p`), và đối chứng Duan smearing (`T1_all20_log1p_smear`, hiệu chỉnh kỳ vọng bằng hệ số smearing trên `Val_Cal`).

**Quan sát.** Biến đổi `log1p` tạo bước nhảy lớn trên dải tác nghiệp `≤168h`: `ST1_mi16_log1p CatBoost` đạt `LE_168h = 21,6887h` (`-2,7474h` / `-11,24%` so với `B0`, `LE_168h R2 = 0,1777`). Ngược lại, `T1_all20_log1p_smear` cải thiện đuôi dài `GT_168h` (`CatBoost`: `415,08h`, `R2_All = 0,0717`, `AsymCost = 157.693,95`) nhưng đẩy vọt sai số trên `≤168h` lên `43,27h–49,38h`, nên nhánh `log1p` không smearing được chọn cho bài toán điều độ cầu bến.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| S1_mi16_raw · CatBoost | 7,602 | 18,615 | 31,426 | 61,941 | 25,324 |
| S1_mi16_raw · XGBoost | 7,328 | 18,617 | 31,211 | 61,151 | 25,002 |
| ST1_mi16_log1p · CatBoost | 5,156 | 15,364 | 27,700 | 58,786 | 22,367 |
| ST1_mi16_log1p · XGBoost | 5,119 | 15,596 | 27,947 | 58,855 | 22,449 |
| ST2_mi12_log1p · CatBoost | 5,274 | 15,632 | 27,879 | 58,431 | 22,423 |
| ST2_mi12_log1p · XGBoost | 5,128 | 15,650 | 28,398 | 59,018 | 22,560 |
| T1_all20_log1p · CatBoost | 5,188 | 15,506 | 27,610 | 58,506 | 22,337 |
| T1_all20_log1p · XGBoost | 5,163 | 15,681 | 27,916 | 58,941 | 22,500 |
| T1_all20_log1p_smear · CatBoost | 17,892 | 46,057 | 65,135 | 101,680 | 49,142 |
| T1_all20_log1p_smear · XGBoost | 17,823 | 46,343 | 65,369 | 102,475 | 49,383 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| S1_mi16_raw · CatBoost | 7,159 | 17,113 | 29,828 | 64,218 | 24,726 |
| S1_mi16_raw · XGBoost | 6,701 | 16,800 | 29,479 | 65,184 | 24,630 |
| ST1_mi16_log1p · CatBoost | 4,518 | 14,303 | 26,127 | 59,974 | 21,564 |
| ST1_mi16_log1p · XGBoost | 4,512 | 14,345 | 26,157 | 60,266 | 21,633 |
| ST2_mi12_log1p · CatBoost | 4,547 | 14,388 | 26,149 | 59,978 | 21,597 |
| ST2_mi12_log1p · XGBoost | 4,533 | 14,494 | 26,345 | 60,368 | 21,721 |
| T1_all20_log1p · CatBoost | 4,514 | 14,249 | 26,099 | 60,033 | 21,559 |
| T1_all20_log1p · XGBoost | 4,546 | 14,453 | 26,359 | 60,419 | 21,737 |
| T1_all20_log1p_smear · CatBoost | 16,559 | 42,695 | 62,820 | 105,300 | 47,767 |
| T1_all20_log1p_smear · XGBoost | 16,644 | 43,055 | 63,633 | 106,082 | 48,163 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| S1_mi16_raw · CatBoost | 6,335 | 16,571 | 29,257 | 58,801 | 23,457 |
| S1_mi16_raw · XGBoost | 5,953 | 16,429 | 28,842 | 59,211 | 23,293 |
| ST1_mi16_log1p · CatBoost | 3,969 | 14,421 | 26,405 | 57,167 | 21,236 |
| ST1_mi16_log1p · XGBoost | 3,936 | 14,456 | 26,278 | 57,166 | 21,211 |
| ST2_mi12_log1p · CatBoost | 4,051 | 14,528 | 26,439 | 57,245 | 21,320 |
| ST2_mi12_log1p · XGBoost | 4,039 | 14,652 | 26,629 | 57,340 | 21,386 |
| T1_all20_log1p · CatBoost | 3,968 | 14,411 | 26,300 | 57,303 | 21,250 |
| T1_all20_log1p · XGBoost | 3,922 | 14,448 | 26,519 | 57,357 | 21,280 |
| T1_all20_log1p_smear · CatBoost | 14,629 | 38,826 | 57,618 | 93,042 | 43,277 |
| T1_all20_log1p_smear · XGBoost | 14,537 | 38,653 | 57,688 | 93,305 | 43,265 |

## 06. `M6` · Hàm mất mát bất đối xứng (`M6_AsymLoss`)

**Thiết kế.** Quét `6` mức trọng số phạt dự báo sớm $\alpha \in \{0,0; 0,5; 1,0; 1,5; 2,0; 2,5\}$ (`V0c_a0.0`, `A0.5_a0.5`, `V1_a1.0`, `V2_a1.5`, `A2.0_a2.0`, `V3_a2.5`) trên cả `7` mô hình (`378` lượt). Theo dõi đánh đổi giữa chi phí phạt bất đối xứng `AsymCost (w=2.5)`, tỷ lệ dự báo thiếu `Underprediction` và MAE theo các khoảng ≤168h.

**Quan sát.** Khi tăng $\alpha$ từ `0,0 -> 2,5`, cả `7/7` mô hình giảm đều đặn `AsymCost` và `Underprediction`: tại `V3_a2.5`, `ST-GNN` đạt `AsymCost = 168.766,84` (`-5,10%` vs `V0c`), `CatBoost` giảm `Underprediction` từ `49,91%` xuống `40,73%` (`-9,18 pp`). Tuy nhiên việc kéo dịch dự báo lên để tránh tới sớm làm tăng MAE điểm trên mọi khoảng `≤168h`.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0c_a0.0 · CatBoost | 7,599 | 18,588 | 31,859 | 61,938 | 25,375 |
| V0c_a0.0 · ST-GNN | 8,712 | 20,424 | 30,829 | 60,468 | 25,799 |
| V0c_a0.0 · XGBoost | 8,126 | 18,338 | 30,668 | 60,410 | 25,039 |
| V1_a1.0 · CatBoost | 10,309 | 22,854 | 36,822 | 65,831 | 29,002 |
| V1_a1.0 · ST-GNN | 9,856 | 23,647 | 36,911 | 66,564 | 29,170 |
| V1_a1.0 · XGBoost | 9,312 | 21,770 | 33,863 | 62,438 | 27,188 |
| V3_a2.5 · CatBoost | 12,560 | 27,561 | 42,438 | 70,191 | 32,727 |
| V3_a2.5 · ST-GNN | 12,442 | 28,431 | 41,050 | 67,616 | 32,104 |
| V3_a2.5 · XGBoost | 11,268 | 25,585 | 37,568 | 64,464 | 29,814 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0c_a0.0 · CatBoost | 7,467 | 17,327 | 30,286 | 64,852 | 25,110 |
| V0c_a0.0 · ST-GNN | 7,138 | 18,345 | 32,401 | 65,453 | 25,591 |
| V0c_a0.0 · XGBoost | 6,963 | 16,974 | 29,534 | 64,776 | 24,700 |
| V1_a1.0 · CatBoost | 9,714 | 21,866 | 35,506 | 68,941 | 28,680 |
| V1_a1.0 · ST-GNN | 10,700 | 23,340 | 35,812 | 67,472 | 29,150 |
| V1_a1.0 · XGBoost | 9,463 | 20,952 | 33,119 | 67,144 | 27,647 |
| V3_a2.5 · CatBoost | 12,348 | 27,064 | 42,664 | 75,903 | 33,424 |
| V3_a2.5 · ST-GNN | 12,981 | 26,407 | 39,818 | 71,286 | 32,142 |
| V3_a2.5 · XGBoost | 11,195 | 25,111 | 37,951 | 70,751 | 30,751 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| V0c_a0.0 · CatBoost | 6,461 | 16,699 | 29,666 | 59,251 | 23,700 |
| V0c_a0.0 · ST-GNN | 7,083 | 17,858 | 30,421 | 59,151 | 24,295 |
| V0c_a0.0 · XGBoost | 5,837 | 16,480 | 28,997 | 59,393 | 23,320 |
| V1_a1.0 · CatBoost | 8,329 | 20,032 | 33,564 | 62,709 | 26,523 |
| V1_a1.0 · ST-GNN | 9,289 | 20,313 | 33,856 | 62,103 | 26,862 |
| V1_a1.0 · XGBoost | 7,679 | 18,903 | 30,309 | 59,489 | 24,824 |
| V3_a2.5 · CatBoost | 10,376 | 23,591 | 36,929 | 66,034 | 29,366 |
| V3_a2.5 · ST-GNN | 12,855 | 24,934 | 38,486 | 65,451 | 30,775 |
| V3_a2.5 · XGBoost | 9,332 | 22,606 | 34,324 | 62,406 | 27,511 |

## 07. `M7` · Gom cụm hành trình và hiệu chuẩn Conformal thích ứng (`M7_Intervals`)

**Thiết kế.** So sánh hiệu chuẩn Conformal toàn cục (`M7_Global`) với hiệu chuẩn thích ứng theo `8` cụm (`4` chặng cự ly `Stage_0..3` × `Is_Tanker 0/1`, `M7_Adaptive`) trên `Val_Cal` tách rời (10%), giữ nguyên dự báo điểm của Baseline `B0`.

**Quan sát.** Vì dùng chung dự báo điểm nên MAE điểm giữ nguyên (trừ sai số làm tròn nhỏ khi đối khớp từng lần xuất ở LightGBM). Về khoảng dự báo, `M7_Adaptive` đạt chuẩn bao phủ `PICP_90 All = 90,90%–91,57%` (`LE_168h`: `92,97%–93,67%`) và thu hẹp `MPIW` thêm `77,60h–87,03h` (`7,53%–8,37%`): cụ thể `CatBoost` giảm từ `1.028,84h` xuống `948,37h` (`-80,47h`).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| M7_Global · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| M7_Global · LightGBM | 7,532 | 18,181 | 30,703 | 62,159 | 25,144 |
| M7_Global · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |
| M7_Adaptive · CatBoost | 7,589 | 18,277 | 31,248 | 62,334 | 25,305 |
| M7_Adaptive · LightGBM | 7,532 | 18,181 | 30,703 | 62,159 | 25,144 |
| M7_Adaptive · XGBoost | 7,373 | 18,469 | 30,971 | 61,241 | 24,972 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| M7_Global · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| M7_Global · LightGBM | 6,904 | 16,903 | 29,729 | 64,400 | 24,594 |
| M7_Global · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |
| M7_Adaptive · CatBoost | 6,967 | 16,920 | 29,560 | 63,264 | 24,360 |
| M7_Adaptive · LightGBM | 6,904 | 16,903 | 29,729 | 64,400 | 24,594 |
| M7_Adaptive · XGBoost | 6,671 | 16,804 | 29,389 | 65,210 | 24,614 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| M7_Global · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| M7_Global · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| M7_Global · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |
| M7_Adaptive · CatBoost | 6,313 | 16,585 | 29,372 | 58,854 | 23,475 |
| M7_Adaptive · LightGBM | 6,031 | 16,350 | 28,441 | 58,509 | 23,102 |
| M7_Adaptive · XGBoost | 5,890 | 16,568 | 28,760 | 59,443 | 23,342 |

## 08. `M8` · Làm giàu cụm K-means/GMM/iForest và chuỗi quá khứ (`M8_Enrichment`)

**Thiết kế.** So `4` cấu hình làm giàu với `EXP0_BASELINE` (20 feats): `EXP1_TH2a_C8` (36 feats: K-means `k=4`, GMM căn chỉnh Hungarian, iForest, lệch nội cụm), `EXP2_TH2b_C10` (25 feats: +5 biến chuỗi quá khứ theo `trip_id`), `EXP3_TH2_Full` (50 feats: `C8 + C10 + Soft Ridge MoE OOF`), và `EXP4_CleanTrain` (50 feats + lọc `(sog > 25.0) | (draft <= 0.5)` chỉ trên tập `Fit`).

**Quan sát.** `EXP2_TH2b_C10` tạo cải thiện nhất quán nhất: thắng `3/3` seed trên cả `7/7` mô hình (`9/9` Fold×Seed ở `6/7` mô hình), trong đó `CatBoost` đạt `MAE_All = 107,2588h` (`-1,9143h`), `XGBoost` đạt `LE_168h = 23,3905h` (`-0,8382h`, `9/9`). Cụm tĩnh `C8` đứng riêng không cải thiện GBDT nên chỉ giữ phần `C10` + `MoE` vào tổ hợp `C2`.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_TH2a_C8 · Bi-LSTM | 7,085 | 17,989 | 30,173 | 60,776 | 24,545 |
| EXP1_TH2a_C8 · CatBoost | 7,609 | 17,876 | 31,485 | 62,230 | 25,232 |
| EXP1_TH2a_C8 · XGBoost | 7,357 | 18,602 | 31,011 | 61,735 | 25,113 |
| EXP2_TH2b_C10 · Bi-LSTM | 6,654 | 18,596 | 31,458 | 61,933 | 24,929 |
| EXP2_TH2b_C10 · CatBoost | 7,421 | 18,357 | 30,106 | 59,790 | 24,538 |
| EXP2_TH2b_C10 · XGBoost | 6,862 | 18,116 | 30,105 | 59,477 | 24,175 |
| EXP3_TH2_Full · Bi-LSTM | 7,284 | 18,167 | 29,604 | 59,684 | 24,352 |
| EXP3_TH2_Full · CatBoost | 7,221 | 17,639 | 30,332 | 60,535 | 24,486 |
| EXP3_TH2_Full · XGBoost | 6,762 | 17,692 | 30,130 | 60,331 | 24,231 |
| EXP4_CleanTrain · Bi-LSTM | 6,560 | 18,389 | 32,676 | 61,855 | 24,981 |
| EXP4_CleanTrain · CatBoost | 7,136 | 17,320 | 30,103 | 60,140 | 24,262 |
| EXP4_CleanTrain · XGBoost | 6,801 | 17,574 | 29,820 | 59,307 | 23,951 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_TH2a_C8 · Bi-LSTM | 6,081 | 16,713 | 28,838 | 63,359 | 23,849 |
| EXP1_TH2a_C8 · CatBoost | 7,098 | 16,956 | 29,350 | 63,998 | 24,552 |
| EXP1_TH2a_C8 · XGBoost | 6,744 | 16,870 | 29,252 | 64,701 | 24,522 |
| EXP2_TH2b_C10 · Bi-LSTM | 5,920 | 16,608 | 28,735 | 63,701 | 23,829 |
| EXP2_TH2b_C10 · CatBoost | 6,750 | 16,508 | 28,547 | 61,424 | 23,642 |
| EXP2_TH2b_C10 · XGBoost | 6,516 | 16,283 | 28,112 | 62,767 | 23,723 |
| EXP3_TH2_Full · Bi-LSTM | 6,281 | 16,916 | 29,008 | 61,649 | 23,643 |
| EXP3_TH2_Full · CatBoost | 6,618 | 16,397 | 29,522 | 62,374 | 23,906 |
| EXP3_TH2_Full · XGBoost | 6,263 | 16,380 | 28,398 | 62,305 | 23,588 |
| EXP4_CleanTrain · Bi-LSTM | 5,735 | 15,938 | 29,607 | 63,261 | 23,617 |
| EXP4_CleanTrain · CatBoost | 6,726 | 16,166 | 28,838 | 62,234 | 23,766 |
| EXP4_CleanTrain · XGBoost | 6,412 | 16,218 | 27,809 | 62,332 | 23,531 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| EXP1_TH2a_C8 · Bi-LSTM | 5,890 | 16,559 | 28,566 | 58,468 | 23,102 |
| EXP1_TH2a_C8 · CatBoost | 6,339 | 16,437 | 29,089 | 58,927 | 23,438 |
| EXP1_TH2a_C8 · XGBoost | 5,910 | 16,303 | 28,380 | 58,992 | 23,145 |
| EXP2_TH2b_C10 · Bi-LSTM | 4,997 | 15,650 | 28,074 | 58,279 | 22,410 |
| EXP2_TH2b_C10 · CatBoost | 6,019 | 16,120 | 28,658 | 57,334 | 22,814 |
| EXP2_TH2b_C10 · XGBoost | 5,626 | 15,977 | 28,010 | 57,317 | 22,521 |
| EXP3_TH2_Full · Bi-LSTM | 5,262 | 15,937 | 27,270 | 58,924 | 22,635 |
| EXP3_TH2_Full · CatBoost | 6,056 | 16,446 | 28,983 | 57,660 | 23,013 |
| EXP3_TH2_Full · XGBoost | 5,573 | 16,193 | 27,721 | 57,314 | 22,509 |
| EXP4_CleanTrain · Bi-LSTM | 5,543 | 17,310 | 27,484 | 57,720 | 22,795 |
| EXP4_CleanTrain · CatBoost | 6,053 | 16,403 | 28,758 | 57,576 | 22,953 |
| EXP4_CleanTrain · XGBoost | 5,695 | 16,136 | 27,912 | 57,662 | 22,649 |

## 09. Kết hợp tích lũy đa module (`C1`–`C3`) và phân tích mở rộng (`SHAP`, `AccTEMPO`, `PSI`, `ROI`)

**Thiết kế.** Ghép tích lũy `4` cấp (`252` lượt = `4 × 7 × 3 × 3`): `C0_Baseline` (`B0`, 20 feats) → `C1_M1_M2_M3_M7` (40 feats: `M1_a + M2_V4 + M3_G1_G3_G4_G5 + M7_Adaptive`) → `C2_Plus_M4_M8` (57 feats: thêm `M4_RTMA + M8_C10 + M8_MoE`) → `C3_Full_Log1p` (57 feats + mục tiêu `log1p`).

**Quan sát chính.**
- **`C2_Plus_M4_M8` lập kỷ lục toàn cục `All`:** `CatBoost` đạt `MAE_All = 106,1229 ± 4,2787h` (`R2_All = 0,0619`, `AsymCost = 169.832,40`, `WAPE_All = 71,64%`, `MASE_All = 0,8153`, `MPIW = 930,91h`).
- **`C3_Full_Log1p` lập kỷ lục tầng tác nghiệp `LE_168h`:** `XGBoost` hạ `LE_168h MAE` xuống `20,8892 ± 0,3608h` (`-3,3340h` trên `Common_Rows`, thắng `9/9` `p_Holm = 2,63e-93`, `LE_168h R2 = 0,2237`, `WAPE = 47,37%`, `MASE = 0,6630`), theo sát là `CatBoost` (`20,9493h`, `p = 1,00e-102`) và `LightGBM` (`21,0606h`).

**Phân tích bổ sung chuẩn `Engine v2.1`:**
- **Wilcoxon & SHAP:** Tổng hợp kiểm định trên `35` biến thể × `7` mô hình × `9` lượt và giải thích `SHAP` toàn bộ `~3,48M` dòng `Eval` Fold 3 (`12` cấu hình trên `XGBoost` + `CatBoost`).
- **AccTEMPO & Drift (`97,00M` dòng):** Chẩn đoán `AccTEMPO` đạt `M1 = 0,8144` ở `V1_Prep27_Clean` (so với `0,7948` ở `V0_Raw18` và `0,6320` ở `V3_Leak_Control`). Giám sát `PSI` giữa `Q1_Q3` (`72,81M` dòng) và `Q4` (`24,19M` dòng) trên `7` biến cốt lõi đều ở vùng ổn định `< 0,10` (`sog = 0,0049`, `Dist_To_Berth_NM = 0,0115`, `Target_Hours = 0,0040`).
- **Quy đổi tài chính ROI:** Tổng lợi ích gộp ước tính `\$2.053.612,32 USD/năm`, chi phí MLOps `\$150.000,00 USD/năm`, lợi ích ròng `\$1.903.612,32 USD/năm` (`ROI = 1.269,07%`, hoàn vốn `0,88` tháng).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C1_M1_M2_M3_M7 · Bi-LSTM | 6,562 | 19,304 | 33,084 | 62,182 | 25,322 |
| C1_M1_M2_M3_M7 · CatBoost | 7,148 | 18,419 | 30,937 | 59,532 | 24,488 |
| C1_M1_M2_M3_M7 · LightGBM | 6,999 | 17,989 | 30,022 | 59,790 | 24,259 |
| C1_M1_M2_M3_M7 · PatchTST | 6,073 | 18,009 | 32,449 | 64,075 | 25,151 |
| C1_M1_M2_M3_M7 · ST-GNN | 7,859 | 20,346 | 32,523 | 60,469 | 25,650 |
| C1_M1_M2_M3_M7 · TFT | 7,000 | 18,422 | 31,332 | 61,944 | 25,017 |
| C1_M1_M2_M3_M7 · XGBoost | 6,696 | 18,217 | 30,058 | 59,167 | 24,048 |
| C2_Plus_M4_M8 · Bi-LSTM | 6,979 | 18,791 | 30,861 | 59,924 | 24,583 |
| C2_Plus_M4_M8 · CatBoost | 7,113 | 18,374 | 30,688 | 59,072 | 24,329 |
| C2_Plus_M4_M8 · LightGBM | 6,960 | 18,007 | 29,768 | 59,213 | 24,085 |
| C2_Plus_M4_M8 · PatchTST | 6,858 | 18,411 | 30,961 | 60,173 | 24,504 |
| C2_Plus_M4_M8 · ST-GNN | 8,265 | 19,047 | 29,897 | 59,431 | 24,929 |
| C2_Plus_M4_M8 · TFT | 8,574 | 22,992 | 36,894 | 63,884 | 27,879 |
| C2_Plus_M4_M8 · XGBoost | 7,019 | 18,198 | 29,782 | 58,094 | 23,904 |
| C3_Full_Log1p · Bi-LSTM | 5,546 | 16,202 | 29,546 | 60,702 | 23,387 |
| C3_Full_Log1p · CatBoost | 5,038 | 15,178 | 27,019 | 56,489 | 21,672 |
| C3_Full_Log1p · LightGBM | 5,037 | 15,419 | 27,277 | 56,860 | 21,841 |
| C3_Full_Log1p · PatchTST | 5,301 | 15,388 | 28,632 | 59,864 | 22,794 |
| C3_Full_Log1p · ST-GNN | 5,189 | 16,044 | 29,205 | 59,117 | 22,810 |
| C3_Full_Log1p · TFT | 5,051 | 16,086 | 28,997 | 59,257 | 22,773 |
| C3_Full_Log1p · XGBoost | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C1_M1_M2_M3_M7 · Bi-LSTM | 5,007 | 15,447 | 28,875 | 63,425 | 23,130 |
| C1_M1_M2_M3_M7 · CatBoost | 6,422 | 16,626 | 29,474 | 61,200 | 23,611 |
| C1_M1_M2_M3_M7 · LightGBM | 6,423 | 16,583 | 28,148 | 61,977 | 23,580 |
| C1_M1_M2_M3_M7 · PatchTST | 6,122 | 16,758 | 30,503 | 63,317 | 24,102 |
| C1_M1_M2_M3_M7 · ST-GNN | 6,547 | 17,419 | 29,481 | 62,650 | 24,135 |
| C1_M1_M2_M3_M7 · TFT | 6,585 | 16,888 | 28,269 | 61,100 | 23,556 |
| C1_M1_M2_M3_M7 · XGBoost | 6,164 | 16,188 | 27,919 | 61,276 | 23,209 |
| C2_Plus_M4_M8 · Bi-LSTM | 5,351 | 15,380 | 27,867 | 61,112 | 22,611 |
| C2_Plus_M4_M8 · CatBoost | 6,131 | 15,811 | 28,101 | 59,231 | 22,704 |
| C2_Plus_M4_M8 · LightGBM | 6,098 | 15,697 | 27,088 | 60,708 | 22,835 |
| C2_Plus_M4_M8 · PatchTST | 4,796 | 13,998 | 26,806 | 60,607 | 21,842 |
| C2_Plus_M4_M8 · ST-GNN | 6,269 | 16,299 | 27,586 | 58,020 | 22,536 |
| C2_Plus_M4_M8 · TFT | 5,085 | 14,541 | 27,499 | 61,552 | 22,365 |
| C2_Plus_M4_M8 · XGBoost | 5,943 | 15,382 | 26,843 | 59,438 | 22,407 |
| C3_Full_Log1p · Bi-LSTM | 3,750 | 13,287 | 26,617 | 58,988 | 20,880 |
| C3_Full_Log1p · CatBoost | 4,107 | 13,179 | 24,887 | 56,970 | 20,329 |
| C3_Full_Log1p · LightGBM | 4,069 | 13,101 | 24,780 | 58,109 | 20,517 |
| C3_Full_Log1p · PatchTST | 4,099 | 13,790 | 26,697 | 59,586 | 21,263 |
| C3_Full_Log1p · ST-GNN | 4,065 | 14,471 | 27,290 | 60,065 | 21,576 |
| C3_Full_Log1p · TFT | 3,383 | 12,872 | 25,370 | 59,022 | 20,463 |
| C3_Full_Log1p · XGBoost | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C1_M1_M2_M3_M7 · Bi-LSTM | 5,212 | 15,867 | 27,728 | 58,548 | 22,544 |
| C1_M1_M2_M3_M7 · CatBoost | 5,956 | 16,338 | 28,146 | 56,585 | 22,590 |
| C1_M1_M2_M3_M7 · LightGBM | 5,703 | 16,064 | 28,014 | 57,552 | 22,625 |
| C1_M1_M2_M3_M7 · PatchTST | 5,878 | 17,271 | 28,948 | 59,322 | 23,475 |
| C1_M1_M2_M3_M7 · ST-GNN | 6,190 | 17,198 | 28,594 | 58,119 | 23,275 |
| C1_M1_M2_M3_M7 · TFT | 5,227 | 16,031 | 27,834 | 58,744 | 22,650 |
| C1_M1_M2_M3_M7 · XGBoost | 5,695 | 15,866 | 27,512 | 56,881 | 22,362 |
| C2_Plus_M4_M8 · Bi-LSTM | 5,366 | 17,344 | 29,881 | 58,538 | 23,202 |
| C2_Plus_M4_M8 · CatBoost | 6,092 | 16,381 | 28,407 | 56,732 | 22,727 |
| C2_Plus_M4_M8 · LightGBM | 5,731 | 16,351 | 28,294 | 57,534 | 22,727 |
| C2_Plus_M4_M8 · PatchTST | 5,258 | 17,261 | 30,696 | 61,952 | 24,033 |
| C2_Plus_M4_M8 · ST-GNN | 6,518 | 18,064 | 30,089 | 60,318 | 24,300 |
| C2_Plus_M4_M8 · TFT | 5,625 | 17,070 | 29,110 | 60,075 | 23,502 |
| C2_Plus_M4_M8 · XGBoost | 5,805 | 16,036 | 27,716 | 56,992 | 22,494 |
| C3_Full_Log1p · Bi-LSTM | 3,920 | 15,241 | 27,615 | 58,537 | 21,858 |
| C3_Full_Log1p · CatBoost | 4,023 | 14,396 | 26,411 | 56,064 | 20,998 |
| C3_Full_Log1p · LightGBM | 3,989 | 14,299 | 26,010 | 56,111 | 20,921 |
| C3_Full_Log1p · PatchTST | 4,325 | 16,388 | 28,459 | 59,242 | 22,534 |
| C3_Full_Log1p · ST-GNN | 4,233 | 15,204 | 27,433 | 58,177 | 21,885 |
| C3_Full_Log1p · TFT | 3,748 | 14,335 | 26,215 | 58,178 | 21,321 |
| C3_Full_Log1p · XGBoost | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |

[Báo cáo tổng hợp 7 module (Engine v2.1)](Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md) · [Bảng MAE đủ 301 biến thể × mô hình](Tong_hop_hieu_nang_thuc_nghiem_tu_M7_Plus.md) · [CSV benchmark 5 khoảng rời](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/benchmark_5horizons/benchmark_5horizons_all_runs.csv) · [Wilcoxon 35 biến thể](../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv) · [AccTEMPO](../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/acctempo_m1_summary.csv) · [Drift PSI/JSD](../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/drift_monitoring_psi_jsd_3seeds.csv) · [WAPE/MASE](../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wape_mase_summary_3seeds.csv) · [Mô hình ROI](../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx)

---

## Phần B · Thực nghiệm mở rộng từ `M7+` và Chuỗi Đợt `07`–`23`

## 10. `M7+` · Hiệu chuẩn khoảng bất định của ETA (`M7_Plus_Conformal`)

**Câu hỏi.** Có thể thu hẹp khoảng dự báo và giảm Winkler trong dải tác nghiệp `≤168h` mà vẫn duy trì độ bao phủ hay không?

**Thiết kế.** Dùng `M7 Adaptive` (`E0`) làm đối chứng. So các nhánh chuẩn hóa theo độ bất định (`E1`), Mondrian CQR có trọng số theo chuyến (`E3`), biên bất đối xứng (`E4`) và ACI cập nhật trễ (`E5`). Theo dõi `PICP`, `MPIW`, `Winkler` và chi phí trong bảng đánh giá ba seed trên `7` mô hình.

**Quan sát.** Với XGBoost ở nhóm `≤168h`, `E0` có `PICP = 93,59%` và `MPIW = 926,46h`. `E3 CQR Mondrian` có trọng số theo chuyến đạt `95,33%` và `321,90h`. `E4 Asym Norm (0,030/0,070)` đạt `94,02%` và `308,35h`, giảm Winkler `64,72%`. Trên `All`, `PICP` của `E4 Asym Norm` ở CatBoost là `88,70%` (`MPIW = 494,32h`, `Winkler = 983,18`) so với `91,34%` của `E0` (`MPIW = 948,12h`). Nhánh này phục vụ đánh giá khoảng dự báo, không dùng để xếp hạng MAE dự báo điểm.

[Bảng bằng chứng M7+ ba seed](../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/09_Modules/M7_Plus_Conformal_3Seeds/results/m7_plus_bang_chung_cai_thien_7models_3seeds.csv) · [Tóm tắt 7 mô hình M7+](../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_summary_mean_std.csv)

## 11. Tái lập bài báo nền tảng Optuna trên Q1 · Đợt 07

**Thiết kế.** Chạy notebook `tuankietquach/run-kichbang` trên dữ liệu Quý 1 (`2.500` chuyến, `20` đặc trưng nền, seed `42`), chia theo `trip_id` `70% Fit / 15% Val_ES / 15% Val_Optuna`. Dò `25` trial/mô hình cho `9` mô hình bài báo nền tảng (`LightGBM`, `XGBoost`, `CatBoost`, `RandomForest`, `Stacked_Ensemble_GBDT`, `VATP_CNN_Attn_LSTM`, `TCN`, `GRU`, `BiLSTM_Attention`).

**Quan sát.** Kết quả thu được phản ánh chỉ số chọn lọc trên tập `Val_Optuna` của Q1 (không phải kiểm thử độc lập Q4 của `Engine v2.1`), đóng vai trò cung cấp bộ siêu tham số cho các đợt tái lập ba fold (`Đợt 15` và `Đợt 16`).

[Báo cáo tái lập Optuna Q1](Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1.md) · [Nguồn đợt 07](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1/README.md)

## 12. Ensemble từ trọng số đã huấn luyện · Đợt 08

Tái sử dụng mô hình đã huấn luyện để kiểm tra khả năng giảm sai số dự báo điểm bằng tổ hợp dự báo (`CatBoost`, `LightGBM`, `XGBoost`, `Mean_3`, `Median_3`). Lưu chỉ số và kiểm định theo chuyến của notebook Q4. Kết quả Q4 có phạm vi riêng (`Fold 3`, `seed 42`). Các đợt sau chuyển trọng tâm sang đối chứng `C3` theo ba fold, rồi chốt yêu cầu triển khai một checkpoint.

[Chỉ số ensemble Q4](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/08_Ensemble_C3/results/ensemble_metrics.csv)

## 13. `C3 + XGBoost` · Hiệu chỉnh, M3, objective, M8 và số cây · Đợt 09–10

- **Hiệu chỉnh điểm sau `expm1`.** Thử dịch dự báo theo trung vị phần dư toàn cục hoặc theo nhóm ETA dự báo. Học mức dịch trên `Val_Cal` và đánh giá trên `Eval`.
- **Ablation M3 trên nền C3.** So `AllCombined` với `G1_Berth`, `G1 + G4` và `AllCombined` bỏ `G2`, giữ các thành phần `C3` còn lại để đo giá trị gia tăng của từng nhóm đặc trưng trong pipeline kết hợp.
- **Objective và M8.** Thử hồi quy trung vị trên thang giờ và `log1p`. So `M8 TH2b_C10`, `TH2_Full` và tắt `M8`. Grid độ phức tạp XGBoost được giữ làm phép so riêng.
- **Chọn số cây.** So `MAE log` với `MAE giờ gộp ≤168h` và `macro MAE giờ` qua bốn khoảng trên `Val_ES`. Nhánh `macro MAE giờ` giảm sai số ở ba khoảng dài hơn trong Fold 1 nhưng tăng ở `0–24h`. Đây là lý do giữ hai mốc số cây cho phép thử trộn sau đó.

[Nguồn đợt 09](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/09_C3_XGBoost_Experiments/) · [Nguồn đợt 10](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/10_C3_Parallel/) · [Bảng đối chiếu C3 trên ba fold](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/13_C3_History/results/so_sanh_voi_C3_XGBoost.md)

## 14. Đặc trưng AIS và phân luồng ETA · Đợt 11–13

**Thiết kế.** So `C3` với nhánh bổ sung đặc trưng tiếp cận bến, chạy `XGBoost` và `CatBoost` trên hai bộ đặc trưng. Thử `soft-gate 24h` để trộn hai chuyên gia theo xác suất. Sau đó thử học phần dư so với ETA vật lý, thay năm bản tin bằng cửa sổ 60 phút, mở rộng cửa sổ lên 3/6/12 giờ và trộn chuyên gia qua bốn ngưỡng có thứ tự `24/48/72/168h`. Các đặc trưng AIS chỉ dùng bản tin cùng chuyến đến thời điểm dự báo.

**Quan sát.** Ở Fold 1, cửa sổ 60 phút cải thiện MAE gộp so với nhánh năm bản tin nhưng vẫn cao hơn `C3` trong cùng bảng. Phần dư ETA vật lý và nhiều ngưỡng có thứ tự cũng có MAE gộp cao hơn `C3` ở fold này. Cửa sổ 6 giờ cho một số cải thiện nhỏ theo khoảng. Các kết quả này dẫn tới việc thử riêng đặc trưng GPS nhân quả và chọn số cây theo MAE giờ.

[Nguồn đợt 11](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/11_C3_Structural/) · [MAE phần dư, lịch sử 60 phút và nhiều ngưỡng](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/12_C3_ETA/results/tong_hop_mae.md) · [MAE cửa sổ 3/6/12 giờ](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/13_C3_History/results/tong_hop_mae.md)

## 15. Bốn khoảng ETA và các mô hình bài báo · Đợt 14–16

**Thiết kế.** Chạy `C3` đầy đủ, `C3` chỉ `G1` và `C3` thêm GPS 60 phút. So một checkpoint với trộn hai checkpoint theo trọng số cố định, trọng số toàn cục hoặc trọng số theo ETA dự báo học trên `Val_Cal`. Đưa các cấu hình mô hình bài báo từ Optuna Q1 vào chạy 3 fold trên 20 đặc trưng nền (`Đợt 15`) và trên tiền xử lý `C3` với mục tiêu `log1p` cho mô hình cơ sở (`Đợt 16`). Mã băm tập `Eval` khớp ở cả `9/9` cặp fold × seed giữa ba đợt (`Đợt 14`–`16`).

**Vận hành.** Với `Random Forest` Fold 3, seed `999`, chia 350 cây thành 15 notebook để tận dụng CPU, gộp dự báo các phần theo số cây rồi tính MAE theo fold × seed.

[Nguồn đợt 14](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/14_C3_Four_Horizons/) · [Tái lập expanding (Đợt 15)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/15_SOTA_Expanding/results/tong_hop_mae.md) · [So sánh chung với mô hình bài báo trên C3 (Đợt 16)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/16_C3_Paper_Models/results/tong_hop_C3_va_cac_mo_hinh_bai_bao.md)

## 16. Checkpoint ngắn, chờ gần bến và Random Forest · Đợt 17

**Thiết kế.** Chạy 51 notebook, gồm 9 notebook checkpoint XGBoost, 9 notebook bổ sung đặc trưng chờ gần bến và 33 phần Random Forest (`350` cây, ghép đủ sau khi kiểm tra mã băm). So trộn RF cố định 25% với trọng số RF theo ETA dự báo học từ `Val_Cal`.

**Quan sát.** Ba checkpoint giảm MAE ở cả hai khoảng giữa `24–72h` trên ba fold và tăng sai số ở hai đầu dải. Trộn RF theo ETA dự báo giảm MAE gộp ở cả ba fold, với cải thiện gần bằng 0 ở Fold 1 và tăng MAE ở `>48–72h` trên cả ba fold. Đặc trưng chờ gần bến đem lại thay đổi nhỏ và không đồng nhất.

[Bảng MAE đầy đủ đợt 17](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/17_C3_ETA_Refinement/results/tong_hop_mae.md)

## 17. Trọng số ETA, độ tin cậy AIS và bất đồng checkpoint · Đợt 18

**Thiết kế.** Chạy 27 notebook, mỗi trong ba nhánh có đủ `3 fold × 3 seed`. Nhánh trọng số dùng nghịch căn số dòng theo khoảng ETA trên tập `Fit`. Nhánh AIS dùng thời lượng quan sát, khoảng trống bản tin lớn nhất và độ chênh tốc độ tiếp cận giữa hai đoạn của cửa sổ 60 phút. Nhánh bất đồng học trọng số trộn theo ETA dự báo và mức chênh giữa dự báo hai và ba checkpoint trên `Val_Cal`.

**Quan sát.** Trộn theo bất đồng giảm MAE gộp ở cả ba fold (`19,903h`, `18,856h`, `19,715h`) và cải thiện 6/12 ô fold × khoảng. Trọng số ETA giảm MAE ở hai khoảng dài nhất trong cả ba fold nhưng tăng MAE gộp ở cả ba fold. Độ tin cậy AIS giảm MAE gộp ở Fold 1 (`19,907h` vs `19,950h`) và tăng nhẹ ở Fold 2–3, chưa xác lập ưu thế đồng đều.

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đối chứng XGBoost hai checkpoint | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| Trọng số theo ETA | 6,384 | 13,924 | 21,689 | 52,110 | 20,265 |
| Độ tin cậy AIS | 5,043 | 13,704 | 22,296 | 52,895 | 19,907 |
| Ba checkpoint | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| Trộn một trọng số chung | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| Trộn theo ETA dự báo và mức bất đồng | 5,196 | 13,269 | 21,493 | 53,535 | 19,903 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đối chứng XGBoost hai checkpoint | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| Trọng số theo ETA | 5,380 | 12,159 | 21,164 | 52,547 | 19,183 |
| Độ tin cậy AIS | 4,173 | 12,315 | 21,837 | 53,387 | 18,978 |
| Ba checkpoint | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| Trộn một trọng số chung | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| Trộn theo ETA dự báo và mức bất đồng | 4,379 | 12,158 | 20,840 | 53,195 | 18,856 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đối chứng XGBoost hai checkpoint | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| Trọng số theo ETA | 4,755 | 13,660 | 22,042 | 53,160 | 19,913 |
| Độ tin cậy AIS | 3,982 | 13,531 | 22,617 | 54,230 | 19,876 |
| Ba checkpoint | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| Trộn một trọng số chung | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| Trộn theo ETA dự báo và mức bất đồng | 4,067 | 13,168 | 21,711 | 54,241 | 19,715 |

[Bảng MAE đầy đủ đợt 18](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/18_C3_Pipeline_Upgrade/results/tong_hop_mae.md)

## 18. Ensemble tuyến tính trên `Val_Cal` và trung bình đều các tổ hợp · Đợt 19

**Thiết kế.** So trung bình đều, OLS có hệ số chặn và năm bản ablation bỏ từng đầu vào rồi fit trên mọi dòng `Val_Cal` hợp lệ với 5 cấu hình nguồn: `C3 XGBoost MAE log` (`1`), `checkpoint ngắn` (`2`), `trộn ba checkpoint` (`3`), `G1 XGBoost MAE log` (`4`) và `C3 Random Forest 350 cây` (`5`). Sau đó tái sử dụng đầu ra `Eval` để tính thêm 25 tổ hợp trung bình đều gồm `2`, `3` hoặc `4` trong `5` cấu hình (cộng thêm cặp 50/50 trong `pairwise_mae.md`).

**Quan sát.** Đủ `18/18` đầu ra Kaggle. OLS tự do dùng sai số bình phương (bao gồm các ETA `>168h`) khiến dự báo vọt mạnh ở cả ba fold (trung bình dự báo `0–24h` ở Fold 3 lên tới `98,026–133,820h`). Ngược lại, trung bình đều các tổ hợp con cải thiện nhẹ: MAE gộp thấp nhất thuộc về `2+3+4` ở Fold 1 (`19,930h`), `2+3+5` ở Fold 2 (`19,042h`) và `3+5` ở Fold 3 (`19,661h`).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| XGBoost trộn ba checkpoint (`3`) | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| Trung bình đều 5 dự báo | 5,306 | 13,203 | 23,615 | 53,371 | 20,189 |
| OLS đủ 5 dự báo | 102,953 | 115,890 | 121,981 | 127,012 | 113,947 |
| Trung bình đều `2+3+4` | 5,663 | 12,219 | 21,882 | 53,587 | 19,930 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| XGBoost trộn ba checkpoint (`3`) | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| Trung bình đều 5 dự báo | 4,530 | 11,937 | 22,195 | 54,178 | 19,264 |
| OLS đủ 5 dự báo | 117,450 | 159,590 | 181,948 | 189,124 | 151,047 |
| Trung bình đều `2+3+5` | 4,958 | 11,235 | 21,075 | 53,720 | 19,042 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| XGBoost trộn ba checkpoint (`3`) | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| Trung bình đều 5 dự báo | 4,305 | 12,895 | 23,274 | 53,549 | 19,813 |
| OLS đủ 5 dự báo | 104,181 | 142,359 | 156,759 | 150,662 | 129,967 |
| Trung bình đều `3+5` | 3,997 | 13,308 | 23,104 | 53,182 | 19,661 |

[Báo cáo MAE và ablation](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/19_C3_Linear_Ensemble/results/tong_hop_mae.md) · [Hệ số OLS theo seed](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/19_C3_Linear_Ensemble/results/ols_coefficients.json) · [Bảng tất cả tổ hợp](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/19_C3_Linear_Ensemble/results/equal_weight_combinations.md) · [Ensemble 50/50 theo cặp](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/19_C3_Linear_Ensemble/results/pairwise_mae.md) · [CSV Eval đầy đủ](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/19_C3_Linear_Ensemble/results/eval_mae.csv)

## 19. OLS học từ dự báo trong mẫu · Đợt 20

**Thiết kế.** Cho năm cấu hình đã huấn luyện suy luận trên chính tập `Fit` để làm đầu vào cho OLS, tách kết quả dự kiến trên `Fit`, `Val_ES`, `Val_Cal` và `Eval`.

**Trạng thái.** Kaggle đã nhận `35/51` notebook CPU (`submitted`). Watcher được dừng khi phát hiện rủi ro rò rỉ dữ liệu do dùng dự báo trong mẫu để học tầng trộn, và `16` lượt chưa gửi đã chuyển sang trạng thái treo (`suspended`). Đợt này bị loại khỏi báo cáo hiệu năng theo ghi nhận dừng đợt chạy. Việc hủy toàn bộ 35 lượt đã gửi chưa được xác nhận qua API.

[Trạng thái đợt 20](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/20_C3_OLS_Fit/dispatch_state.json) · [Ghi nhận dừng đợt 20](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/20_C3_OLS_Fit/BATCH_SUSPENDED)

## 20. Optuna `RandomSampler` và chuyển siêu tham số giữa các fold · Đợt 21

**Thiết kế.** Chia `30` trial thành sáu notebook CPU độc lập (`RandomSampler`, mỗi shard 5 trial). Dùng `C3_Full_Log1p` + XGBoost ở Fold 1, seed `42`, tối đa `1000` vòng với early stopping `50` theo macro MAE giờ bốn khoảng trên `Val_ES`. Sau khi chọn cấu hình thắng, huấn luyện lại một checkpoint trên đủ `3 fold × 3 seed (42, 100, 999)`, chọn `best_iteration` theo `Val_ES` của từng cặp fold × seed và đánh giá trên `Eval`, đối chứng với `C3 XGB baseline` mặc định.

**Trạng thái và kết quả.** Toàn bộ `15/15` lượt chạy (`6` lượt `tune` ở phiên bản 2 và `9` lượt `eval`) đã hoàn tất (`collected`). Cấu hình thắng thuộc `shard 5`, `trial 1` với macro MAE `Val_ES` Fold 1 seed `42` đạt `18,156831` giờ (`best_iteration = 57`), gồm `learning_rate = 0,034514`, `max_depth = 7`, `min_child_weight = 2,291016`, `subsample = 0,841480`, `colsample_bytree = 0,650718`, `reg_alpha = 0,012436`, `reg_lambda = 0,513759`. Trên `Eval`, `C3 XGB Optuna Fold 1` giảm MAE ở cả `12/12` ô khoảng × fold và cả `3/3` fold ở cột `Gộp ≤168h` so với `C3 XGB baseline` (`best_iteration` trên `Val_ES` lần lượt là `[57, 52, 49]`, `[48, 43, 62]`, `[48, 50, 52]` so với `[37, 36, 33]`, `[34, 29, 36]`, `[34, 33, 33]` ở baseline).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 XGB baseline | 5,320 | 12,260 | 22,816 | 54,538 | 20,132 |
| C3 XGB Optuna Fold 1 | 5,302 | 12,157 | 22,556 | 54,396 | 20,035 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 XGB baseline | 5,250 | 11,587 | 21,862 | 54,653 | 19,558 |
| C3 XGB Optuna Fold 1 | 5,143 | 11,511 | 21,788 | 54,427 | 19,435 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 XGB baseline | 4,905 | 12,344 | 23,476 | 55,751 | 20,477 |
| C3 XGB Optuna Fold 1 | 4,796 | 12,263 | 23,279 | 55,331 | 20,293 |

[Tổng hợp MAE đợt 21](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/21_C3_Optuna_Transfer/results/tong_hop_mae.md) · [30 trial tune](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/21_C3_Optuna_Transfer/results/all_trials.json) · [Trạng thái đợt 21](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/21_C3_Optuna_Transfer/dispatch_state.json)

## 21. Optuna TPE tuần tự có checkpoint trên Fold 1 · Đợt 22

**Thiết kế.** Một study gồm `30` trial hoàn thành (`TPESampler`, `TPE_SEED = 317`, `TPE_STARTUP_TRIALS = 10`). Giữ `C3_Full_Log1p` + XGBoost, Fold 1 và seed `42`, tối đa `1000` vòng với early stopping `50`. Tối ưu macro MAE giờ bốn khoảng trên `Val_ES`.

**Vận hành và quan sát.** Phiên đầu (`ds317-c3-optuna-tpe-fold-1`, `MAX_TRIALS_THIS_RUN = 5`) chạy `5/30` trial (`trial 0 = 18,260748h`). Phiên nối tiếp (`ds317-c3-optuna-tpe-resume-from-5`, `MAX_TRIALS_THIS_RUN = 25`) nạp `optuna_checkpoint.sqlite3` qua `RESUME_CHECKPOINT` và hoàn tất `30/30` trial: `trial 22` đạt macro MAE `Val_ES = 17,791105` giờ (`best_iteration = 83`), giảm `0,596` giờ so với `C3 XGB baseline` (`18,387399`h) và `0,366` giờ so với `RandomSampler` Đợt 21 (`18,156831`h) trên `Val_ES` Fold 1 seed `42`. Tham số thắng: `learning_rate = 0,024343`, `max_depth = 9`, `min_child_weight = 7,407496`, `subsample = 0,788377`, `colsample_bytree = 0,679792`, `reg_alpha = 0,240770`, `reg_lambda = 0,240866`. Chưa chạy đánh giá `Eval` (thiếu cả ba seed `42, 100, 999`).

[Notebook v1 (5/30)](https://www.kaggle.com/code/kienvo134/ds317-c3-optuna-tpe-fold-1) · [Notebook resume (30/30)](https://www.kaggle.com/code/kienvo134/ds317-c3-optuna-tpe-resume-from-5) · [Kết quả best params (30/30)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/22_C3_Optuna_TPE/results/resume-from-5/best_params.json) · [30 trials TPE Fold 1](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/22_C3_Optuna_TPE/results/resume-from-5/trials.json)

## 22. Optuna TPE mở rộng cho Fold 2–3 (XGBoost và Random Forest) · Đợt 23

**Thiết kế.** Áp dụng cùng giao thức Optuna TPE có checkpoint (`TOTAL_TRIALS = 30`, `TPE_SEED = 317`, `TPE_STARTUP_TRIALS = 10`, seed dữ liệu `42`, mục tiêu `log1p`, tập đặc trưng `C3_Full_Log1p`) cho **XGBoost** và **Random Forest** trên Fold 2 và Fold 3, tối ưu macro MAE giờ bốn khoảng trên `Val_ES`. Random Forest dùng không gian tìm kiếm SOTA Q1 (`n_estimators` bước `50` trong `[100, 350]`, `max_depth` `[8, 22]`, `min_samples_leaf` `[5, 40]`, `max_features` `[0,5, 1,0]`, điền khuyết median tập `Fit`).

**Kết quả XGBoost TPE (hoàn tất `30/30` trials ở cả hai fold):**
- **Fold 2 (`kienvo134/ds317-c3-xgb-tpe-fold-2`, seed `42`):** Hoàn tất `30/30` trial; tốt nhất tại `trial 24` đạt macro MAE `Val_ES = 15,741892` giờ (`best_iteration = 75`, so với `15,822087`h ở `C3 XGB baseline` Đợt 21). Tham số thắng: `learning_rate = 0,024033`, `max_depth = 8`, `min_child_weight = 1,789225`, `subsample = 0,748450`, `colsample_bytree = 0,886665`, `reg_alpha = 0,034146`, `reg_lambda = 0,235720`.
- **Fold 3 (`kien1344/ds317-c3-xgb-tpe-fold-3`, seed `42`):** Hoàn tất `30/30` trial; tốt nhất tại `trial 28` đạt macro MAE `Val_ES = 14,385917` giờ (`best_iteration = 44`, giảm `0,498`h so với `14,884169`h ở `C3 XGB baseline` Đợt 21). Tham số thắng: `learning_rate = 0,041659`, `max_depth = 9`, `min_child_weight = 5,741203`, `subsample = 0,668126`, `colsample_bytree = 0,819795`, `reg_alpha = 3,285160`, `reg_lambda = 0,617639`.

**Trạng thái Random Forest TPE (đã dừng ở `2/30`):**
- **Fold 2 (`kienvo134/ds317-c3-rf-tpe-fold-2`, v1):** Thu được `2/30` trial (`trial 1`: `17,804323` giờ với `n_estimators = 250`, `max_depth = 13`, `min_samples_leaf = 15`, `max_features = 0,572241`).
- **Fold 3 (`kien1344/ds317-c3-rf-tpe-fold-3`, v1):** Thu được `2/30` trial (`trial 1`: `17,009519` giờ với cùng bộ tham số `250`, `13`, `15`, `0,572241`). Hai phiên nối tiếp `v2` đã được người dùng hủy để chuyển toàn bộ tài nguyên sang 7 mô hình Baseline trong Đợt 24.

**Bảng đánh giá Eval đủ 3 seed cho Đợt 22 và Đợt 23 (từ lượt chạy Eval tại Đợt 24):**

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đợt 21 · C3 XGB Optuna Fold 1 (đủ 3 seed `42, 100, 999`) | 5,302 | 12,157 | 22,556 | 54,396 | 20,035 |
| Đợt 22 · C3 XGB Optuna TPE (1-checkpoint `macro_hours`, 3 seed) | 5,312 | 11,864 | 22,359 | 54,748 | 20,022 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đợt 21 · C3 XGB Optuna Fold 1 (đủ 3 seed `42, 100, 999`) | 5,143 | 11,511 | 21,788 | 54,427 | 19,435 |
| Đợt 23 · C3 XGB Optuna TPE (1-checkpoint `macro_hours`, 3 seed) | 5,009 | 11,374 | 21,654 | 54,673 | 19,382 |
| Đợt 23 · C3 RF Optuna TPE (đã dừng ở `2/30`, không chạy Eval) | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| Đợt 21 · C3 XGB Optuna Fold 1 (đủ 3 seed `42, 100, 999`) | 4,796 | 12,263 | 23,279 | 55,331 | 20,293 |
| Đợt 23 · C3 XGB Optuna TPE (1-checkpoint `macro_hours`, 3 seed) | 4,599 | 12,117 | 22,891 | 54,741 | 19,989 |
| Đợt 23 · C3 RF Optuna TPE (đã dừng ở `2/30`, không chạy Eval) | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu | chưa đủ dữ liệu |

[Best params XGB Fold 2](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/23_C3_Optuna_TPE_Folds23/results/xgb-fold2/best_params.json) · [Best params XGB Fold 3](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/23_C3_Optuna_TPE_Folds23/results/xgb-fold3/best_params.json) · [RF Fold 2 v1](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/23_C3_Optuna_TPE_Folds23/results/rf-fold2/v1/best_params.json) · [RF Fold 3 v1](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/23_C3_Optuna_TPE_Folds23/results/rf-fold3/v1/best_params.json) · [Manifest resume RF](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/23_C3_Optuna_TPE_Folds23/kaggle_rf_resume_submissions.json)

## 23. Mở rộng C3 checkpoint, trộn bất đồng và Optuna TPE cho đủ 7 mô hình Baseline · Đợt 24

**Thiết kế và thực thi.** Áp dụng có chọn lọc các cơ chế thực sự giúp giảm MAE trên đúng `7` mô hình Baseline (`LightGBM`, `XGBoost`, `CatBoost` trên CPU; `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN` trên GPU T4, `FP32`, `MAX_DL_WINDOWS_PER_SPLIT = 250_000`), chia làm hai giai đoạn tự động nối tiếp qua `10` tài khoản Kaggle (`81/81` notebook hoàn tất, `0` lỗi, `eval_sha256` khớp `100%` với Đợt 17 ở cả `9/9` cặp `fold × seed`):
- **Giai đoạn 1 (`36` notebook):** Chạy Eval `3 folds × 3 seeds` cho `XGBoost TPE` (Đợt 22–23) và cấu hình `C3` mặc định của `6` model còn lại, theo dõi đồng thời ba đường cong `Val_ES` (`mae_log`, `macro_hours`, `short_hours`) và tính đủ cả `two_checkpoint`, `three_checkpoint`, `disagreement_grouped_mix` trên `Val_Cal`.
- **Giai đoạn 2 (`18` notebook TPE `30/30` trials + `27` notebook Eval 3-seed):** Dò `TPESampler` `30` trials (`TPE_SEED = 317`, `TPE_STARTUP_TRIALS = 10`, seed `42`) riêng từng fold cho `LightGBM`, `CatBoost` (`depth` `[4, 8]`, `iterations = 600`), và `4` mô hình DL (`epochs = 20`, `patience = 4`), rồi chạy Eval 3-seed tương ứng.

**Bảng tổng hợp các cấu hình tiêu biểu (trung bình đều `3` seed `42, 100, 999`; bảng đủ `78` ứng viên xem tại file nguồn):**

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `cat_tpe_disagreement_grouped_mix` | 5,183 | 13,200 | 21,207 | 53,524 | 19,840 |
| `cat_c3_disagreement_grouped_mix` | 5,058 | 13,424 | 21,585 | 53,322 | 19,845 |
| `lgb_c3_disagreement_grouped_mix` | 5,156 | 13,443 | 21,601 | 53,395 | 19,911 |
| `lgb_tpe_disagreement_grouped_mix` | 5,150 | 13,466 | 21,565 | 53,716 | 19,977 |
| `xgb_tpe_macro_hours` (1-checkpoint) | 5,312 | 11,864 | 22,359 | 54,748 | 20,022 |
| `xgb_tpe_two_checkpoint` | 5,473 | 13,515 | 21,753 | 53,483 | 20,100 |
| `lgb_tpe_macro_hours` (1-checkpoint) | 5,425 | 11,886 | 22,384 | 55,355 | 20,215 |
| `cat_tpe_macro_hours` (1-checkpoint) | 5,517 | 12,176 | 23,365 | 54,415 | 20,243 |
| `patchtst_tpe_three_checkpoint` | 5,125 | 15,024 | 27,026 | 56,530 | 21,686 |
| `tft_c3_two_checkpoint` | 5,006 | 15,348 | 27,748 | 57,354 | 21,988 |
| `stgnn_tpe_three_checkpoint` | 5,371 | 15,521 | 28,162 | 57,277 | 22,234 |
| `bilstm_tpe_mae_log` | 4,938 | 15,169 | 28,352 | 58,957 | 22,360 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `cat_tpe_disagreement_grouped_mix` | 4,272 | 12,030 | 21,007 | 52,584 | 18,671 |
| `cat_c3_disagreement_grouped_mix` | 4,414 | 12,209 | 21,035 | 52,567 | 18,769 |
| `xgb_tpe_disagreement_grouped_mix` | 4,444 | 11,802 | 21,059 | 52,981 | 18,787 |
| `lgb_c3_disagreement_grouped_mix` | 4,278 | 11,963 | 20,898 | 53,541 | 18,853 |
| `lgb_tpe_disagreement_grouped_mix` | 4,434 | 11,891 | 21,006 | 53,460 | 18,897 |
| `xgb_tpe_macro_hours` (1-checkpoint) | 5,009 | 11,374 | 21,654 | 54,673 | 19,382 |
| `lgb_tpe_macro_hours` (1-checkpoint) | 5,194 | 11,717 | 22,055 | 54,700 | 19,598 |
| `cat_tpe_macro_hours` (1-checkpoint) | 5,425 | 11,766 | 22,335 | 54,345 | 19,670 |
| `tft_tpe_three_checkpoint` | 3,450 | 12,690 | 24,746 | 57,103 | 19,959 |
| `patchtst_tpe_disagreement_grouped_mix` | 3,595 | 12,908 | 25,404 | 56,706 | 20,063 |
| `bilstm_tpe_three_checkpoint` | 3,872 | 13,089 | 25,420 | 57,095 | 20,318 |
| `stgnn_c3_two_checkpoint` | 4,138 | 13,673 | 25,381 | 57,738 | 20,677 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `xgb_tpe_two_checkpoint` | 3,981 | 13,353 | 22,297 | 53,584 | 19,646 |
| `xgb_tpe_disagreement_grouped_mix` | 4,142 | 13,134 | 21,426 | 54,029 | 19,652 |
| `cat_tpe_disagreement_grouped_mix` | 4,122 | 13,383 | 22,027 | 53,650 | 19,690 |
| `lgb_tpe_disagreement_grouped_mix` | 3,983 | 13,297 | 21,475 | 54,349 | 19,703 |
| `lgb_c3_disagreement_grouped_mix` | 3,996 | 13,346 | 21,917 | 54,300 | 19,765 |
| `cat_c3_disagreement_grouped_mix` | 4,078 | 13,499 | 22,104 | 54,196 | 19,834 |
| `xgb_tpe_macro_hours` (1-checkpoint) | 4,599 | 12,117 | 22,891 | 54,741 | 19,989 |
| `lgb_tpe_macro_hours` (1-checkpoint) | 4,751 | 12,223 | 22,986 | 55,479 | 20,255 |
| `cat_tpe_macro_hours` (1-checkpoint) | 5,252 | 12,157 | 23,578 | 56,316 | 20,727 |
| `tft_tpe_two_checkpoint` | 4,062 | 13,811 | 24,525 | 57,066 | 20,864 |
| `bilstm_tpe_disagreement_grouped_mix` | 4,233 | 15,195 | 25,682 | 56,587 | 21,265 |
| `stgnn_tpe_three_checkpoint` | 4,273 | 15,180 | 26,366 | 56,948 | 21,464 |
| `patchtst_tpe_disagreement_grouped_mix` | 4,524 | 15,684 | 26,523 | 56,369 | 21,570 |

[Bảng MAE đầy đủ 702 dòng Đợt 24](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md) · [18 bộ siêu tham số TPE](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/stage2_tpe/tong_hop_best_params.md) · [Trạng thái điều phối 81/81](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/dispatch_state_s1_s2tpe.json)

## Trạng thái chọn pipeline triển khai

Yêu cầu triển khai là cấu hình đơn mô hình trên `C3_Full_Log1p`. Tính đến hoàn tất Đợt 24 (15/12/2026):
- **Chuẩn một checkpoint (`macro_hours`, 1 mốc số cây cố định):** `XGBoost Optuna TPE` (`xgb_tpe_macro_hours`) dẫn đầu cả 3 fold trong toàn bộ 7 mô hình Baseline (`20,022h`, `19,382h`, `19,989h` ở cột `Gộp ≤168h`), cải thiện đồng đều so với cả `C3 XGB baseline` (`20,132h`, `19,558h`, `20,477h`) lẫn `RandomSampler` Đợt 21 (`20,035h`, `19,435h`, `20,293h`).
- **Chuẩn trộn nội bộ nhiều checkpoint cùng 1 mô hình (`disagreement_grouped_mix` / `two_checkpoint`):** `CatBoost Optuna TPE` (`cat_tpe_disagreement_grouped_mix`) dẫn đầu Fold 1 (`19,840h`) và Fold 2 (`18,671h`), còn `XGBoost Optuna TPE` (`xgb_tpe_two_checkpoint`) dẫn đầu Fold 3 (`19,646h`). Các mô hình Deep Learning (`TFT`, `PatchTST`, `Bi-LSTM`, `ST-GNN`) sau TPE có cải thiện nhưng vẫn thua nhóm GBDT khoảng `1,3–2,3` giờ trên dải `≤168h`.

## 24. Mở rộng Thực nghiệm 10, 12, 13 cho 6 mô hình Baseline còn lại · Đợt 25

**Thiết kế và thực thi.** Triển khai đầy đủ `9` biến thể từ `10_C3_Parallel` (`m8_off`, `m8_c10`, `m8_full` và đường dừng `pooled_hours`), `12_C3_ETA` (`physical`, `hist1h`, `ordinal`), và `13_C3_History` (`hist3h`, `hist6h`, `hist12h`) cho `6` mô hình Baseline còn lại (`LightGBM`, `CatBoost` trên CPU; `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN` trên GPU T4, `FP32`, `MAX_DL_WINDOWS_PER_SPLIT = 250_000`) với cùng cấu hình mặc định `Engine v2.1 · C3 · 3 seeds (42, 100, 999)`:
- **Tổng số job:** `87/87` notebook hoàn tất trên `10` tài khoản Kaggle (`54` CPU multi-fold + `24` GPU multi-fold + `9` GPU `ordinal` tách `(fold, seed)`), `0` lỗi, xuất `594` dòng Eval, `eval_sha256` khớp `100%` (`0` sai lệch) ở cả `9/9` cặp `fold × seed`.
- **Phát hiện chính:**
  - **`10_C3_Parallel` (`m8_off/c10/full` & `pooled_hours`):** Dừng theo `pooled_hours` trên `m8_c10` giúp `LightGBM` và `CatBoost` giảm mạnh MAE so với `mae_log` (xấp xỉ `macro_hours`, nhẹ hơn `macro_hours` một chút ở `0–24h` và ngang/nhẹ hơn nhẹ ở `Gộp ≤168h` tại Fold 3 LightGBM `20,628h` vs `20,633h`), trong khi trên `4` DL hai mốc `macro_hours` và `pooled_hours` thường trùng epoch tốt nhất (`TFT Fold 1`: `22,008h`; `Bi-LSTM Fold 3`: `21,474h`). Bỏ `C8 + MoE` (`m8_off`) cho kết quả sát hoặc nhỉnh nhẹ hơn `m8_full` ở phần lớn cấu hình.
  - **`12_C3_ETA` (`physical`, `hist1h`, `ordinal`):** Phần dư vật lý `physical` làm tăng mạnh MAE trên **toàn bộ `7` mô hình** (`25,108h–30,286h` trên dải `≤168h`, tỷ lệ fallback ~`24–25%`), và phân tầng `ordinal` (`4` gate + `5` regressor độc lập) cũng kém hơn đơn mô hình trên `Gộp ≤168h` ở cả `6` mô hình mới (`22,209h–24,747h` Fold 1; `20,655h–22,076h` Fold 2; `21,035h–23,287h` Fold 3), với tỷ lệ cắt thứ tự CDF còn `6,58%–38,15%`.
  - **`13_C3_History` (`hist3h`, `hist6h`, `hist12h`, gap AIS tối đa `1h`):** Cửa sổ `hist3h` cải thiện ổn định trên cả `LightGBM` (`21,649h`, `20,498h`, `20,771h` so với `21,843h`, `20,517h`, `20,923h` của `m8_c10 mae_log`) và `CatBoost` (`21,663h`, `20,137h`, `20,749h` so với `21,672h`, `20,329h`, `20,998h`), trong đó `CatBoost | hist3h` đạt mức tốt nhất nhóm `mae_log` tại Fold 2 (`20,137h`) và Fold 3 (`20,749h`). Trên DL, cửa sổ dài hơn (`hist3h`–`hist12h`) cải thiện nhẹ `Bi-LSTM`/`TFT` ở một số fold nhưng vẫn thua nhóm GBDT dừng theo `macro_hours`/`pooled_hours`.

**Bảng đối chiếu các cấu hình tiêu biểu (trung bình đều `3` seed `42, 100, 999`; bảng đầy đủ cả `7` mô hình × `11` dòng/fold xem tại file nguồn):**

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `LightGBM \| m8_c10 (macro_hours)` | 5,346 | 12,337 | 22,976 | 54,958 | 20,276 |
| `LightGBM \| m8_c10 (pooled_hours)` | 5,263 | 12,603 | 23,401 | 54,716 | 20,306 |
| `CatBoost \| m8_c10 (macro_hours)` | 5,687 | 11,847 | 23,230 | 55,232 | 20,402 |
| `CatBoost \| m8_c10 (pooled_hours)` | 5,434 | 12,677 | 24,334 | 54,659 | 20,505 |
| `CatBoost \| hist12h (mae_log)` | 5,040 | 15,189 | 26,830 | 56,370 | 21,624 |
| `LightGBM \| hist3h (mae_log)` | 4,985 | 15,282 | 26,886 | 56,464 | 21,649 |
| `TFT \| m8_c10 (pooled_hours)` | 4,650 | 14,930 | 28,091 | 58,305 | 22,008 |
| `LightGBM \| ordinal` | 5,866 | 15,758 | 26,600 | 57,045 | 22,209 |
| `ST-GNN \| physical` | 9,995 | 20,313 | 34,846 | 67,215 | 28,331 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `LightGBM \| m8_c10 (macro_hours)` | 5,269 | 11,806 | 22,110 | 55,166 | 19,754 |
| `LightGBM \| m8_c10 (pooled_hours)` | 5,197 | 11,946 | 22,329 | 55,044 | 19,756 |
| `CatBoost \| m8_c10 (macro_hours)` | 5,577 | 11,833 | 22,641 | 54,630 | 19,848 |
| `CatBoost \| m8_c10 (pooled_hours)` | 5,444 | 12,106 | 22,989 | 54,687 | 19,912 |
| `CatBoost \| hist3h (mae_log)` | 4,057 | 13,089 | 24,612 | 56,457 | 20,137 |
| `TFT \| m8_c10 (pooled_hours)` | 3,382 | 12,599 | 25,121 | 58,739 | 20,312 |
| `LightGBM \| hist3h (mae_log)` | 4,097 | 13,121 | 24,809 | 57,930 | 20,498 |
| `LightGBM \| ordinal` | 4,639 | 13,427 | 23,934 | 57,771 | 20,655 |
| `TFT \| physical` | 7,360 | 16,709 | 30,703 | 65,388 | 25,108 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `LightGBM \| m8_c10 (pooled_hours)` | 4,887 | 12,671 | 23,807 | 55,943 | 20,628 |
| `LightGBM \| m8_c10 (macro_hours)` | 5,025 | 12,393 | 23,391 | 56,214 | 20,633 |
| `CatBoost \| hist3h (mae_log)` | 3,974 | 14,233 | 25,857 | 55,537 | 20,749 |
| `LightGBM \| hist3h (mae_log)` | 3,976 | 14,245 | 25,839 | 55,628 | 20,771 |
| `CatBoost \| m8_c10 (macro_hours)` | 5,319 | 12,285 | 23,815 | 56,332 | 20,821 |
| `CatBoost \| m8_c10 (pooled_hours)` | 5,213 | 12,519 | 24,159 | 56,164 | 20,835 |
| `LightGBM \| ordinal` | 4,488 | 14,806 | 25,679 | 55,389 | 21,035 |
| `TFT \| m8_c10 (pooled_hours)` | 3,648 | 14,389 | 26,396 | 58,465 | 21,370 |
| `TFT \| physical` | 8,056 | 18,046 | 31,675 | 64,903 | 26,197 |

[Bảng MAE đầy đủ 7 mô hình × 9 biến thể Đợt 25](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md) · [CSV Eval 594 dòng](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/exp25_6models_eval.csv) · [Trạng thái điều phối 87/87](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/dispatch_state_exp25.json)

---

## 25. Hoàn tất toàn bộ thực nghiệm còn lại từ Đợt 09–19 cho 6 mô hình Baseline và `XGBoost quantile` · Đợt 26

Đợt 26 hoàn tất toàn bộ các nhánh còn thiếu từ các đợt `09`, `11`, `14`, `17`, `18`, `19` (bổ sung cả `09/objective quantile` cho `XGBoost`, bỏ qua `Đợt 20` đã dừng vì rò rỉ dữ liệu trong mẫu và `CatBoost · approach` đã chạy ở Đợt 11) trên cùng bộ dữ liệu chuẩn 3 folds × 3 seeds (`42`, `100`, `999`):

- **Chạy trên Kaggle:** `99/99` notebook hoàn tất (`0` lỗi), thu được `1.899` dòng `Eval` với `0` sai lệch `eval_sha256` trên cả `9/9` cặp `fold × seed`.
- **Tổng hợp offline (`17/rf_blend_*` & `19_C3_Linear_Ensemble`):** tái sử dụng trực tiếp `pred_c3_*.npz`, `pred_g1_*.npz` của Đợt 26 cùng `33` mảnh `rf_refine.npz` từ Đợt 17 (kiểm tra khớp `cal_hash` và `eval_hash`), sinh thêm `1.836` dòng `Eval`, nâng tổng số liệu `Eval` mới của Đợt 26 lên `3.735` dòng.
- **Kết luận chính (không làm thay đổi lựa chọn vô địch từ Đợt 24):**
  - `quantile_log` (`L1/alpha=0,5` trên `log1p`) vượt `c3_mae_log` (`L2`) ở cả `7` mô hình trên cả `3` fold (ví dụ Fold 2: `CatBoost` giảm từ `20,329h` xuống `19,600h`, `LightGBM` từ `20,517h` xuống `19,676h`, `TFT` từ `20,485h` xuống `20,031h`), nhưng vẫn xếp sau các cấu hình tối ưu `TPE + macro_hours / trộn đa checkpoint` ở Đợt 24.
  - `rf_blend_by_pred` và `eq_3+5` giúp hạ MAE của các mô hình học sâu ở Fold 2–3 (ví dụ `TFT · rf_blend_by_pred` đạt `19,641h` ở Fold 2; `TFT · eq_3+5` đạt `19,730h` ở Fold 2 và `20,451h` ở Fold 3).
  - Các nhánh `cal_global_*`, `cal_by_pred_*`, `soft_gate 24h`, `weighted` và đặc biệt `ols_full` (`103,551–151,047h`) đều làm tăng sai số nhất quán trên cả `7` mô hình, củng cố kết luận chỉ dùng `XGBoost TPE (macro_hours)` cho phương án 1-checkpoint hoặc `CatBoost TPE (disagreement_grouped_mix)` / `XGBoost TPE (two_checkpoint)` cho phương án trộn đa checkpoint.

Bảng chọn lọc dưới đây trình bày MAE trung bình đều 3 seeds (`42`, `100`, `999`) theo giờ cho các cấu hình đại diện trên từng fold (bảng đầy đủ xem trong tệp liên kết cuối mục).

### Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `CatBoost · disagreement_grouped_mix` | 5,058 | 13,424 | 21,585 | 53,322 | 19,845 |
| `CatBoost · eq_2+3+4` | 5,585 | 12,310 | 22,153 | 53,247 | 19,880 |
| `XGBoost · disagreement_grouped_mix` | 5,196 | 13,269 | 21,493 | 53,535 | 19,903 |
| `LightGBM · disagreement_grouped_mix` | 5,156 | 13,443 | 21,601 | 53,395 | 19,911 |
| `LightGBM · gps_two_checkpoint` | 4,973 | 13,708 | 22,016 | 53,258 | 19,919 |
| `XGBoost · rf_blend_by_pred` | 4,897 | 13,817 | 22,889 | 52,885 | 19,949 |
| `CatBoost · ais_two_checkpoint` | 5,038 | 13,801 | 22,524 | 52,954 | 19,968 |
| `CatBoost · rf_blend_by_pred` | 4,971 | 13,883 | 22,763 | 52,865 | 19,972 |
| `LightGBM · ais_two_checkpoint` | 4,942 | 13,808 | 22,424 | 53,339 | 20,004 |
| `LightGBM · quantile_log` | 4,262 | 14,438 | 25,596 | 55,489 | 20,767 |
| `CatBoost · quantile_log` | 4,138 | 14,099 | 25,673 | 56,519 | 20,876 |
| `TFT · rf_blend_by_pred` | 4,861 | 14,720 | 26,461 | 55,733 | 21,249 |
| `TFT · g1_macro_hours` | 4,990 | 14,497 | 26,351 | 56,218 | 21,369 |
| `XGBoost · quantile_log` | 4,512 | 14,423 | 26,201 | 57,796 | 21,461 |
| `ST-GNN · quantile_log` | 4,943 | 15,822 | 27,949 | 58,141 | 22,271 |
| `LightGBM · cal_global_1.0` | 9,441 | 17,028 | 26,958 | 54,966 | 23,588 |
| `TFT · ols_full` | 83,570 | 107,500 | 118,004 | 128,500 | 103,551 |
| `XGBoost · ols_full` | 102,953 | 115,890 | 121,981 | 127,012 | 113,947 |

### Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `CatBoost · disagreement_grouped_mix` | 4,414 | 12,209 | 21,035 | 52,567 | 18,769 |
| `LightGBM · disagreement_grouped_mix` | 4,278 | 11,963 | 20,898 | 53,541 | 18,853 |
| `XGBoost · disagreement_grouped_mix` | 4,379 | 12,158 | 20,840 | 53,195 | 18,856 |
| `CatBoost · rf_blend_by_pred` | 4,112 | 12,566 | 21,959 | 52,635 | 18,862 |
| `CatBoost · ais_two_checkpoint` | 4,077 | 12,603 | 22,002 | 52,636 | 18,863 |
| `CatBoost · gps_two_checkpoint` | 4,085 | 12,685 | 22,116 | 52,568 | 18,886 |
| `XGBoost · rf_blend_by_pred` | 4,151 | 12,477 | 21,654 | 53,001 | 18,896 |
| `LightGBM · ais_two_checkpoint` | 4,120 | 12,461 | 21,673 | 53,377 | 18,962 |
| `CatBoost · weighted_two_checkpoint` | 4,905 | 12,701 | 21,461 | 51,879 | 19,001 |
| `CatBoost · quantile_log` | 3,379 | 12,563 | 23,735 | 56,410 | 19,600 |
| `TFT · rf_blend_by_pred` | 3,656 | 12,159 | 23,679 | 56,450 | 19,641 |
| `LightGBM · quantile_log` | 3,460 | 12,559 | 24,015 | 56,414 | 19,676 |
| `TFT · eq_3+5` | 3,655 | 12,155 | 23,949 | 56,713 | 19,730 |
| `TFT · quantile_log` | 3,286 | 13,143 | 25,133 | 57,015 | 20,031 |
| `XGBoost · quantile_log` | 3,608 | 12,928 | 24,396 | 58,248 | 20,261 |
| `CatBoost · soft_gate` | 4,418 | 13,051 | 24,166 | 56,684 | 20,271 |
| `LightGBM · cal_global_1.0` | 8,070 | 14,061 | 24,071 | 56,148 | 21,923 |
| `XGBoost · ols_full` | 117,450 | 159,590 | 181,948 | 189,124 | 151,047 |

### Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| `CatBoost · eq_3+5` | 3,959 | 13,476 | 23,292 | 53,112 | 19,690 |
| `LightGBM · eq_3+5` | 3,888 | 13,421 | 23,247 | 53,346 | 19,695 |
| `XGBoost · disagreement_grouped_mix` | 4,067 | 13,168 | 21,711 | 54,241 | 19,715 |
| `CatBoost · rf_blend_by_pred` | 3,859 | 13,649 | 22,994 | 53,473 | 19,725 |
| `XGBoost · rf_blend_by_pred` | 3,867 | 13,541 | 22,752 | 53,721 | 19,730 |
| `LightGBM · rf_blend_by_pred` | 3,877 | 13,546 | 22,577 | 53,831 | 19,738 |
| `LightGBM · disagreement_grouped_mix` | 3,996 | 13,346 | 21,917 | 54,300 | 19,765 |
| `CatBoost · gps_two_checkpoint` | 3,972 | 13,523 | 22,787 | 53,915 | 19,824 |
| `LightGBM · ais_two_checkpoint` | 3,971 | 13,559 | 22,450 | 54,243 | 19,858 |
| `LightGBM · quantile_log` | 3,318 | 13,423 | 24,933 | 55,773 | 20,231 |
| `CatBoost · quantile_log` | 3,295 | 13,309 | 25,210 | 55,955 | 20,272 |
| `XGBoost · quantile_log` | 3,368 | 13,460 | 24,928 | 56,615 | 20,445 |
| `TFT · eq_3+5` | 3,654 | 13,788 | 25,020 | 55,738 | 20,451 |
| `TFT · rf_blend_by_pred` | 3,694 | 13,943 | 25,145 | 56,502 | 20,693 |
| `LightGBM · soft_gate` | 4,351 | 14,040 | 25,161 | 55,475 | 20,762 |
| `LightGBM · cal_global_1.0` | 7,264 | 14,704 | 25,211 | 54,202 | 21,873 |
| `CatBoost · ols_full` | 95,289 | 144,161 | 160,136 | 158,861 | 128,922 |
| `XGBoost · ols_full` | 104,181 | 142,359 | 156,759 | 150,662 | 129,967 |

[Bảng MAE đầy đủ 7 mô hình × 6 nhóm thực nghiệm Đợt 26](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md) · [CSV Eval 3.735 dòng](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/exp26_all_eval.csv) · [Trọng số OLS Đợt 26](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/results/exp26_offline_ols_weights.json) · [Trạng thái điều phối 99/99](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/26_C3_Remaining_6Models/dispatch_state_exp26.json)
