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
| **Input (Đầu vào)** | 1. **Dự báo điểm (`y_hat`)**: Thời gian dự kiến tàu cập bến từ các mô hình chính (CatBoost, LightGBM, XGBoost, TFT, ST-GNN trên 39 đặc trưng `M3_G1 + M4_RTMA`).<br>2. **Đặc trưng chuyến đi & thời tiết (`X`)**: Khoảng cách tới cảng, tốc độ, trạng thái AIS, thời tiết RTMA...<br>3. **Tập hiệu chuẩn (`ValCal`)**: Dữ liệu kiểm chứng quá khứ (tách riêng, không rò rỉ dữ liệu).<br>4. **Mức rủi ro mục tiêu (`alpha = 0.10`)**: Mục tiêu bao phủ 90% số tàu. |
| **Output (Đầu ra)** | 1. **`p_dwell`**: Xác suất nhận diện tàu thuộc nhóm **đang chạy thật vào bến (`Active Approach`)** hay **có nguy cơ neo đậu dài ngày (`Dwell Risk`, > 7 ngày)**.<br>2. **Khoảng dự báo an toàn `[Lower, Upper]` (giờ)**: Khung giờ an toàn riêng cho từng tàu.<br>3. **Chỉ số đánh giá**:<br>   - `PICP_pct`: Tỷ lệ tàu đến thực tế rơi đúng vào khung an toàn (mục tiêu ~90%).<br>   - `MPIW_hours`: Độ rộng trung bình của khung (càng hẹp càng hữu ích cho điều độ).<br>   - `Winkler_Score`: Điểm tổng hợp phạt nặng nếu khung quá rộng hoặc tàu rơi ra ngoài.<br>   - `Exp_Berth_Cost_USD`: Chi phí giữ cầu bến & phạt đến sớm/trễ kỳ vọng quy đổi ra USD. |

---

## 3. Đã chỉnh sửa những gì so với `M7` cũ và TẠI SAO?

### Vấn đề chết người của `M7` cũ (`E0_M7_Global`, `E0_M7_Adaptive`)
Trong dữ liệu AIS thực tế:
* **~78.6%** mẫu là tàu chạy vào bến bình thường (`LE_168h`, dưới 7 ngày).
* **~21.4%** mẫu là tàu **neo đậu hoặc chờ bến dài ngày** ngoài cảng (`GT_168h`, trên 7 ngày), có sai số dự báo lên tới hàng trăm giờ.

`M7` cũ **trộn chung cả hai nhóm này** để tính khung an toàn. Hậu quả là một con tàu chỉ còn **dưới 24 giờ nữa cập bến (`H1_LT_24h`)** lại bị gán khung an toàn rộng tới **535 – 696 giờ (~22 – 29 ngày)**! Một khung dự báo rộng tới cả tháng cho con tàu sắp cập bến trong ngày hôm nay là **vô nghĩa trong vận hành** và làm chi phí giữ cầu bến kỳ vọng bị đội lên rất cao.

### 5 chỉnh sửa cốt lõi trong `M7+`

| Chỉnh sửa trong `M7+` | Làm cụ thể thế nào? | Tại sao phải chỉnh sửa? |
| :--- | :--- | :--- |
| **1. Tách chế độ tàu (`Regime Gating` - `p_dwell`)** | Dùng bộ phân loại phụ học hoàn toàn trên tập `df_fit` (không rò rỉ) để gán nhãn: tàu đang chạy vào bến (`Regime_Active`) vs tàu có nguy cơ neo đậu lâu (`Regime_DwellRisk`). | Để tách hẳn nhóm tàu neo đậu dài ngày ra, giúp tàu sắp cập bến **không bị "vạ lây" độ nhiễu hàng trăm giờ** từ tàu đậu ngoài cảng. |
| **2. Chuẩn hóa theo độ khó từng tàu (`E1_Norm_Mondrian`)** | Dự đoán độ bất định riêng `sigma(x)` cho từng tàu và chia nhóm (`Mondrian`) theo từng cụm chặng + chế độ để lấy ngưỡng hiệu chuẩn riêng. | Tàu chạy gần, ổn định → khung hẹp. Tàu đi xa, nhiều biến động → khung rộng hơn. Không cào bằng một độ rộng cho mọi tàu. |
| **3. Trọng số nghịch đảo theo chuyến (`Trip-Inverse Weighting` - `E3`)** | Một chuyến tàu neo lâu ngoài cảng sinh ra rất nhiều dòng AIS liên tiếp. `M7+` gán trọng số nhỏ lại cho các chuyến có quá nhiều dòng lặp (`compute_trip_inverse_weights`). | Tránh việc một vài chuyến tàu neo đậu dài ngày "áp đảo" số lượng mẫu và kéo lệch ngưỡng an toàn của toàn bộ cảng. |
| **4. Khung an toàn bất đối xứng (`Asymmetric` - `E4`)** | Tách mức rủi ro 10% thành 2 phía không đều nhau (`alpha_low`, `alpha_high`), ví dụ `(0.030, 0.070)` hoặc `(0.070, 0.030)`. | Trong nghiệp vụ cảng, thiệt hại khi **tàu đến trễ** (công nhân, cẩu bãi chờ không tải) khác với **tàu đến sớm** (tàu neo chờ ngoài luồng). Bất đối xứng giúp tối ưu chi phí thực tế. |
| **5. Tự thích nghi theo thời gian (`Delayed ACI` - `E5`)** | Tự động điều chỉnh mức `alpha` theo dòng thời gian thực sau khi các chuyến tàu trước đã cập bến xong (có phản hồi trễ). | Chống hiện tượng lệch phân phối dữ liệu theo mùa/tuần, giữ độ phủ tổng thể ổn định hơn. |

