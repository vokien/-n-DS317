# BÁO CÁO RÀ SOÁT CHÉO TỪ BƯỚC 1 ĐẾN BƯỚC 4

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Nhánh làm việc:** `feature/huynhchikien`
- **Thư mục rà soát:** `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/`
- **Phương pháp rà soát:** Đọc trực tiếp toàn bộ sản phẩm Bước 1-4, ghép độc lập lại 7 tệp `*_folds.csv` của Runner 1, đối chiếu `runner1_master_summary.csv`, `runner2_master_summary.csv`, `m1_common_rows_comparison.csv`, `table_6_1_mask_recover.csv`, mã nguồn `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb`, `DS317_Runner_Song_Song_1_Baseline_M1_M2_M3.ipynb`, `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb`, chạy lại `generate_buoc4_charts.py`, kiểm tra PNG `300 DPI` và tính hợp lệ PDF.

---

## 1. Bảng tổng hợp kết quả rà soát Bước 1 - Bảng B0/M1/M2

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Ghép độc lập 7 tệp `*_folds.csv` theo `(Model, Fold, Eval_Q)` so với `buoc1_b0_m1_m2.csv` | **Đạt** | Ghép lại độc lập đạt đúng `378` dòng (`6` biến thể × `7` mô hình × `3` fold × `3` tầng), `0` khóa trùng theo `(Variant, Model, Fold, Eval_Q, Stratum)`, `0` dòng không ghép được. Sai số cực đại `MAE`/`Delta_MAE` `< 3.6e-15`; khớp 100% `B0_N`, `Variant_N`, `Delta_N`, `B0_Source_CSV`, `Variant_Source_CSV`. | Không cần sửa `buoc1_b0_m1_m2.csv`. |
| Đối soát dòng mẫu `CatBoost / m1_a / Q2 / LE_168h` với 2 CSV gốc | **Đạt** | `00_baseline_b0_folds.csv`: `26.24699465697357h` (`2,799,536` dòng); `m1_outlier_m1_a_folds.csv`: `25.603931540065254h` (`2,781,687` dòng); `Delta_MAE = -0.643063116908316h`, `Delta_N = -17,849`. Khớp 100%. | Không cần sửa. |
| Phạm vi cột `Common_Rows` và chuẩn gạch ngang ASCII trong `buoc1_kiem_ke_nguon.md` | **Đã sửa** | `compare_m1_common_rows` (`Runner 1`, Cell 2) xác nhận `Common_Rows` là số dòng toàn tập giao (`All`), không tách riêng tầng. Rà soát phát hiện `buoc1_kiem_ke_nguon.md` còn `2` en-dash và `6` em-dash. | Đã sửa tối thiểu `buoc1_kiem_ke_nguon.md` (bổ sung xác nhận phạm vi `Common_Rows` và thay toàn bộ en-dash/em-dash về `-` ASCII). |
| Kiểm kê artifact cho bước sau (`runner2_master_summary.csv`, `detailed_predictions`, trọng số, test SHAP) | **Chờ xác minh / bổ sung từ Kaggle** | `runner2_master_summary.csv` đã có (`91 × 54`). Các tệp `detailed_predictions/*.parquet`, `runner1_saved_models.zip`, `runner2_saved_models.zip`, `q1..q4.parquet` vẫn chưa có trong workspace cục bộ (bị `.gitignore` chặn). | Cần tải từ Kaggle Output / Google Drive nhóm khi triển khai bước residual và SHAP. |

---

