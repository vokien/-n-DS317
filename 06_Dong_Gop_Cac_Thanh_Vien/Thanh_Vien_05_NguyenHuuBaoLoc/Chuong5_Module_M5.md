# Chương 5 - Mục Module M5: Chọn lọc đặc trưng và biến đổi mục tiêu

> Bản thảo phần M5 cho Chương 5 (người viết: Nguyễn Hữu Bảo Lộc). Số liệu lấy từ Engine v2: `05_Output_Cac_Notebook/08_Runner_Song_Song_2_M4_M5_M6_M7/results/m5_selection_*_folds.csv`, đối chứng `07_.../results/00_baseline_b0_folds.csv`. Danh sách đặc trưng lấy từ `05_Model/08_.../parameters/m5_selection_*_meta.json`. Mọi bảng được sinh tự động bằng `scripts/m5_tables.py` để tránh chép tay. Trích dẫn ghi theo khóa BibTeX trong `references.bib` (ví dụ `[kraskov2004estimating]`); khi ghép báo cáo sẽ đổi sang số thứ tự IEEE.

## 5.5.1. Mục tiêu và giả thuyết

Module M5 kiểm tra hai can thiệp ở khâu chuẩn bị đầu vào - đầu ra của mô hình, giữ nguyên M1-M4, M6, M7 theo nguyên tắc "cố định 6, thử nghiệm 1":

- **H1 (chọn lọc đặc trưng):** loại bớt các đặc trưng mang ít thông tin về `Target_Hours` theo thông tin tương hỗ (Mutual Information, MI) sẽ không làm giảm độ chính xác, đồng thời làm mô hình gọn hơn.
- **H2 (biến đổi mục tiêu):** `Target_Hours` lệch phải rất mạnh (ở B0, trung vị sai số tuyệt đối theo từng fold chỉ 16.5-21.8 h, trong khi MAE toàn tập 103.5-126.4 h). Huấn luyện trên `log1p(Target_Hours)` sẽ giảm ảnh hưởng của đuôi dài, nhờ đó cải thiện tầng nghiệp vụ cốt lõi `LE_168h` (chiếm 78.61% tập đánh giá).

## 5.5.2. Thiết kế thực nghiệm

**Bảng 5.M5.0.** Năm biến thể M5 so với đối chứng B0 (7 mô hình x 3 fold, tổng cộng 105 lượt chạy).

| Biến thể | Số đặc trưng | Chọn lọc | Mục tiêu khi huấn luyện |
|---|:-:|---|---|
| `B0_all20_raw` (đối chứng) | 20 | Không | `Target_Hours` gốc |
| `S1_mi16_raw` | 16 | Top-16 theo MI | `Target_Hours` gốc |
| `S2_mi12_raw` | 12 | Top-12 theo MI | `Target_Hours` gốc |
| `T1_all20_log1p` | 20 | Không | `log1p(Target_Hours)`, đảo ngược bằng `expm1` |
| `ST1_mi16_log1p` | 16 | Top-16 theo MI | `log1p(Target_Hours)` |
| `ST2_mi12_log1p` | 12 | Top-12 theo MI | `log1p(Target_Hours)` |

**Chọn lọc theo MI.** Với mỗi fold, MI giữa từng đặc trưng và `Target_Hours` được ước lượng bằng `mutual_info_regression` của scikit-learn. Bộ ước lượng này dựa trên k láng giềng gần nhất [kraskov2004estimating], với biến rời rạc thì theo [ross2014mutual]. Các cột rời rạc được khai báo riêng. Ba điểm thiết kế bảo đảm không rò rỉ và giữ đúng ngữ nghĩa đặc trưng:

1. MI chỉ được tính trên **tập Fit của fold đó** (lấy mẫu tối đa 100,000 dòng, `seed = 42`), không dùng InnerVal hay quý đánh giá.
2. Các cặp lượng giác (`cog_sin`, `cog_cos`) và (`heading_sin`, `heading_cos`) được giữ hoặc loại **trọn cặp**. Điểm của một cặp là MI lớn nhất trong hai thành phần, vì một mình sin hoặc cos không biểu diễn đủ một góc.
3. Số đặc trưng k = 16 và k = 12 được **chốt trước**, không dò trên quý đánh giá.

**Biến đổi mục tiêu.** Mô hình học z = log(1 + y). Dự báo được đưa về đơn vị giờ bằng ŷ = max(0, exp(ẑ) - 1), với ẑ được kẹp trong [-20, 10] để tránh tràn số. Không áp dụng hiệu chỉnh độ chệch khi đổi ngược (xem 5.5.5).

