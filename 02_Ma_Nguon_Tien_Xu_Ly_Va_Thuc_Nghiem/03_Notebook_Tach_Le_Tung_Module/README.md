# Phân Hệ Notebook Tách Lẻ Từng Module (`03_Notebook_Tach_Le_Tung_Module/`)

Thư mục này chứa 9 Jupyter Notebook chuẩn **Engine v2 chạy đa hạt giống (`SEEDS = [42, 100, 999]`, báo cáo `Mean +/- Std`)**, được phân rã độc lập theo từng module nghiên cứu thành phần (Ablation Study) từ **Baseline B0** đến **Module M8**. Phân hệ này thay thế hoàn toàn phân hệ Runner song song v2 cũ để đảm bảo mọi thí nghiệm đều có thể chạy độc lập, ổn định trên Kaggle GPU T4 và tổng hợp kết quả đa hạt giống thống nhất.

---

## 1. Mục Đích và Vai Trò Kỹ Thuật

Các notebook tách lẻ chạy 3 seed được thiết kế nhằm đáp ứng 3 mục tiêu chính:
1. **Thực nghiệm đa hạt giống độc lập:** Mỗi notebook tự động chạy lặp qua 3 hạt giống `SEEDS = [42, 100, 999]` x 3-Fold Expanding Window trên 7 mô hình Engine v2 và xuất bảng tổng hợp `Mean +/- Std` cùng gói kết quả `*_results_3seeds.zip`.
2. **Tối ưu hiệu năng và chống quá tải Kaggle:** Tách riêng từng module, cache dữ liệu/chỉ mục DL một lần mỗi fold kèm stage tensor lên GPU khi đủ VRAM, dọn `preds/` (`M1`), hợp nhất chạy 1 lượt 2 bộ hiệu chuẩn (`M7`), bỏ qua nhánh lặp (`RUN_BASELINE = False` ở `M3`/`M5`/`M8`), và hỗ trợ `RESUME_INPUT_DIR` + checkpoint ZIP nguyên tử (`M6`).
3. **Đối chiếu và tái lập thành phần:** Thuận tiện phân tích sâu từng module (ví dụ: đối chiếu common-rows của `M1` qua 3 seed, 4 chiến lược điền khuyết `M2`, mất mát bất đối xứng `M6`, làm giàu cụm và chuỗi thời gian `M8`) phục vụ viết báo cáo chuyên đề.

---

## 2. Danh Mục 9 Notebook Phân Rã Độc Lập (3 Seeds)

