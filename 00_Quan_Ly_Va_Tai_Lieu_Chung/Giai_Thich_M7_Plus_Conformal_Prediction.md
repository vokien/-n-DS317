# Tóm Tắt & Giải Thích: Định Lượng Bất Định bằng Khoảng Dự Báo An Toàn & Conformal Prediction (`M7+`)

Tài liệu này giải thích ngắn gọn, dễ hiểu nhất về **Module M7+** trong đồ án DS317: nó giải quyết vấn đề gì, Input/Output là gì, đã chỉnh sửa những gì so với bản cũ (`M7`), và tại sao phải sửa như vậy.

---

## 1. Ý tưởng cốt lõi: "Khoảng Dự Báo An Toàn" & "Conformal Prediction" là gì?

* **Dự báo điểm (`ETA` truyền thống):** Mô hình chỉ trả về **1 con số duy nhất**, ví dụ: *"Còn 20 giờ nữa tàu cập bến"*. Trên thực tế, gió bão hay ùn tắc luồng có thể làm tàu đến sớm hơn hoặc trễ hơn con số 20h này. Nếu cảng tin tuyệt đối vào 1 con số, rất dễ bị **đặt cẩu/công nhân chờ hụt** (nếu tàu trễ) hoặc **tàu phải neo chờ ngoài luồng** (nếu tàu đến sớm).
* **Định lượng bất định (Khoảng dự báo an toàn):** Thay vì 1 con số cứng, hệ thống trả về **1 khoảng thời gian an toàn `[Cận dưới, Cận trên]`** (ví dụ: `[12 giờ, 28 giờ]`).
* **Conformal Prediction (Hiệu chuẩn bảo toàn):** Là kỹ thuật toán học bọc **bên ngoài** mô hình dự báo điểm sẵn có (CatBoost, LightGBM, XGBoost...) để tính ra khoảng `[Cận dưới, Cận trên]` sao cho **xác suất tàu đến thực tế rơi đúng vào khoảng này đạt mức cam kết** (trong đồ án đặt mục tiêu **90%**, tức cho phép sai lệch tối đa `alpha = 10%`).
  * **Điểm hay nhất:** Vì chỉ là lớp hậu xử lý (post-hoc) bọc bên ngoài, nó **KHÔNG làm ảnh hưởng hay giảm độ chính xác dự báo điểm (`MAE`)** của mô hình chính.

---

## 2. Input và Output của Module `M7+`

| Thành phần | Chi tiết |
| :--- | :--- |
| **Input (Đầu vào)** | 1. **Dự báo điểm (`y_hat`)**: Thời gian dự kiến tàu cập bến từ cả **7 mô hình Engine v2.1** (`LightGBM`, `XGBoost`, `CatBoost`, `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`) trên 20 đặc trưng cơ sở `BASELINE_20_FEATURES` (`B0`) để đối chứng công bằng 1-1 với `M7_Global` & `M7_Adaptive`.<br>2. **Đặc trưng chuyến đi (`X`)**: Khoảng cách tới cảng, tốc độ, trạng thái AIS, kích thước tàu...<br>3. **Tập hiệu chuẩn (`ValCal`)**: Dữ liệu kiểm chứng tách riêng `80/10/10` theo `trip_id` (`Zero Leakage`, 3 Seeds `[42, 100, 999]` × 3 Folds).<br>4. **Mức rủi ro mục tiêu (`alpha = 0.10`)**: Mục tiêu bao phủ 90% số tàu. |
| **Output (Đầu ra)** | 1. **`p_dwell`**: Xác suất nhận diện tàu thuộc nhóm **đang chạy thật vào bến (`Active Approach`)** hay **có nguy cơ neo đậu dài ngày (`Dwell Risk`, > 7 ngày)**.<br>2. **Khoảng dự báo an toàn `[Lower, Upper]` (giờ)**: Khung giờ an toàn riêng cho từng tàu.<br>3. **Chỉ số đánh giá**:<br>   - `PICP_pct`: Tỷ lệ tàu đến thực tế rơi đúng vào khung an toàn (mục tiêu ~90%).<br>   - `MPIW_hours`: Độ rộng trung bình của khung (càng hẹp càng hữu ích cho điều độ).<br>   - `Winkler_Score`: Điểm tổng hợp phạt nặng nếu khung quá rộng hoặc tàu rơi ra ngoài.<br>   - `Exp_Berth_Cost_USD`: Chi phí giữ cầu bến & phạt đến sớm/trễ kỳ vọng quy đổi ra USD. |

---

## 3. Đã chỉnh sửa những gì so với `M7` cũ và TẠI SAO?

