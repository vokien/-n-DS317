# Phân Hệ Notebook Hợp Nhất Từng Module (`03_Notebook_Tach_Le_Tung_Module/`)

Thư mục này chứa **10 Jupyter Notebook hợp nhất chuẩn Engine v2.1 Full Exporter (`SEEDS = [42, 100, 999]`, báo cáo `Mean +/- Std`)**, từ **Baseline B0**, **Module M1..M7**, **M7+ Safe Conformal Prediction**, đến **Module M8**. Mỗi notebook đã tích hợp trọn vẹn cả engine huấn luyện lẫn trình xuất artifacts chuẩn (`results/`, `saved_models/`, `parameters/`, `detailed_predictions/`, `execution_flags/`, `export_manifest.json` SHA-256) và đánh giá trên đầy đủ **5+2 khoảng thời gian** (`H1_LE_24h` `[0,24]`, `H2a_24_48h` `(24,48]`, `H2b_48_72h` `(48,72]`, `H3_72_168h` `(72,168]`, `H4_GT_168h` `>168h`, kèm `LE_168h`, `All`).

---

## 1. Mục Đích và Vai Trò Kỹ Thuật

Các notebook tách lẻ chạy 3 seed được thiết kế nhằm đáp ứng 3 mục tiêu chính:
1. **Thực nghiệm đa hạt giống độc lập:** Mỗi notebook tự động chạy lặp qua 3 hạt giống `SEEDS = [42, 100, 999]` x 3-Fold Expanding Window trên 7 mô hình Engine v2.1 và xuất bảng tổng hợp `Mean +/- Std`.
2. **Chuẩn hóa Engine v2.1 (Zero-Leakage & Công bằng thống kê):** Thống nhất `RECOVER_Q1_RAW_NANS = True` kèm `_restore_q1_original_nans` trên cả 11 notebook; tách rời hoàn toàn 3 tập theo `trip_id` (`80% Fit / 10% Val_ES / 10% Val_Cal`); `ST-GNN` chuyển sang đồ thị quy nạp nhân quả `[B, T, T]` trên 12 bước quá khứ (không còn rò rỉ xuyên batch/tương lai, dùng `eval_bs = batch_size * 8`); huấn luyện DL dùng cyclic pre-permuted buffer `250,000` dòng/epoch để phủ dữ liệu rộng hơn; hỗ trợ kiểm định Wilcoxon ghép cặp theo từng chuyến đi + hiệu chỉnh Holm-Bonferroni.
3. **Tối ưu hiệu năng và chống quá tải Kaggle:** Cache dữ liệu/chỉ mục DL một lần mỗi fold kèm stage tensor lên GPU khi đủ VRAM, dọn `preds/` (`M1`), hợp nhất chạy 1 lượt 2 bộ hiệu chuẩn (`M7`) với bảng `*_m7_clusters.csv` cho cả `M7_Global` lẫn `M7_Adaptive`, bỏ qua nhánh lặp (`RUN_BASELINE = False` ở `M3`/`M5`/`M8`), và hỗ trợ `RESUME_INPUT_DIR` + checkpoint ZIP nguyên tử (`M6`).
4. **Đối chiếu và tái lập thành phần:** Thuận tiện phân tích sâu từng module (ví dụ: đối chiếu common-rows của `M1` qua 3 seed, 4 chiến lược điền khuyết `M2`, biến đổi `log1p` và Duan smearing `M5`, mất mát bất đối xứng `M6`, làm giàu cụm và chuỗi thời gian `M8`) phục vụ viết báo cáo chuyên đề.

---

## 2. Danh Mục 9 Notebook Phân Rã Độc Lập (3 Seeds)

