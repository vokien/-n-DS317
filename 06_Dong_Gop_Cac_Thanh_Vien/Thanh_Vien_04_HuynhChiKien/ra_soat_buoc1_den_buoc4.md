# BÁO CÁO RÀ SOÁT CHÉO TỪ BƯỚC 1 ĐẾN BƯỚC 4

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Nhánh làm việc:** `feature/huynhchikien`
- **Thư mục rà soát:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/`
- **Phương pháp rà soát (Cập nhật chuẩn Engine v2.1 - 3 Seeds):** Đối chiếu toàn bộ sản phẩm Bước 1-4 với bộ dữ liệu **Engine v2.1 (3 Seeds: `[42, 100, 999]`)** trong `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/`, `10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`, `11_Phan_Tich_Bo_Sung_3Seeds/` và `generate_charts_and_roi_3seeds.py`.

---

## 1. Bảng tổng hợp kết quả rà soát Bước 1 - Bảng B0/M1/M2 (3 Seeds)

| Hạng mục | Đạt / Đã sửa | Bằng chứng | Ghi chú cập nhật |
| :--- | :---: | :--- | :--- |
| Tái lập bảng `buoc1_b0_m1_m2.csv` theo chuẩn 3 Seeds (`[42, 100, 999]`) | **Đã đồng bộ** | Tổng hợp `378` dòng trung bình 3 seeds từ `baseline_v2_master_horizons_3seeds.csv`, `m1_v2_master_horizons_3seeds.csv` và `m2_v2_master_horizons_3seeds.csv`. | Loại bỏ số liệu 1-seed cũ; giữ đúng 14 cột cấu trúc. |
| Đối chiếu `M1 Common Rows` & chuẩn gạch ngang ASCII | **Đạt** | `m1_v2_common_rows_3seed_summary_delta.csv` và `m1_v2_common_rows_comparison_mean_std.csv` đã có đầy đủ trong `09_Notebook_Tach_Le_Tung_Module/M1_Loc_Ngoai_Lai/results/`. | Khớp `0` en-dash/em-dash trong `buoc1_kiem_ke_nguon.md`. |
| Artifact trọng số, dự báo chi tiết và SHAP 3.48M dòng | **Hoàn tất** | Đã có `05_Model/Engine_v2_1_3Seeds/`, `detailed_predictions/seed_42/` và `11_Phan_Tich_Bo_Sung_3Seeds/shap_additivity_check_all12_2models.csv` (`3.48M` dòng Eval Fold 3). | Đã chuyển giao đủ sang Bước 5 SHAP & Web Demo. |

---

## 2. Bảng tổng hợp kết quả rà soát Bước 2 - Bản thảo Chương 4

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Mốc buộc bến `ata_time`, công thức `Target_Hours`, quy đổi ETA và 2-Pass Rolling Stream | **Đạt** | Khớp 100% `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb` Cell 4 (`status == 5.0`, `sog < 0.5` kn, `30min`, `moored_points >= 2`, `pd.merge_asof(..., direction='forward')`, `Target_Hours = (ata_time - base_date_time)/3600`, `ETA_hat = t_obs + y_hat`). | Đã đánh dấu mục cần nhóm thống nhất thuật ngữ ATB vs Pilot Station. |
| Expanding Window 3 Folds, khóa tách chuyến `trip_id`, `Dual InnerVal` và tập fit tiền xử lý | **Đạt** | Khớp `DS317_01` Cell 6 & 8 (`Q1_PURE..Q4_PURE`, loại Crossing Trips, fit tĩnh chỉ trên `Q1_PURE`) và `Engine v2.1 (3 seeds).1/2` Cell 2 (`EXPANDING_FOLDS`, `split_train_inner_val_by_trip` 15% trip theo `max(ata_time)`, `ValClean` Early Stopping, `ValCal` thô cho M7, `m2..m5.fit` chỉ trên `df_fit`). | Đã đánh dấu điểm khác biệt cách diễn đạt "con tàu hoàn toàn mới" ở `Kế hoạch hoàn thiện` dòng 78 (thực chất là `trip_id` mới, `mmsi` có thể lặp ở quý khác). |
| Danh sách 7 mô hình, thiết kế Ablation M1-M7 và ranh giới 3 nhóm chân trời | **Đạt** | Khớp `ACTIVE_MODELS` (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`). Ghi rõ ranh giới `24h` và `72h` chưa có trong `evaluate_horizon_stratified` và là **quy ước đề xuất**. | Đã đánh dấu lệch danh sách thuật toán cũ ở `Kế hoạch hoàn thiện` dòng 134 và `05_Model/README.md` dòng 32. |
| Dấu residual, phía bị phạt M6 và tách mô tả hàm mục tiêu `CatBoost Expectile` khỏi quan sát CSV | **Đã sửa** | `Module6LossAndAntiBias` (`Engine v2.1 (3 seeds).1`, Cell 2) dùng `err = y_pred - y_true`, phạt $w = 1 + \alpha$ khi `err < 0` (Underprediction). Đã tách rõ phần thiết kế hàm `Expectile:alpha={tau}` trong `train_and_predict_model` khỏi phần quan sát kết quả CSV ngược chiều ở Bảng 2.6. | Đã sửa tối thiểu `buoc2_chuong4.md` (Mục 4.5.2). Chờ nhóm xác nhận lại câu diễn đạt M6 ở `Kế hoạch hoàn thiện` dòng 93 và quy ước dấu `Expectile:alpha` của CatBoost. |
| Sơ đồ kiến trúc và trạng thái tích hợp BI Dashboard | **Đạt** | `DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/` và `07_Demo/` chưa có `app.py`; sơ đồ Mermaid trong `buoc2_chuong4.md` ghi rõ là điểm kết nối dự kiến (chưa xác minh tích hợp). | Chờ Đỗ Văn Lộc hoàn thiện `app.py` để xác minh tích hợp thực tế. |