### Vấn đề chết người của `M7` cũ (`E0_M7_Global`, `E0_M7_Adaptive`)
Trong dữ liệu AIS thực tế (`Engine v2.1 3-Seed`, trung bình `3,494,499` bản ghi/Fold):
* **79.05%** mẫu là tàu chạy vào bến bình thường (`LE_168h`, dưới 7 ngày).
* **20.95%** mẫu là tàu **neo đậu hoặc chờ bến dài ngày** ngoài cảng (`GT_168h`, trên 7 ngày), có sai số dự báo lên tới hàng trăm giờ.

`M7` cũ **trộn chung hai chế độ này** trong không gian sai số thô chưa chuẩn hóa `sigma(x)`. Hậu quả là một con tàu chỉ còn **dưới 24 giờ nữa cập bến (`H1_LT_24h`, chiếm `33.56%`)** lại bị gán khung an toàn rộng tới **`784.47h - 1,027.04h` (~33 - 43 ngày)**! Một khung dự báo rộng hơn cả tháng cho con tàu sắp cập bến trong ngày là **vô nghĩa trong vận hành** và làm chi phí giữ cầu bến kỳ vọng bị đội lên rất cao.

### 5 chỉnh sửa cốt lõi trong `M7+`

| Chỉnh sửa trong `M7+` | Làm cụ thể thế nào? | Tại sao phải chỉnh sửa? |
| :--- | :--- | :--- |
| **1. Tách chế độ tàu (`Regime Gating` - `p_dwell`)** | Dùng bộ phân loại phụ học hoàn toàn trên tập `df_fit` (không rò rỉ) để gán nhãn: tàu đang chạy vào bến (`Regime_Active`) vs tàu có nguy cơ neo đậu lâu (`Regime_DwellRisk`). | Để tách hẳn nhóm tàu neo đậu dài ngày ra, giúp tàu sắp cập bến **không bị "vạ lây" độ nhiễu hàng trăm giờ** từ tàu đậu ngoài cảng. |
| **2. Chuẩn hóa theo độ khó từng tàu (`E1_Norm_Mondrian`)** | Dự đoán độ bất định riêng `sigma(x)` cho từng tàu và chia nhóm (`Mondrian`) theo từng cụm chặng + chế độ để lấy ngưỡng hiệu chuẩn riêng. | Tàu chạy gần, ổn định → khung hẹp. Tàu đi xa, nhiều biến động → khung rộng hơn. Không cào bằng một độ rộng cho mọi tàu. |
| **3. Trọng số nghịch đảo theo chuyến (`Trip-Inverse Weighting` - `E3`)** | Một chuyến tàu neo lâu ngoài cảng sinh ra rất nhiều dòng AIS liên tiếp. `M7+` gán trọng số nhỏ lại cho các chuyến có quá nhiều dòng lặp (`compute_trip_inverse_weights`). | Tránh việc một vài chuyến tàu neo đậu dài ngày "áp đảo" số lượng mẫu và kéo lệch ngưỡng an toàn của toàn bộ cảng. |
| **4. Khung an toàn bất đối xứng (`Asymmetric` - `E4`)** | Tách mức rủi ro 10% thành 2 phía không đều nhau (`alpha_low`, `alpha_high`), ví dụ `(0.030, 0.070)` hoặc `(0.070, 0.030)`. | Trong nghiệp vụ cảng, thiệt hại khi **tàu đến trễ** (công nhân, cẩu bãi chờ không tải) khác với **tàu đến sớm** (tàu neo chờ ngoài luồng). Bất đối xứng giúp tối ưu chi phí thực tế. |
| **5. Tự thích nghi theo thời gian (`Delayed ACI` - `E5`)** | Tự động điều chỉnh mức `alpha` theo dòng thời gian thực sau khi các chuyến tàu trước đã cập bến xong (có phản hồi trễ). | Chống hiện tượng lệch phân phối dữ liệu theo mùa/tuần, giữ độ phủ tổng thể ổn định hơn. |

---

## 4. Kết quả thực tế trước và sau khi chỉnh sửa (Kaggle Engine v2.1, chuẩn 3 Seeds `[42, 100, 999]` × 3 Folds, 7 mô hình)

So sánh trực tiếp trên nhóm tàu quan trọng nhất cho điều độ cầu bến — **tàu sắp vào trong 24h (`H1_LT_24h`)**, **tầng tác nghiệp 7 ngày (`LE_168h`)** và **tàu chạy thật vào bến trong 7 ngày (`Regime_Active_LE168`)** (nguồn: [`m7_plus_7models_summary_mean_std.csv`](../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_summary_mean_std.csv)):