| STT | Tên Notebook | Module nghiên cứu | Nội dung kỹ thuật và thuật toán | Phân công phụ trách |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `DS317_Thuc_Nghiem_00_Baseline_3Seeds.ipynb` | **Baseline B0** | Huấn luyện 7 mô hình Engine v2.1 (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) trên tập thuộc tính gốc `BASELINE_20_FEATURES` với 3 seed (`42, 100, 999`) để làm mốc đối chứng (`LE_168h MAE = 24.2287h - 24.8272h`, `All MAE = 109.1404h - 110.8330h`). | **Võ Đình Kiên & Trần Hồng Lĩnh** |
| 2 | `DS317_Thuc_Nghiem_M1_Loc_Ngoai_Lai_3Seeds.ipynb` | **Module M1** | Khảo sát bộ lọc bước nhảy tọa độ GPS nhân quả theo điểm hợp lệ gần nhất trong cửa sổ $\le 60$ phút: `M1-A` (`Module1SpeedCap`: $> 45$ hải lý/giờ) và `M1-B` (`Module1SpeedConsistency`: $> 45$ kn hoặc $> 30$ kn & chênh $\max(SOG) > 20$ kn) qua 3 seed; gộp đối chiếu common-rows kèm Wilcoxon theo từng `trip_id` + Holm-Bonferroni và tự động dọn `preds/` an toàn khi `RESUME_FROM_DISK`. | **Huỳnh Chí Kiên** |
| 3 | `DS317_Thuc_Nghiem_M2_Dien_Khuyet_3Seeds.ipynb` | **Module M2** | Đánh giá 4 chiến lược điền khuyết giá trị thiếu qua 3 seed: M2-V1 (Bù trừ góc), M2-V2 (Điền kế tiếp nhân quả `ffill`, `limit=6`, không nhìn tương lai), M2-V3 (Hình học thân vỏ), M2-V4 (Kết hợp toàn diện). | **Đỗ Văn Lộc** |
| 4 | `DS317_Thuc_Nghiem_M3_Tao_Dac_Trung_3Seeds.ipynb` | **Module M3** | Đánh giá hiệu quả của 6 nhóm đặc trưng tương tác qua 3 seed: G1 Động học ($sog \times \cos(heading)$), G2 Không gian bến, G3 Thân vỏ ($length \times width \times draft$), G4 Lịch sử hành trình, G5 Tương tác phi tuyến, G6 Kết hợp toàn bộ (`RUN_BASELINE = False` mặc định tránh chạy trùng `00_Baseline`). | **Quách Tuấn Kiệt** |
| 5 | `DS317_Thuc_Nghiem_M4_Thoi_Tiet_RTMA_3Seeds.ipynb` | **Module M4** | Đánh giá tác động của 32 đặc trưng khí tượng NOAA RTMA 2025 (vận tốc gió ngược chiều, gió ngang, nhiệt độ mặt biển, áp suất khí quyển) đến độ chính xác ETA qua 3 seed (giải phóng cache sidecar sau mỗi seed). | **Võ Đình Kiên** |
| 6 | `DS317_Thuc_Nghiem_M5_Chon_Loc_Dac_Trung_3Seeds.ipynb` | **Module M5** | Thử nghiệm các chiến lược lựa chọn đặc trưng qua 3 seed: xếp hạng độ tương hỗ thông tin (Mutual Information top 16, top 12) kết hợp biến đổi hàm logarithm $log1p(x)$ và biến thể đối chứng Duan smearing `T1_all20_log1p_smear` (`RUN_BASELINE = False` mặc định). | **Nguyễn Hữu Bảo Lộc** |
| 7 | `DS317_Thuc_Nghiem_M6_Mat_Mat_Bat_Doi_Xung_3Seeds.ipynb` | **Module M6** | Thử nghiệm hàm mất mát bất đối xứng (Asymmetric Loss) với $\alpha \in \{0.0, 0.5, 1.0, 1.5, 2.0, 2.5\}$ qua 3 seed; đã sửa `CatBoost Expectile` (`eval_metric` đồng bộ theo `loss_function`) và bổ sung `RESUME_INPUT_DIR` + atomic partial ZIP checkpoint sau từng biến thể. | **Trần Hồng Lĩnh** |
| 8 | `DS317_Thuc_Nghiem_M7_Gom_Cum_Khoang_Sai_So_3Seeds.ipynb` | **Module M7** | Thiết lập khoảng tin cậy conformal không tham số trên tập `Val_Cal` tách rời (10% chuyến mới nhất) và phân cụm sai số thích ứng (`M7_Global` + `M7_Adaptive`) trong 1 lượt huấn luyện chung mỗi fold, đồng thời xuất `m7_v2_clusters_3seeds.csv` và `m7_v2_clusters_mean_std.csv` cho cả `M7_Global` lẫn `M7_Adaptive`. | **Lê Sỹ Liêm** |
| 9 | `DS317_Thuc_Nghiem_M7_Plus_3Seeds.ipynb` | **Module M7+** | Hợp nhất toàn bộ 7 biến thể Conformal Prediction (`E0_M7_Global`, `E0_M7_Adaptive`, `E1_Norm_Mondrian`, `E3_CQR_Mondrian_TripWt`, `E4_Asym_CQR_0.030_0.070`, `E4_Asym_Norm_0.030_0.070`, `E5_Delayed_ACI_g0.005`) trên 7 mô hình (kèm CQR Multi-Quantile 5-head) + xuất trọn bộ `results/`, `saved_models/`, `parameters/`, `detailed_predictions/`, `execution_flags/`, `export_manifest.json` và `m7_plus_demo_calibrator_seed42_fold3.joblib`. | **Hợp nhất nhóm** |
| 10 | `DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian_3Seeds.ipynb` | **Module M8** | Làm giàu đặc trưng Chương 8 (`K-means k=4`, `GMM` căn chỉnh nhãn Hungarian khớp K-means, `iForest`, lệch nội cụm, cờ rủi ro ngữ cảnh) và Chương 10 (chuỗi quá khứ trong `trip_id`, `eta_kinematic_prior`, `eta_cluster_moe_oof` GroupKFold theo `trip_id` fit Ridge mềm theo trọng số GMM); `EXP4_TH2_CleanTrain` lọc nhiễu trên Fit trước khi fit cụm/MoE (Val/Eval giữ nguyên); `RUN_BASELINE = False` mặc định; vector hóa tra cứu nội cụm và bỏ qua GMM/iForest khi chỉ bật C10. | *Chưa phân công* |