**Đánh giá.** Tập đánh giá giữ nguyên phân phối thô (không lọc nhãn). Kết quả được báo cáo trên ba tầng `All`, `LE_168h` (y ≤ 168 h) và `GT_168h` (y > 168 h). Mỗi quý lấy mẫu 2,500 chuyến, giống mọi thí nghiệm khác của Engine v2.

## 5.5.3. Kết quả chọn lọc đặc trưng

Bước chọn lọc cho **cùng một tập đặc trưng ở cả 3 fold** (Bảng 5.M5.1), dù tập Fit lớn dần từ Q1 lên Q1-Q3. Thứ hạng MI vì vậy ổn định theo thời gian, và quyết định chọn lọc không phụ thuộc vào một quý cụ thể.

**Bảng 5.M5.1.** Đặc trưng bị loại bởi bước chọn lọc MI ở từng fold (đọc từ `feature_cols` trong các tệp meta mô hình).

| Biến thể | k | Fold 1 | Fold 2 | Fold 3 |
|---|:-:|---|---|---|
| `S1` / `ST1` | 16 | `status`, `vessel_type`, `Is_Tanker`, `imputation_flag` | giống Fold 1 | giống Fold 1 |
| `S2` / `ST2` | 12 | `cog_sin`, `cog_cos`, `width`, `cargo`, `status`, `vessel_type`, `Is_Tanker`, `imputation_flag` | giống Fold 1 | giống Fold 1 |

Bốn đặc trưng bị loại đầu tiên đều là biến rời rạc ít giá trị:
- `status` rất ít biến thiên sau bộ lọc M1 (đã loại trạng thái 1 và 5); trong mẫu demo 3,000 dòng, 97.7% bản ghi có `status = 0`;
- `Is_Tanker` là biến nhị phân và được suy ra từ `vessel_type`;
- `imputation_flag` chỉ ghi nhận nguồn gốc giá trị thân vỏ.

Ở k = 12, mô hình còn mất thêm hướng đi thực tế (`cog`), bề rộng tàu (đã được phản ánh qua `Area_Proxy`, `Volume_Proxy`) và `cargo`. Các đặc trưng hình học quyết định - vị trí, tốc độ, khoảng cách đến bến, tọa độ bến - luôn được giữ lại.

## 5.5.4. Kết quả dự báo

**Bảng 5.M5.2.** Thay đổi MAE tầng `LE_168h` so với B0 (giờ, trung bình 3 fold; số âm là tốt hơn). Trong ngoặc: số fold có MAE giảm / 3.

| Mô hình | B0 (h) | `S1_mi16_raw` | `S2_mi12_raw` | `T1_all20_log1p` | `ST1_mi16_log1p` | `ST2_mi12_log1p` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| CatBoost | 24.89 | -0.12 (2/3) | -0.04 (2/3) | -3.19 (3/3) | -3.12 (3/3) | -3.09 (3/3) |
| LightGBM | 24.70 | +0.08 (0/3) | +0.06 (1/3) | -2.87 (3/3) | -2.83 (3/3) | -2.96 (3/3) |
| XGBoost | 24.35 | -0.03 (1/3) | -0.02 (2/3) | -2.71 (3/3) | -2.57 (3/3) | -2.52 (3/3) |
| Bi-LSTM | 23.90 | +0.17 (0/3) | +0.20 (2/3) | -0.59 (2/3) | -1.47 (3/3) | -0.87 (2/3) |
| PatchTST | 23.78 | +0.17 (1/3) | -0.41 (2/3) | +0.81 (1/3) | -0.05 (1/3) | +0.54 (1/3) |
| TFT | 24.25 | +0.08 (1/3) | -0.59 (1/3) | -1.79 (3/3) | -2.02 (3/3) | -1.55 (3/3) |
| ST-GNN | 24.94 | -0.99 (3/3) | -0.36 (2/3) | -2.94 (3/3) | -2.67 (3/3) | -2.11 (3/3) |

**Bảng 5.M5.3.** Đánh đổi giữa hai tầng khi dùng `log1p` (trung bình 3 fold). Đơn vị giờ trừ khi ghi %.