| STT | Tên Notebook | Module nghiên cứu | Nội dung kỹ thuật và thuật toán | Phân công phụ trách |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `DS317_Thuc_Nghiem_00_Baseline_3Seeds.ipynb` | **Baseline B0** | Huấn luyện 7 mô hình Engine v2 (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) trên tập thuộc tính gốc với 3 seed (`42, 100, 999`) để làm mốc đối chứng ($MAE \approx 23.78h - 24.94h$ ở tầng $\le 168h$ trên lượt chạy 1-seed chuẩn). | **Võ Đình Kiên & Trần Hồng Lĩnh** |
| 2 | `DS317_Thuc_Nghiem_M1_Loc_Ngoai_Lai_3Seeds.ipynb` | **Module M1** | Khảo sát thuật toán lọc ngoại lai theo IQR truyền thống (`M1-A`) và IQR thích ứng theo loại tàu (`M1-B`) qua 3 seed; gộp đối chiếu common-rows (`m1_v2_common_rows_comparison_3seeds.csv`, `_mean_std.csv`) và tự động dọn thư mục tạm `preds/` sau mỗi seed. | **Huỳnh Chí Kiên** |
| 3 | `DS317_Thuc_Nghiem_M2_Dien_Khuyet_3Seeds.ipynb` | **Module M2** | Đánh giá 4 chiến lược điền khuyết giá trị thiếu qua 3 seed: M2-V1 (Bù trừ góc), M2-V2 (Điền kế tiếp nhân quả `ffill`, `limit=6`, không nhìn tương lai), M2-V3 (Hình học thân vỏ), M2-V4 (Kết hợp toàn diện). | **Đỗ Văn Lộc** |
| 4 | `DS317_Thuc_Nghiem_M3_Tao_Dac_Trung_3Seeds.ipynb` | **Module M3** | Đánh giá hiệu quả của 6 nhóm đặc trưng tương tác qua 3 seed: G1 Động học ($sog \times \cos(heading)$), G2 Không gian bến, G3 Thân vỏ ($length \times width \times draft$), G4 Lịch sử hành trình, G5 Tương tác phi tuyến, G6 Kết hợp toàn bộ (`RUN_BASELINE = False` mặc định tránh chạy trùng `00_Baseline`). | **Quách Tuấn Kiệt** |
| 5 | `DS317_Thuc_Nghiem_M4_Thoi_Tiet_RTMA_3Seeds.ipynb` | **Module M4** | Đánh giá tác động của 32 đặc trưng khí tượng NOAA RTMA 2025 (vận tốc gió ngược chiều, gió ngang, nhiệt độ mặt biển, áp suất khí quyển) đến độ chính xác ETA qua 3 seed (giải phóng cache sidecar sau mỗi seed). | **Võ Đình Kiên** |
| 6 | `DS317_Thuc_Nghiem_M5_Chon_Loc_Dac_Trung_3Seeds.ipynb` | **Module M5** | Thử nghiệm các chiến lược lựa chọn đặc trưng qua 3 seed: xếp hạng độ tương hỗ thông tin (Mutual Information top 16, top 12) kết hợp biến đổi hàm logarithm $log1p(x)$ (`RUN_BASELINE = False` mặc định). | **Nguyễn Hữu Bảo Lộc** |
| 7 | `DS317_Thuc_Nghiem_M6_Mat_Mat_Bat_Doi_Xung_3Seeds.ipynb` | **Module M6** | Thử nghiệm hàm mất mát bất đối xứng (Asymmetric Loss) với $\alpha \in \{0.0, 0.5, 1.0, 1.5, 2.0, 2.5\}$ qua 3 seed; đã sửa `CatBoost Expectile` (`eval_metric` đồng bộ theo `loss_function`) và bổ sung `RESUME_INPUT_DIR` + atomic partial ZIP checkpoint sau từng biến thể. | **Trần Hồng Lĩnh** |
| 8 | `DS317_Thuc_Nghiem_M7_Gom_Cum_Khoang_Sai_So_3Seeds.ipynb` | **Module M7** | Thiết lập khoảng tin cậy conformal không tham số và phân cụm sai số thích ứng (`M7_Global` + `M7_Adaptive`) trong 1 lượt huấn luyện chung mỗi fold, đồng thời xuất tổng hợp `m7_v2_clusters_3seeds.csv` và `m7_v2_clusters_mean_std.csv` qua 3 seed. | **Lê Sỹ Liêm** |
| 9 | `DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian_3Seeds.ipynb` | **Module M8** | Làm giàu đặc trưng Chương 8 (`K-means k=4`, `GMM`, `iForest`, lệch nội cụm, cờ rủi ro ngữ cảnh) và Chương 10 (chuỗi quá khứ trong `trip_id`, `eta_kinematic_prior`, `eta_cluster_moe_oof` GroupKFold theo `trip_id`); `EXP4_TH2_CleanTrain` lọc nhiễu trên Fit trước khi fit cụm/MoE (Val/Eval giữ nguyên); `RUN_BASELINE = False` mặc định; vector hóa tra cứu nội cụm và bỏ qua GMM/iForest khi chỉ bật C10. | *Chưa phân công* |

---

## 3. Luồng Dữ Liệu và Quan Hệ với Output

```text
[02_Ma_Nguon_.../03_Notebook_Tach_Le_Tung_Module/] (*_3Seeds.ipynb)
        │
        ├── Từng notebook chạy độc lập qua 3 seed (42, 100, 999)
        │
        ▼ (Xuất *_results_3seeds.zip & *_master_summary_mean_std.csv)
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

- **Lưu ý:** Kết quả thực nghiệm 1-seed lịch sử của Engine v2 vẫn được lưu trữ tại [`07_Runner_Song_Song_1_Baseline_M1_M2_M3/`](../../05_Output_Cac_Notebook/07_Runner_Song_Song_1_Baseline_M1_M2_M3/README.md) và [`08_Runner_Song_Song_2_M4_M5_M6_M7/`](../../05_Output_Cac_Notebook/08_Runner_Song_Song_2_M4_M5_M6_M7/README.md). Các lượt chạy đa hạt giống mới từ 9 notebook `*_3Seeds.ipynb` xuất gói `*_results_3seeds.zip` và bảng tổng hợp `*_master_summary_mean_std.csv` để lưu vào `05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/`.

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