---

## 3. Luồng Dữ Liệu và Quan Hệ với Output

```text
[02_Ma_Nguon_.../03_Notebook_Tach_Le_Tung_Module/] (*_3Seeds.ipynb)
        │
        ├── Từng notebook chạy độc lập qua 3 seed (42, 100, 999)
        │
        ▼ (Xuất bảng tổng hợp *_master_summary_mean_std.csv & artifacts)
[05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/]
        ├── 00_Baseline/
        ├── M1_Loc_Ngoai_Lai/
        ├── M2_Dien_Khuyet/
        ├── M3_Tao_Dac_Trung/
        ├── M4_Thoi_Tiet_RTMA/
        ├── M5_Chon_Loc_Dac_Trung/
        ├── M6_Mat_Mat_Bat_Doi_Xung/
        ├── M7_Gom_Cum_Khoang_Sai_So/
        └── M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/
```

- **Lưu ý:** Các lượt chạy đa hạt giống chuẩn Engine v2.1 từ 9 notebook `*_3Seeds.ipynb` xuất bộ `results/` (`*_master_summary_mean_std.csv`, chi tiết `seed_42/100/999`), `parameters/`, `saved_models/`, `detailed_predictions/` và `manifests/` lưu tập trung tại [`05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/`](../../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/README.md).

---

## 4. Hướng Dẫn Sử Dụng

1. Mở notebook `DS317_Thuc_Nghiem_*_3Seeds.ipynb` tương ứng bằng Kaggle Kernel (khuyến nghị GPU Tesla T4), JupyterLab hoặc VS Code.
2. Ở Cell 1 (cấu hình thực nghiệm), kiểm tra hoặc điều chỉnh các tham số điều khiển chính:
   - `SEEDS = [42, 100, 999]`: danh sách hạt giống chạy lặp (có thể rút gọn khi chạy kiểm thử nhanh).
   - `MAX_TRIPS_PER_QUARTER = 2500`: số chuyến tối đa lấy mẫu mỗi quý khi dựng `QUARTER_CACHE`.
   - `RESUME_FROM_DISK = True`: tự động bỏ qua các biến thể đã có đủ `.flag` và CSV kết quả trên đĩa.
   - `RUN_BASELINE = False` (`M3`, `M5`, `M8`) / `RUN_M4_BASELINE = False` (`M4`): mặc định bỏ qua biến thể Baseline trùng lặp với `00_Baseline`; bật `True` nếu muốn chạy độc lập trong cùng notebook.
   - `RESUME_INPUT_DIR = None` (riêng `M6`): nếu chia chạy `M6` qua nhiều phiên Kaggle, gắn `m6_v2_results_3seeds_partial.zip` (hoặc thư mục output phiên trước) vào Input và gán đường dẫn đó cho `RESUME_INPUT_DIR`.
3. Chạy lần lượt các cell từ đầu đến cuối; Cell cuối tự động tính `Mean +/- Std` qua 3 seed và đóng gói file ZIP kết quả.