| Phiên bản & Mô hình | Nhóm đánh giá | Độ phủ (`PICP`, mục tiêu 90%) | Độ rộng khung (`MPIW`) | Chi phí kỳ vọng (`Exp_Berth_Cost_USD`) | Ý nghĩa thực tế |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`E0_M7_Global`** (`CatBoost`) | `H1_LT_24h` (<24h) | 99.84% | **1,014.22 giờ** | 138,415.48 USD | Khung rộng ~42 ngày cho tàu <24h -> vô dụng |
| **`E0_M7_Adaptive`** (`CatBoost`) | `H1_LT_24h` (<24h) | 90.95% | **784.47 giờ** | 107,432.39 USD | Khung vẫn rộng ~33 ngày |
| **`E4_Asym_Norm_0.030_0.070`** (`CatBoost`, **M7+**) | `H1_LT_24h` (<24h) | **95.18%** | **134.17 giờ** | **18,510.62 USD** | Vượt chuẩn 90%, khung co gọn **~5.85 lần**, giảm **82.8%** chi phí |
| **`E3_CQR_Mondrian_TripWt`** (`ST-GNN`, **M7+**) | `H1_LT_24h` (<24h) | **99.72%** | **129.66 giờ** | **17,702.92 USD** | Khung DL hẹp nhất ở cận cảng 24h |
| **`E0_M7_Adaptive`** (`CatBoost`) | `LE_168h` (<=7 ngày) | 93.49% | **924.81 giờ** | 127,123.61 USD | Đệm rộng do chưa chuẩn hóa `sigma(x)` |
| **`E4_Asym_Norm_0.030_0.070`** (`CatBoost`, **M7+**) | `LE_168h` (<=7 ngày) | **93.87%** | **307.42 giờ** | **43,169.02 USD** | Hẹp **66.8%**, giảm **66.0%** chi phí (`9/9` Holm `p < 0.05`) |
| **`E3_CQR_Mondrian_TripWt`** (`PatchTST`, **M7+**) | `LE_168h` (<=7 ngày) | **95.05%** | **303.04 giờ** | **43,030.94 USD** | Kết quả DL CQR tốt nhất tầng `LE_168h` |
| **`E0_M7_Adaptive`** (`CatBoost`) | `Regime_Active_LE168` | 95.00% | **893.14 giờ** | 122,111.35 USD | Bị nhiễu bởi tàu neo đậu |
| **`E3_CQR_Mondrian_TripWt`** (`CatBoost` / `ST-GNN`) | `Regime_Active_LE168` | **94.06% / 93.60%** | **104.87h / 102.94h** | **16,408.62 / 16,290.59 USD** | Co gọn **~8.5 - 8.7 lần** trên tàu đang hành trình thật |
| **`E4_Asym_Norm_0.030_0.070`** (`CatBoost`, **M7+**) | `All` (Toàn tập) | **88.70%** | **494.32 giờ** | **92,115.91 USD** | Giảm **47.9%** `MPIW` và **34.3%** chi phí toàn tập vs `E0_M7_Adaptive` (`948.12h`, `140,311.35 USD`) |

*(Kiểm định Wilcoxon ghép cặp theo `trip_id` kèm hiệu chỉnh Holm-Bonferroni: **197 / 210** tổ hợp `[Mô hình × Biến thể M7+ × Tầng × Chỉ số]` đạt ý nghĩa thống kê toàn bộ `9/9` lượt `Seed × Fold` với `Holm p < 0.05`; chi tiết tại [`m7_plus_7models_wilcoxon_summary.csv`](../05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M7_Plus_Conformal_3Seeds/results/m7_plus_7models_wilcoxon_summary.csv).)*

---

## 5. Trạng thái hiện tại trong đồ án
* **Đã hoàn thành & kiểm chứng 3-Seed cho cả 7 mô hình:** Gồm `DS317_Thuc_Nghiem_M7_Plus_GBDT_3Seeds.ipynb` (3 GBDT + xuất bộ hiệu chuẩn `m7_plus_demo_calibrator_seed42_fold3.joblib`) và `DS317_Thuc_Nghiem_M7_Plus_DL_3Seeds.ipynb` (4 mô hình học sâu Multi-Quantile Pinball Loss: `Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`).
* **Trạng thái tích hợp Web Demo Streamlit:** Đã tích hợp hoàn chỉnh trọng số hiệu chuẩn `m7_plus_demo_calibrator_seed42_fold3.joblib` vào hàm `compute_conformal_bounds()` trong `components/model_inference.py` (thay thế hoàn toàn công thức heuristic cũ; chế độ `operational_mode=True` dùng `M7+ E4_Asym_Norm`, tắt chế độ dùng `E0_M7_Adaptive`).