## 2. Bảng tổng hợp kết quả rà soát Bước 2 - Bản thảo Chương 4

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Mốc buộc bến `ata_time`, công thức `Target_Hours`, quy đổi ETA và 2-Pass Rolling Stream | **Đạt** | Khớp 100% `DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb` Cell 4 (`status == 5.0`, `sog < 0.5` kn, `30min`, `moored_points >= 2`, `pd.merge_asof(..., direction='forward')`, `Target_Hours = (ata_time - base_date_time)/3600`, `ETA_hat = t_obs + y_hat`). | Đã đánh dấu mục cần nhóm thống nhất thuật ngữ ATB vs Pilot Station. |
| Expanding Window 3 Folds, khóa tách chuyến `trip_id`, `Dual InnerVal` và tập fit tiền xử lý | **Đạt** | Khớp `DS317_01` Cell 6 & 8 (`Q1_PURE..Q4_PURE`, loại Crossing Trips, fit tĩnh chỉ trên `Q1_PURE`) và `Runner 1/2` Cell 2 (`EXPANDING_FOLDS`, `split_train_inner_val_by_trip` 15% trip theo `max(ata_time)`, `ValClean` Early Stopping, `ValCal` thô cho M7, `m2..m5.fit` chỉ trên `df_fit`). | Đã đánh dấu điểm khác biệt cách diễn đạt "con tàu hoàn toàn mới" ở `Kế hoạch hoàn thiện` dòng 78 (thực chất là `trip_id` mới, `mmsi` có thể lặp ở quý khác). |
| Danh sách 7 mô hình, thiết kế Ablation M1-M7 và ranh giới 3 nhóm chân trời | **Đạt** | Khớp `ACTIVE_MODELS` (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`). Ghi rõ ranh giới `24h` và `72h` chưa có trong `evaluate_horizon_stratified` và là **quy ước đề xuất**. | Đã đánh dấu lệch danh sách thuật toán cũ ở `Kế hoạch hoàn thiện` dòng 134 và `05_Model/README.md` dòng 32. |
| Dấu residual, phía bị phạt M6 và tách mô tả hàm mục tiêu `CatBoost Expectile` khỏi quan sát CSV | **Đã sửa** | `Module6LossAndAntiBias` (`Runner 2`, Cell 2) dùng `err = y_pred - y_true`, phạt $w = 1 + \alpha$ khi `err < 0` (Underprediction). Đã tách rõ phần thiết kế hàm `Expectile:alpha={tau}` trong `train_and_predict_model` khỏi phần quan sát kết quả CSV ngược chiều ở Bảng 2.6. | Đã sửa tối thiểu `buoc2_chuong4.md` (Mục 4.5.2). Chờ nhóm xác nhận lại câu diễn đạt M6 ở `Kế hoạch hoàn thiện` dòng 93 và quy ước dấu `Expectile:alpha` của CatBoost. |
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

## 4. Bảng tổng hợp kết quả rà soát Bước 4 - Biểu đồ Engine v2

| Hạng mục | Đạt / Đã sửa / Chờ xác minh | Bằng chứng | Tệp đã sửa hoặc việc còn thiếu |
| :--- | :---: | :--- | :--- |
| Chạy lại `generate_buoc4_charts.py`, kiểm tra PNG `>= 300 DPI`, PDF mở được và kiểm tra trực quan | **Đạt** | Script chạy thành công (`exit code 0`), xuất 4 PNG đúng `300.0 DPI` (`3408x2092` đến `4620x3102`) và 4 PDF có header `%PDF-` + `%%EOF` hợp lệ; đã mở kiểm tra trực tiếp 4 ảnh PNG không đè chữ, không cắt nhãn. | Không cần sửa script. |
| Hình 1 (Kiến trúc) & Hình 2 (B0 7 mô hình) | **Đạt** | Hình 1 ghi rõ BI Dashboard là kết nối dự kiến nét đứt; Hình 2 khớp 100% `00_baseline_b0_summary.csv`, cùng thứ tự 7 mô hình, ghi rõ đơn vị giờ, trung bình 3 fold và thang trục từng ô. | Không cần sửa. |
| Hình 3 (Delta Ablation M1-M7): mô hình khác nhau giữa các thanh, M1 Eval/Common Rows, M6 và M7 | **Đã sửa** | Số liệu khớp `runner1_master_summary.csv`, `runner2_master_summary.csv`, `m1_common_rows_comparison.csv`. Đã bổ sung giải thích rõ trong `chu_thich_bieu_do.md` về: (1) mỗi thanh dùng một mô hình khác nhau so với `B0` của chính mô hình đó, (2) sai lệch làm tròn `0.0001h` so với `*_folds.csv`, (3) lý do M6 chọn `V0c (TFT)` / `A0.5 (CatBoost)` khi xếp thuần theo $\Delta\text{MAE}$, và (4) M7 có $\Delta\text{MAE} = 0.0000\text{h}$ do giữ nguyên dự báo điểm. | Đã sửa tối thiểu `buoc4_bieu_do/chu_thich_bieu_do.md`. |
| Hình 4 (Chỉ số chuyên biệt M6 & M7) | **Đã sửa** | Khớp 100% `runner1_master_summary.csv` và `runner2_master_summary.csv`. Đã ghi rõ đơn vị `AsymCost_w2_5` (nghìn đơn vị), mốc `V0c`, tầng `All`, và ghi chú lý do không vẽ `PatchTST` trên Panel A/B để tránh rối 7 đường. | Đã sửa tối thiểu `buoc4_bieu_do/chu_thich_bieu_do.md`. |
| Kiểm kê lại `detailed_predictions/*.parquet` và rà Hình 5-6 (`B0 + CatBoost`, 3 nhóm chân trời) | **Đã sửa / Đạt** | Đã có `b0_catboost_3folds_preds.parquet` (`10,658,687` dòng, 3 fold) và xuất Hình 5-6 (`300 DPI` PNG + PDF). Đối chiếu trực tiếp `float64(y_pred) - float64(y_true)` với `00_baseline_b0_folds.csv`: **số mẫu khớp, MAE khớp trong dung sai** (`diff N = 0`, `|diff MAE| <= 5.68e-14` giờ); tổng 3 nhóm `LE_168h` đúng `8,375,980` (`8.1800h`, `21.5981h`, `61.6906h`; ngoài `[-150, +150]h`: `0.02%`, `0.08%`, `2.52%`). Đã giải thích rõ nguồn gốc độ lệch `~5.44e-7h` ở `b0_catboost_repro_check.csv` (tệp Kaggle chưa có cục bộ) là do hằng số `REF_B0_CATBOOST` bản đầu trong `kaggle_infer_b0_catboost_3folds.ipynb` lệch từ chữ số thứ 7 ở Fold 2-3. | Đã sửa `chu_thich_bieu_do.md` và `kaggle_infer_b0_catboost_3folds.ipynb`; không cần vẽ lại Hình 5-6 vì số trên hình không đổi. |

---

## 5. Các điểm khác biệt liên tài liệu chưa giải quyết được (cần nhóm chốt)

1. **Diễn đạt phía bị phạt của M6:** `00_Quan_Ly_Va_Tai_Lieu_Chung/Kế hoạch hoàn thiện và phân công công việc cuối kỳ.md` (Phần B mục 4, dòng 93) viết *"phạt nặng trường hợp dự báo tàu đến sớm... vì tàu đến sớm sẽ khiến cảng chưa kịp bố trí cầu bến, công nhân cẩu bãi nhàn rỗi"*, trộn hai chiều vật lý ngược nhau so với code `err = y_pred - y_true < 0` (`Module6LossAndAntiBias`). **Cần xác nhận:** Võ Đình Kiên & Trần Hồng Lĩnh.
2. **Quy ước dấu nhánh `CatBoost Expectile` trong M6:** `DS317_Runner_Song_Song_2_M4_M5_M6_M7.ipynb` (Cell 2, `train_and_predict_model`) dùng `tau = (1 + alpha)/(2 + alpha)`, nhưng `runner2_master_summary.csv` cho thấy CatBoost dịch `MBE`/`Underprediction_pct` ngược chiều so với 6 mô hình còn lại. **Cần xác nhận:** Trần Hồng Lĩnh & Võ Đình Kiên (kiểm tra quy ước `Expectile:alpha` của CatBoost).
3. **Danh sách 7 thuật toán trong kế hoạch/README:** `Kế hoạch hoàn thiện` (Phần D, dòng 134) ghi `(Ridge, RF, ET, LightGBM, XGBoost, CatBoost, MLP)` và `DS317_R11_Nhom03_HoSoNopDoAn/05_Model/README.md` (dòng 32) nhắc `Random Forest, Ridge`, khác với `ACTIVE_MODELS` của Engine v2 (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`). **Cần xác nhận:** Võ Đình Kiên & Nguyễn Hữu Bảo Lộc.
4. **Phạm vi "tàu hoàn toàn mới" và thuật ngữ mốc cập cảng:** `Kế hoạch hoàn thiện` (Phần B mục 1, dòng 78) viết *"những con tàu hoàn toàn mới"* trong khi code tách theo `trip_id` (không tách `mmsi`); và nhãn `ata_time` trong `DS317_01` (Cell 4) là mốc buộc bến (`status == 5.0`, ATB) thay vì phao hoa tiêu/vùng neo. **Cần xác nhận:** Võ Đình Kiên.
5. **Thiếu artifact để hoàn thiện kiểm định thống kê, 2 biểu đồ cấp mẫu và tích hợp BI Dashboard:** Chưa có kết quả `p-value` M1/M2 (chờ Lê Sỹ Liêm), chưa có `detailed_predictions/*.parquet` và `runner*_saved_models.zip` cục bộ (tải từ Kaggle/Google Drive nhóm), và chưa có `app.py` trong `03_SourceCode/` (chờ Đỗ Văn Lộc).