---

## 3. Bảng tổng hợp kết quả rà soát Bước 3 - Kết quả M1/M2 của Chương 5

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Tính lại toàn bộ bảng số liệu M1, M2 theo trung bình không trọng số 3 fold và giải thích sai lệch làm tròn | **Đạt** | Đối chiếu khớp `*_summary.csv` (sai lệch `< 5e-5`) và Bảng 2.1-2.2 của `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md`; giải thích rõ chênh `0.0001h` do làm tròn 4 chữ số trước khi trừ (`V3_Solo_HinhHoc TFT All`, `m1_b ST-GNN All`). | Không có lỗi số liệu. |
| Tách riêng M1 Eval vs Common Rows, tính nhất quán từng fold và tuyên bố "tốt nhất" | **Đạt** | Bảng 5.M1.1 (`Eval`) tách khỏi Bảng 5.M1.2 (`Common Rows`); ghi rõ `Common_Rows` là số dòng toàn cục (`All`); nêu rõ số fold cải thiện (`CatBoost - m1_a`: 3/3 fold ở `LE_168h`, 2/3 ở `All`; `ST-GNN - m1_b`: 3/3 ở `All`, 1/3 ở `LE_168h`) và nêu đủ tiêu chí xếp hạng, mô hình, tầng cho mọi tuyên bố "tốt nhất". | Không cần sửa. |
| M2: phân biệt ETA (giờ) vs Mask-and-Recover (mét) và phạm vi `Delta_N = 0` | **Đã sửa** | Tách rõ Bảng 5.M2.1 (giờ) khỏi Bảng 5.M2.2 (mét). Kiểm tra mã nguồn `Module2Imputer..Module2_V4_FullCombined` (`drop = 0`, `sort_values = 0`) xác nhận M2 không loại hay sắp xếp lại dòng Eval nên bảo toàn cùng tập `_eval_row_id` như B0 (bổ sung luận chứng code đi kèm `Delta_N = 0`). | Đã sửa tối thiểu `buoc3_chuong5_m1_m2.md` (Mục 5.Y). |
| Link `table_6_1_mask_recover.csv`, các đường dẫn tương đối và kết luận ý nghĩa thống kê | **Đạt** | Kiểm tra đĩa xác nhận `05_Output_Cac_Notebook/06_DS317_Tong_Hop_Xuat_So_Lieu_BTVN/IMPUTE_BENCHMARK/table_6_1_mask_recover.csv` và toàn bộ đường dẫn tương đối đều tồn tại. Chưa có tệp kết quả `p-value` cho B0 vs M1/M2 nên không kết luận ý nghĩa thống kê. | Chờ Lê Sỹ Liêm xuất kết quả kiểm định Wilcoxon / Diebold-Mariano / Paired Bootstrap. |

---

## 4. Bảng tổng hợp kết quả rà soát Bước 4 - Biểu đồ Engine v2.1 (3 seeds)

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Chạy `generate_buoc4_charts.py` (gọi `generate_charts_and_roi_3seeds.py`), xuất biểu đồ 3-Seed (`300 DPI` PNG + PDF) | **Đạt** | Hình 1-7 & 9 đồng bộ 100% giữa `buoc4_bieu_do/` và `11_Phan_Tich_Bo_Sung_3Seeds/charts/`. | Đã cập nhật wrapper script `generate_buoc4_charts.py` sang 3-Seed. |
| Hình 1-4 & Hình 5-7, 9 (`Engine v2.1 3-Seed`) | **Đạt** | Khớp 100% `baseline_v2_master_summary_mean_std.csv`, `m1..m8_v2_master_summary_mean_std.csv`, `combined_3seed_mean_std.csv`, `m7_plus_7models_summary_mean_std.csv` và `time_group_4horizons_fold3_seed42.csv`. | Xem chi tiết chú thích từng hình trong `chu_thich_bieu_do.md`. |
| Trạng thái tích hợp Web Demo, Kiểm định Wilcoxon & M6 CatBoost Expectile | **Đã hoàn tất** | Web Demo (`Thanh_Vien_02_DoVanLoc/app.py` -> `03_SourceCode/demo_app/`) đã chạy thật; kiểm định Wilcoxon Holm-Bonferroni (`21,924` dòng) & vá `CatBoost Expectile` (`eval_metric=loss_fn`, `Underprediction_pct 49.91% -> 40.73%`) đã hoàn tất trong bộ 3-Seed. | Đã khóa nhất quán giữa `buoc2_chuong4.md`, `chu_thich_bieu_do.md` và báo cáo tổng hợp. |