| Mô hình | Biến thể | MAE All | RMSE All | R² All | MBE All | Dự báo sớm % | Within ±3h % | MAE ≤168h | MBE ≤168h | MAE >168h |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| CatBoost | `B0_all20_raw` | 113.75 | 272.75 | 0.020 | -92.67 | 49.81 | 11.54 | 24.89 | -1.19 | 439.99 |
| CatBoost | `T1_all20_log1p` | 113.44 | 276.99 | -0.010 | -100.52 | 55.13 | 20.91 | 21.70 | -7.28 | 450.00 |
| CatBoost | `ST2_mi12_log1p` | 113.37 | 276.97 | -0.009 | -100.19 | 55.04 | 20.87 | 21.81 | -7.11 | 449.19 |
| LightGBM | `B0_all20_raw` | 113.94 | 273.79 | 0.014 | -93.53 | 48.88 | 12.07 | 24.70 | -1.92 | 441.32 |
| LightGBM | `T1_all20_log1p` | 113.80 | 277.68 | -0.015 | -100.91 | 54.96 | 21.02 | 21.83 | -7.31 | 451.23 |
| LightGBM | `ST2_mi12_log1p` | 113.62 | 277.63 | -0.014 | -100.92 | 55.06 | 21.07 | 21.74 | -7.35 | 450.65 |
| XGBoost | `B0_all20_raw` | 113.24 | 273.14 | 0.018 | -93.18 | 50.49 | 14.68 | 24.35 | -2.08 | 439.32 |
| XGBoost | `T1_all20_log1p` | 113.03 | 276.68 | -0.007 | -100.13 | 55.74 | 22.00 | 21.64 | -7.28 | 448.25 |
| XGBoost | `ST2_mi12_log1p` | 113.00 | 276.39 | -0.005 | -99.17 | 55.72 | 22.04 | 21.83 | -6.93 | 447.40 |
| ST-GNN | `B0_all20_raw` | 113.57 | 272.16 | 0.026 | -93.03 | 51.71 | 12.74 | 24.94 | -1.96 | 438.64 |
| ST-GNN | `T1_all20_log1p` | 112.42 | 273.67 | 0.015 | -99.09 | 58.94 | 22.38 | 22.01 | -8.33 | 444.12 |
| ST-GNN | `ST2_mi12_log1p` | 113.89 | 275.77 | -0.003 | -98.28 | 57.65 | 21.12 | 22.84 | -6.76 | 448.42 |
| TFT | `B0_all20_raw` | 114.47 | 274.60 | 0.009 | -97.23 | 54.87 | 13.97 | 24.25 | -4.63 | 445.13 |
| TFT | `T1_all20_log1p` | 115.55 | 279.69 | -0.029 | -103.62 | 59.18 | 22.08 | 22.45 | -8.79 | 456.97 |
| TFT | `ST2_mi12_log1p` | 116.20 | 281.23 | -0.041 | -103.89 | 61.32 | 22.26 | 22.70 | -8.88 | 459.42 |

## 5.5.5. Thảo luận

**(a) Chọn lọc MI không cải thiện độ chính xác, nhưng cho phép rút gọn mô hình.** Ở hai biến thể giữ nhãn gốc (`S1`, `S2`), mức thay đổi MAE tầng `LE_168h` hầu hết nhỏ hơn 1 h và đổi dấu giữa các fold (Bảng 5.M5.2). Ngoại lệ duy nhất ổn định là `ST-GNN S1` (-0.99 h, 3/3 fold). Như vậy dữ liệu **không ủng hộ** giả thuyết H1 theo hướng "chọn lọc làm mô hình tốt hơn", nhưng ủng hộ hướng "loại bớt mà không mất độ chính xác": với ba mô hình GBDT, `S2` bỏ 8/20 đặc trưng (40%) mà MAE tầng `LE_168h` chỉ đổi trong khoảng ±0.25 h. Lợi ích thực tế của `S2` là mô hình gọn hơn, ít phụ thuộc vào các trường AIS hay thiếu (`width`, `cargo`), và dễ giải thích hơn.

**(b) `log1p` cải thiện tầng `LE_168h` một cách ổn định trên 5/7 mô hình.** Cả ba biến thể có `log1p` đều giảm MAE tầng `LE_168h` ở **cả 3 fold** đối với CatBoost, LightGBM, XGBoost, TFT và ST-GNN. Mức giảm từ -1.55 h đến -3.19 h, tương đương 6-13%. Các kết quả tốt nhất:
- `T1_all20_log1p` + XGBoost: **21.64 h** (-2.71 h, -11.1% so với B0);
- `T1_all20_log1p` + CatBoost: **21.70 h** (-3.19 h, -12.8%; bản rút gọn `ST2_mi12_log1p` đạt **21.81 h**, -3.09 h, -12.4%);
- `ST2_mi12_log1p` + LightGBM: **21.74 h** (-2.96 h, -12.0%).

Tỉ lệ dự báo nằm trong ±3 h (`Within_3h`) gần như tăng gấp đôi ở GBDT (từ 11.5-14.7% lên 20.9-22.0%). Với Bi-LSTM và PatchTST, tác động không nhất quán giữa các fold nên không thể kết luận. Giả thuyết H2 được ủng hộ cho nhóm GBDT, TFT và ST-GNN.