---

## 4. Kết quả thực tế trước và sau khi chỉnh sửa (Kaggle, CatBoost, trung bình 3 Folds)

So sánh trực tiếp trên nhóm tàu quan trọng nhất cho điều độ cầu bến — **tàu sắp vào trong 24h (`H1_LT_24h`)** và **tàu chạy thật trong 7 ngày (`Regime_Active_LE168`)**:

| Phiên bản | Nhóm đánh giá | Độ phủ (`PICP`, mục tiêu 90%) | Độ rộng khung (`MPIW`) | Chi phí kỳ vọng (`Exp_Berth_Cost_USD`) | Ý nghĩa thực tế |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`E0_M7_Global`** (Cũ) | `H1_LT_24h` (<24h) | 99.73% | **696.2 giờ** | 126,707 USD | Khung rộng ~29 ngày cho tàu <24h → vô dụng |
| **`E0_M7_Adaptive`** (Cũ) | `H1_LT_24h` (<24h) | 89.99% | **535.6 giờ** | 97,892 USD | Khung vẫn rộng ~22 ngày |
| **`E4_Asym_Norm_0.030_0.070`** (**M7+**) | `H1_LT_24h` (<24h) | **91.78%** | **29.4 giờ** | **5,767 USD** | Đạt vượt mục tiêu 90%, khung co gọn **gấp ~18 lần** |
| **`E0_M7_Adaptive`** (Cũ) | `Regime_Active_LE168` | 89.45% | **638.7 giờ** | 119,332 USD | Bị nhiễu bởi tàu neo đậu |
| **`E3_CQR_Mondrian_TripWt`** (**M7+**) | `Regime_Active_LE168` | **85.90%** | **79.1 giờ** | **19,310 USD** | Giảm độ rộng **~8 lần**, giảm mạnh chi phí kỳ vọng |
| **`E5_Delayed_ACI_g0.005`** (**M7+**) | `All` (Toàn tập) | **82.58%** | **358.7 giờ** | **114,480 USD** | Cân bằng tốt nhất toàn tập (so với `E0`: 669.1h, 160,111 USD) |

*(Ghi chú đánh đổi kỹ thuật: ở chặng xa 3–7 ngày `H3_72_168h`, các biến thể `E1/E3` dùng `Trip-Inverse Weighting` làm độ phủ giảm nhẹ còn `~68% – 70%` so với `81.5%` của `E0`, và `E5_Delayed_ACI` khắc phục phần lớn đánh đổi này lên `79.0%` trên `H3_72_168h`.)*

---

## 5. Trạng thái hiện tại trong đồ án
* **Đã hoàn thành & kiểm chứng:** Toàn bộ thí nghiệm `M7+` đã chạy xong 3 Folds trên Kaggle (`DS317_Thuc_Nghiem_M7_Plus_Conformal_Kaggle.ipynb`).
* **Chưa tích hợp lên Web Streamlit:** Theo kế hoạch chốt kỹ thuật trước rồi mới đưa lên giao diện, hàm `compute_conformal_bounds()` trong `components/model_inference.py` của Web Demo hiện vẫn đang dùng công thức heuristic tạm thời (`0.10 * yp + 2.5 + 0.008 * dist`), chưa nạp bộ trọng số/ngưỡng từ `M7+`.