**(c) Cái giá phải trả nằm ở đuôi dài và ở độ chệch.** Bảng 5.M5.3 cho thấy cùng một thay đổi kéo theo các tác động sau:
- MBE toàn tập giảm thêm khoảng 5-8 h (ví dụ CatBoost từ -92.67 h xuống -100.52 h ở `T1` và -100.19 h ở `ST2`); MBE tầng `LE_168h` chuyển từ khoảng -1 đến -2 h sang khoảng -7 h;
- tỉ lệ dự báo sớm tăng 4-7 điểm phần trăm;
- MAE tầng `GT_168h` tăng 5-14 h; RMSE toàn tập tăng 1.5-6.6 h; R² toàn tập về xấp xỉ 0 (từ -0.041 đến 0.015).

Cơ chế giải thích như sau. Tối ưu MSE trên không gian log là ước lượng E[log(1 + Y) | X], nên dự báo đổi ngược exp(E[log(1 + Y) | X]) - 1 gần với một **trung bình nhân có điều kiện**. Theo bất đẳng thức Jensen cho hàm lồi exp, **E[exp(Z)] ≥ exp(E[Z])**, nên giá trị này **không lớn hơn** kỳ vọng E[Y | X]. Do đó mô hình có xu hướng dự báo thấp, và lệch càng nhiều khi phương sai có điều kiện càng lớn, tức là đúng ở các hành trình dài, chờ neo của tầng `GT_168h`. Ngược lại, với phần lớn dữ liệu tầng `LE_168h`, dự báo kiểu "trung bình nhân" nằm gần trung vị hơn trung bình cộng, mà trung vị chính là nghiệm tối ưu của MAE. Điều này giải thích vì sao MAE tầng `LE_168h` giảm trong khi RMSE và MBE toàn tập xấu đi.

> *Ghi chú hiệu đính:* Bất đẳng thức Jensen tại Mục M5 trong `Tong_Hop_Ket_Qua_Thuc_Nghiem_Ablation_7_Module.md` đã được sửa lại đúng chiều $\exp(\mathbb{E}[\hat{z}]) - 1 \le \mathbb{E}[\exp(\hat{z})] - 1$.

Có thể giảm độ chệch khi đổi ngược bằng ước lượng "smearing" [duan1983smearing]: nhân dự báo với trung bình của exp(phần dư) trên tập hiệu chỉnh. Tuy nhiên cách này đẩy toàn bộ dự báo lên, nên có thể làm mất một phần lợi ích ở tầng `LE_168h`. Thí nghiệm hiện tại **chưa** kiểm tra phương án này.

**(d) Tương tác với M6 (hàm mất mát bất đối xứng).** `log1p` làm tăng tỉ lệ dự báo sớm, tức là đi ngược mục tiêu nghiệp vụ của M6 (giảm dự báo sớm). Vì vậy không nên ghép thẳng M5 `log1p` với loss bất đối xứng dạng bình phương mà không đánh giá lại. Nếu cần kết hợp, hướng hợp lý về lý thuyết là huấn luyện **loss phân vị (pinball)** trên không gian log. Phân vị bất biến qua phép biến đổi đơn điệu tăng: phân vị τ của log(1 + Y) đổi ngược bằng `expm1` cho đúng phân vị τ của Y [koenker1978regression]. Nhờ vậy, mức bất đối xứng chọn theo chi phí nghiệp vụ được bảo toàn và không bị độ chệch Jensen.

## 5.5.6. Kết luận và khuyến nghị

1. **Cho điều phối cầu bến trong 7 ngày (tầng `LE_168h`):** dùng `log1p` với GBDT, cụ thể `T1_all20_log1p` (`XGBoost`, `CatBoost`) hoặc `ST2_mi12_log1p` (`LightGBM`, `CatBoost`). MAE giảm còn 21.6-21.8 h, ổn định ở cả 3 fold. Nên chọn `ST2` khi muốn mô hình gọn (12 đặc trưng).
2. **Cho dự báo toàn cục có cả hành trình dài (`GT_168h`):** giữ nhãn gốc. `log1p` làm tăng độ chệch âm và sai số đuôi.
3. **Chọn lọc MI:** dùng như công cụ rút gọn (`S2` bỏ 40% đặc trưng mà không mất độ chính xác ở GBDT), không phải công cụ tăng độ chính xác.

**Hạn chế.**
- MI là tiêu chí đơn biến, không xét tương tác và dư thừa giữa các đặc trưng; k được chốt trước, không tối ưu.
- Chưa thử hiệu chỉnh độ chệch khi đổi ngược (smearing) hay loss phân vị trên không gian log.
- Các so sánh ở trên là chênh lệch trung bình và mức nhất quán qua 3 fold. Kiểm định ý nghĩa thống kê chính thức (Wilcoxon, Diebold-Mariano [diebold1995comparing]) do phần kiểm định chung của Chương 5 đảm nhiệm.
- Mỗi quý chỉ lấy mẫu 2,500 chuyến.
