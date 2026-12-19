# Chương 2. Cơ sở lý thuyết và công trình liên quan

> Người biên soạn: Nguyễn Hữu Bảo Lộc (TV05) cho các mục 2.1, 2.2, 2.5, 2.6; mục 2.3 và 2.4 ghép từ bản thảo `Chuong_02_Co_So_Toan_Hoc_M6_M7.md` của Lê Sỹ Liêm (TV06), đã biên tập lại thuật ngữ và đồng bộ số liệu Engine v2.1 (3 seeds). Trích dẫn ghi theo khóa BibTeX trong `references.bib`; khi ghép báo cáo, công cụ ghép tự đổi sang số thứ tự IEEE.

Chương này trình bày các khái niệm nền tảng của bài toán dự báo thời điểm tàu cập bến, cơ sở đo lường chất lượng dữ liệu (DAMA-DMBOK, AccTEMPO, PSI/JSD), nguyên lý của bảy thuật toán được đánh giá, cơ sở toán học của các module M6, M7, M7+ và bộ kiểm định thống kê. Phần cuối khảo sát sáu công trình liên quan và chỉ ra điểm khác biệt của đề tài.

## 2.1. Khái niệm nền tảng

### 2.1.1. Dữ liệu AIS, ETA và ATA

Hệ thống nhận dạng tự động (AIS) là thiết bị phát sóng bắt buộc trên tàu thương mại theo quy định của IMO [imo2015ais]. Mỗi bản tin AIS chứa nhóm thông tin động (vị trí, tốc độ trên mặt đất `sog`, hướng đi `cog`, hướng mũi tàu `heading`, trạng thái hành hải `status`), nhóm thông tin tĩnh (số nhận dạng `mmsi`, loại tàu, kích thước, mớn nước) và nhóm thông tin hành trình do thủy thủ đoàn tự nhập, trong đó có thời điểm dự kiến đến (ETA). Đề tài sử dụng dữ liệu AIS công khai của NOAA MarineCadastre năm 2025 [noaa2025ais] và dữ liệu phân tích khí tượng bề mặt NOAA RTMA [depondeca2011real], [noaa2026rtma].

- **ETA (Estimated Time of Arrival):** thời điểm dự kiến đến do tàu tự khai báo. Trường này cập nhật thủ công, thường trễ và không phản ánh ùn tắc luồng hay thời tiết.
- **ATA (Actual Time of Arrival):** thời điểm cập bến thực tế. Dữ liệu AIS công khai không có nhật ký cầu bến, nên đề tài suy ATA trực tiếp từ quỹ đạo AIS: bản tin đầu tiên tàu ở trạng thái buộc dây (`status = 5`) với tốc độ gần bằng không trong vùng bến đích (chi tiết ở Chương 3).
- **Thời gian còn lại đến bến (`Target_Hours`):** với bản tin thứ $i$ ghi nhận tại thời điểm $t_{\text{obs}}^{(i)}$ của chuyến có thời điểm cập bến $t_{\text{ATA}}^{(i)}$:

$$y_i = \frac{t_{\text{ATA}}^{(i)} - t_{\text{obs}}^{(i)}}{3600}$$

Mỗi bản tin là một mẫu, nên dự báo được cập nhật liên tục khi tàu tiến gần bến. Đây là cách đặt bài toán "thời gian còn lại theo từng bản tin" của El Mekkaoui và cs. [elmekkaoui2023deep] và Chu và cs. [chu2025vessel].

### 2.1.2. Năm khoảng chân trời dự báo

Giá trị của một dự báo phụ thuộc vào thời điểm cảng dùng nó để ra quyết định. Đề tài chia `Target_Hours` thành năm khoảng rời, đóng ở biên phải, gắn với các quyết định vận hành:

**Bảng 2.1.** Năm khoảng chân trời dự báo và quyết định vận hành tương ứng.

| Mã | Khoảng (giờ) | Quyết định vận hành chính |
|---|---|---|
| H1 | [0, 24] | Điều động hoa tiêu, tàu lai, phân ca công nhân bốc xếp |
| H2a | (24, 48] | Chốt lịch phân bổ cầu bến |
| H2b | (48, 72] | Giải phóng bãi, điều chuyển sà lan nội địa |
| H3 | (72, 168] | Hoạch định cửa sổ cầu bến 7 ngày, điều chỉnh tốc độ hành trình |
| H4 | > 168 | Theo dõi lưu lượng đội tàu trung và dài hạn |

Hai tầng tổng hợp được dùng xuyên suốt báo cáo là `LE_168h` (H1 đến H3, cửa sổ điều độ 7 ngày) và `All` (toàn bộ tập đánh giá, kể cả H4).

### 2.1.3. Quy ước dấu sai số

Gọi $\hat{y}_i = f(\mathbf{x}_i)$ là giá trị dự báo. Sai số có dấu được định nghĩa là $e_i = \hat{y}_i - y_i$.

- **Dự báo sớm ($e_i < 0$):** mô hình báo tàu đến sớm hơn thực tế. Cảng đã huy động cầu bến, cẩu bờ, hoa tiêu và tổ công nhân nhưng tàu chưa tới, gây lãng phí nhân công theo đơn giá ILWU [ilwu2022contract] và làm kẹt lịch bến.
- **Dự báo trễ ($e_i > 0$):** tàu tới sớm hơn dự báo và phải neo chờ. Chi phí phát sinh chủ yếu do hãng tàu gánh (phí lưu tàu, nhiên liệu).

Vì hai loại sai số có chi phí khác nhau, đề tài đo riêng tỉ lệ dự báo sớm (`Underprediction_pct`) và dùng hàm chi phí bất đối xứng (mục 2.4.1) bên cạnh các độ đo đối xứng như MAE.

## 2.2. Cơ sở đo lường chất lượng dữ liệu

### 2.2.1. Sáu chiều chất lượng theo DAMA-DMBOK

Đề tài đo chất lượng dữ liệu theo khung DAMA-DMBOK [dama2017dmbok], tham chiếu ISO 8000 [iso2022data]. Mỗi chiều được định nghĩa thành một tỉ lệ phần trăm có thể tính lại trên toàn bộ dữ liệu:

**Bảng 2.2.** Sáu chiều chất lượng dữ liệu và cách đo trong đề tài.

| Chiều | Định nghĩa | Cách đo trên dữ liệu AIS |
|---|---|---|
| Đầy đủ (Completeness) | Mức độ có mặt của giá trị bắt buộc | Tỉ lệ bản ghi và tỉ lệ ô không khuyết trên các trường bắt buộc |
| Nhất quán (Consistency) | Dữ liệu không mâu thuẫn với chính nó và với trạng thái nghiệp vụ | Tỉ lệ bản ghi có trạng thái hành hải khớp với chuyển động (loại tàu neo, buộc bến, `sog < 1.0` kn khỏi tập huấn luyện) |
| Chính xác (Accuracy) | Giá trị phản ánh đúng thực tế | Tỉ lệ bản ghi có vận tốc suy ra từ quãng đường và thời gian còn lại $v_{\text{implied}} \ge 1.62$ kn |
| Kịp thời (Timeliness) | Dữ liệu có sẵn đúng thời điểm sử dụng | Tỉ lệ bản ghi trong năm 2025 và trong cửa sổ `<= 168h` |
| Hợp lệ (Validity) | Giá trị nằm trong miền cho phép | Tỉ lệ bản ghi thỏa các luật vật lý (dải tọa độ, tốc độ, kích thước, mớn nước) |
| Duy nhất (Uniqueness) | Không có bản ghi trùng | Tỉ lệ cặp (`mmsi`, `base_date_time`) không trùng |

Kết quả đo trên `RAW_18` (208,622,888 bản ghi) và `PREP_27` (96,998,859 bản ghi) được trình bày ở Chương 3; ví dụ chiều Nhất quán tăng từ 51.14% lên 99.99% và chiều Hợp lệ tăng từ 49.66% lên 97.39%.

### 2.2.2. Chỉ số AccTEMPO

Sáu chiều DAMA đo chất lượng dữ liệu một cách độc lập với bài toán. Để biết dữ liệu có "đủ tốt cho mục đích dự báo" hay không, đề tài dùng chỉ số chẩn đoán định hướng tác vụ AccTEMPO. Biến đích được rời rạc hóa thành bốn lớp thời gian còn lại (`< 24h`, `24-72h`, `72-168h`, `> 168h`); bốn mô hình phân loại (hồi quy logistic, cây quyết định, rừng ngẫu nhiên, LightGBM) được huấn luyện tại bốn pha của chuyến đi (25%, 50%, 75%, 90% hành trình), trên bốn phiên bản dữ liệu, với ba seed.

Tại mỗi cấu hình, AccTEMPO tính hai điểm thành phần:

- **Điểm hiệu năng $S_{\text{perf}}$:** trung bình nhân của Macro-F1, Balanced Accuracy, $(\text{MCC}+1)/2$ và $(\kappa+1)/2$.
- **Điểm lành mạnh $S_{\text{san}}$:** trung bình nhân của sáu thành phần: $s_{\text{nan}}$ (xác suất dự báo hợp lệ), $s_{\text{maj}}$ (không dồn vào một lớp), $s_{\text{ent}}$ (độ bất định vừa phải), $s_{\text{drift}} = 1 - \text{JSD}(\bar{p}, p_{\text{ref}})/\ln 2$ (phân phối dự báo không trôi), $s_{\text{eff}}$ (tỉ lệ đầu vào không khuyết) và $s_{\text{leak}} = 1 - \text{AUC}_{\text{probe}}$, trong đó $\text{AUC}_{\text{probe}}$ là AUC của một mô hình chỉ học từ mặt nạ khuyết thiếu (nếu riêng việc khuyết đã đoán được nhãn thì dữ liệu có dấu hiệu rò rỉ).

Điểm tổng hợp từng cấu hình là $M_3 = S_{\text{perf}}^{0.6} \cdot S_{\text{san}}^{0.4}$; $M_2$ là trung bình $M_3$ qua bốn mô hình; $M_1$ là tổng có trọng số của $M_2$ qua bốn pha (trọng số 0.4, 0.3, 0.2, 0.1, ưu tiên pha sớm). Ngưỡng $S_{\text{san}} \ge 0.75$ và $S_{\text{perf}} \ge 0.70$ chia mặt phẳng chẩn đoán thành bốn vùng: đạt mục đích, nghi rò rỉ (hiệu năng cao nhưng lành mạnh thấp), chất lượng thấp, và lành mạnh nhưng hiệu năng thấp.

Cách đo này cho phép phát hiện "lạc quan ảo" mà MAE đơn thuần bỏ sót: trong đề tài, phiên bản đối chứng có rò rỉ (`V3_Leak_Control`) đạt $S_{\text{perf}} = 0.989$ nhưng chỉ có $S_{\text{san}} = 0.392$, trong khi `PREP_27` đạt $M_1 = 0.814$ với $S_{\text{san}} = 0.770$ (Chương 3).

### 2.2.3. Giám sát trôi phân phối: PSI và JSD

Để kiểm tra phân phối dữ liệu đánh giá (Q4) có lệch khỏi dữ liệu huấn luyện (Q1-Q3) hay không, đề tài dùng chỉ số ổn định quần thể (PSI) [yurdakul2020psi] và khoảng cách Jensen-Shannon (JSD). Với $B$ khoảng chia theo phân vị của phân phối tham chiếu, tỉ lệ tham chiếu $p_b$ và tỉ lệ hiện tại $q_b$:

$$\text{PSI} = \sum_{b=1}^{B} (q_b - p_b) \ln \frac{q_b}{p_b}, \qquad \text{JSD}(p, q) = \tfrac{1}{2}\text{KL}(p \,\|\, m) + \tfrac{1}{2}\text{KL}(q \,\|\, m), \; m = \tfrac{1}{2}(p + q)$$

Quy ước ngưỡng: PSI < 0.10 là ổn định, 0.10 đến 0.25 cần theo dõi, > 0.25 là trôi đáng kể và cần xem xét huấn luyện lại [yurdakul2020psi]. Cơ chế phản ứng khi phát hiện trôi (huấn luyện lại, thích nghi) dựa trên tổng quan về trôi khái niệm của Gama và cs. [gama2014survey].

## 2.3. Các phương pháp học máy được đánh giá

Đề tài đánh giá bảy thuật toán thuộc hai trường phái, cùng một baseline tuyến tính. Bảng 2.3 tóm tắt nguyên lý, ưu và nhược điểm, độ phức tạp huấn luyện của từng phương pháp.

**Bảng 2.3.** Tóm tắt các phương pháp được đánh giá ($n$: số mẫu, $d$: số đặc trưng, $T$: số cây, $L$: độ dài chuỗi, $h$: số chiều ẩn).

| Phương pháp | Nguyên lý | Ưu điểm | Nhược điểm | Độ phức tạp huấn luyện |
|---|---|---|---|---|
| Ridge [hoerl1970ridge] | Hồi quy tuyến tính có phạt chuẩn L2 | Nhanh, dễ giải thích, làm mốc tham chiếu | Không học được quan hệ phi tuyến | $O(nd^2 + d^3)$ |
| LightGBM [ke2017lightgbm] | Tăng cường độ dốc trên cây, tách theo histogram, mọc cây theo lá | Rất nhanh trên dữ liệu lớn, xử lý giá trị khuyết | Dễ quá khớp nếu cây sâu | Xấp xỉ $O(T \cdot n d)$ |
| XGBoost [chen2016xgboost] | Tăng cường độ dốc có chính quy hóa, dùng đạo hàm bậc 1 và bậc 2 | Ổn định, hỗ trợ hàm mất mát tùy biến | Nhiều siêu tham số | Xấp xỉ $O(T \cdot n d)$ |
| CatBoost [prokhorenkova2018catboost] | Tăng cường độ dốc với cây đối xứng và thống kê mục tiêu có thứ tự | Xử lý tốt biến phân loại, ít quá khớp | Huấn luyện chậm hơn LightGBM | Xấp xỉ $O(T \cdot n d)$ |
| Bi-LSTM [hochreiter1997long], [schuster1997bidirectional] | Mạng hồi quy có cổng nhớ, đọc chuỗi hai chiều | Nắm được phụ thuộc dài trong quỹ đạo | Khó song song hóa, nhạy siêu tham số | $O(n L h^2)$ |
| PatchTST [nie2023time] | Transformer trên các đoạn (patch) của chuỗi, xử lý từng kênh độc lập | Hiệu quả với chuỗi dài, giảm chi phí chú ý | Cần nhiều dữ liệu | $O(n (L/P)^2 h)$ với $P$ là độ dài đoạn |
| TFT [lim2021temporal] | Transformer có mạng chọn biến và cơ chế cổng, hỗ trợ đầu ra phân vị | Diễn giải được tầm quan trọng biến, dự báo đa chân trời | Kiến trúc phức tạp, huấn luyện lâu | $O(n L^2 h)$ |
| ST-GNN [kipf2017semi], [yu2018spatio] | Mạng nơ-ron đồ thị kết hợp tích chập không gian và thời gian | Mô hình hóa quan hệ không gian giữa tàu và bến | Phụ thuộc cách dựng đồ thị | $O(n (\lvert E \rvert h + L h^2))$ |

Nhóm GBDT dùng trực tiếp véc-tơ đặc trưng của từng bản tin; nhóm học sâu dùng cửa sổ các bản tin liên tiếp của cùng chuyến. Cả bảy mô hình được huấn luyện trên cùng giao thức chia dữ liệu và cùng tập đặc trưng của từng cấu hình, nên khác biệt hiệu năng phản ánh khả năng của thuật toán. Giải thích mô hình dùng giá trị SHAP [lundberg2017unified].

Hai kỹ thuật mục tiêu được dùng kèm các thuật toán trên:

- **Biến đổi $\log(1 + y)$ (Module M5):** nén đuôi phải rất dài của `Target_Hours`, giúp mô hình chú trọng vùng cận bến. Khi đổi ngược về giờ, kỳ vọng bị lệch xuống; đề tài kiểm tra hệ số hiệu chỉnh smearing của Duan [duan1983smearing].
- **Hồi quy phân vị trên thang log (`quantile_log`):** huấn luyện với hàm mất mát pinball tại phân vị 0.5 trên $\log(1 + y)$ [koenker1978regression]. Vì phép biến đổi đơn điệu bảo toàn phân vị, đổi ngược bằng $e^{\hat{z}} - 1$ cho đúng trung vị theo giờ mà không cần hiệu chỉnh smearing. Đây là cấu hình được chọn cho Web Demo (Chương 6).

## 2.4. Cơ sở toán học của các module M6, M7, M7+ và kiểm định thống kê

### 2.4.1. Hàm mất mát bất đối xứng (Module M6)

Các hàm mất mát MSE và MAE phạt như nhau hai chiều sai số. Để mô hình ưu tiên tránh dự báo sớm, đề tài dùng hàm mất mát bình phương có trọng số theo dấu sai số, có cùng dạng với hồi quy expectile [newey1987asymmetric]:

$$\mathcal{L}_{\text{asym}}(y_i, \hat{y}_i) = w(e_i) \cdot e_i^2, \qquad w(e_i) = \begin{cases} w_{\text{early}} = 1 + \alpha, & e_i < 0 \\ 1, & e_i \ge 0 \end{cases}$$

với $\alpha \ge 0$ là mức phạt bổ sung cho dự báo sớm. Lưới thực nghiệm M6 dùng $\alpha \in \{0.0, 0.5, 1.0, 1.5, 2.0, 2.5\}$; tại $\alpha = 2.5$, $w_{\text{early}} = 3.5$.

Với các mô hình GBDT, đạo hàm bậc 1 (gradient) và bậc 2 (hessian) theo $\hat{y}_i$ là:

$$g_i = 2\,w(e_i)\,e_i, \qquad h_i = 2\,w(e_i)$$

Vì $h_i$ luôn dương, hàm mất mát lồi và có một cực tiểu duy nhất, nên quá trình tăng cường độ dốc hội tụ ổn định.

**Độ đo đánh giá `AsymCost_w2_5`** dùng cùng dạng hàm trên nhưng với trọng số cố định $w = 2.5$ cho dự báo sớm và $1.0$ cho dự báo trễ. Trọng số đánh giá này cố định cho mọi mô hình để so sánh công bằng, và tách biệt với $w_{\text{early}}$ dùng khi huấn luyện.

### 2.4.2. Khoảng dự báo 90% bằng dự báo phù hợp (Module M7)

Ngoài một con số dự báo, điều độ viên cần một khoảng $[L_i, U_i]$ chứa thời điểm cập bến thực tế với xác suất mục tiêu $1 - \alpha = 90\%$. Dự báo phù hợp (conformal prediction) [vovk2005algorithmic] cho bảo đảm này mà không giả định phân phối sai số.

**Phiên bản toàn cục.** Trên tập hiệu chuẩn `Val_Cal` ($n_{\text{cal}}$ mẫu, tách theo chuyến và không dùng khi huấn luyện), tính điểm phù hợp $s_j = |y_j - \hat{y}_j|$ và lấy phân vị $\hat{q}_{1-\alpha}$ của chúng:

$$\hat{C}(\mathbf{x}_i) = \left[\hat{y}_i - \hat{q}_{1-\alpha}, \; \hat{y}_i + \hat{q}_{1-\alpha}\right]$$

Nhược điểm là mọi tàu, dù còn 10 hải lý hay 300 hải lý, đều nhận cùng một độ rộng.

**Phiên bản thích nghi theo cụm (`E0_M7_Adaptive`).** Tàu được chia vào 8 cụm theo 4 chặng khoảng cách đến bến (`<= 25`, `25-75`, `75-250`, `> 250` hải lý) và loại tàu (hàng hoặc dầu). Mỗi cụm $k$ có phân vị riêng $\hat{q}^{(k)}_{1-\alpha}$, cho bảo đảm bao phủ có điều kiện theo cụm (Mondrian conformal):

$$1 - \alpha \le \mathbb{P}\left(y_i \in \hat{C}(\mathbf{x}_i) \mid c(\mathbf{x}_i) = k\right) \le 1 - \alpha + \frac{1}{n_k + 1}$$

Chất lượng khoảng được đo bằng tỉ lệ bao phủ thực tế PICP, độ rộng trung bình MPIW, điểm Winkler (phạt độ rộng và phạt thêm khi giá trị thật rơi ra ngoài) và chi phí giữ bến kỳ vọng `Exp_Berth_Cost_USD`:

$$\text{PICP} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{I}\left(y_i \in [L_i, U_i]\right), \qquad \text{MPIW} = \frac{1}{N} \sum_{i=1}^{N} (U_i - L_i)$$

### 2.4.3. Cải tiến M7+

Trên dữ liệu thực, khoảng 21% bản ghi thuộc tàu neo chờ dài ngày (`> 168h`) có sai số hàng trăm giờ. M7 trộn chung chế độ này với tàu đang chạy vào bến, nên tàu chỉ còn dưới 24 giờ vẫn nhận khoảng rộng khoảng 784 giờ. M7+ bổ sung năm cải tiến:

1. **Tách chế độ (regime gating):** một bộ phân loại phụ học trên tập `Fit` ước lượng xác suất tàu thuộc chế độ neo chờ dài ngày, để hiệu chuẩn riêng hai chế độ.
2. **Chuẩn hóa theo độ khó (`E1_Norm_Mondrian`):** điểm phù hợp chia cho độ bất định ước lượng $\hat{\sigma}(\mathbf{x})$ của từng mẫu, nên tàu ổn định nhận khoảng hẹp và tàu biến động nhận khoảng rộng.
3. **Trọng số nghịch theo chuyến (`E3`):** giảm trọng số các chuyến có quá nhiều bản tin lặp, tránh để vài chuyến neo lâu chi phối phân vị.
4. **Khoảng bất đối xứng (`E4`):** chia mức rủi ro 10% thành hai phía không đều $(\alpha_{\text{low}}, \alpha_{\text{high}}) = (0.030, 0.070)$, phản ánh chi phí khác nhau của tàu đến sớm và đến muộn:

$$\hat{C}(\mathbf{x}_i) = \left[\hat{y}_i - \hat{\sigma}(\mathbf{x}_i)\,\hat{q}^{\text{low}}_{1-\alpha_{\text{low}}}, \; \hat{y}_i + \hat{\sigma}(\mathbf{x}_i)\,\hat{q}^{\text{high}}_{1-\alpha_{\text{high}}}\right]$$

5. **Tự thích nghi theo thời gian (`E5`, delayed ACI):** điều chỉnh mức $\alpha$ theo phản hồi trễ sau khi các chuyến trước đã cập bến [gibbs2021adaptive].

Biến thể dựa trên hồi quy phân vị (CQR) [romano2019conformalized] cũng được đánh giá cho nhóm học sâu dùng hàm mất mát pinball đa phân vị.

### 2.4.4. Kiểm định thống kê

Để khẳng định mô hình $C$ tốt hơn mô hình $B$ không do ngẫu nhiên, tại mỗi bản ghi tính hiệu mất mát $d_i = \ell(y_i, \hat{y}^{(C)}_i) - \ell(y_i, \hat{y}^{(B)}_i)$, với $\ell$ là sai số tuyệt đối, `AsymCost_w2_5` hoặc độ rộng khoảng; $d_i < 0$ nghĩa là $C$ tốt hơn.

- **Wilcoxon dấu hạng** [wilcoxon1945individual]: kiểm định phi tham số trên $d_i$, không giả định phân phối chuẩn. Bỏ các cặp bằng nhau, xếp hạng $|d_i|$, so sánh tổng hạng dương $W^+$ và âm $W^-$. Khi so nhiều cặp cùng lúc, giá trị $p$ được hiệu chỉnh Holm-Bonferroni.
- **Diebold-Mariano** [diebold1995comparing]: kiểm định chênh lệch độ chính xác dự báo, dùng phương sai Newey-West HAC để tính đến tự tương quan giữa các bản tin liên tiếp của cùng chuyến, kèm hiệu chỉnh mẫu hữu hạn của Harvey, Leybourne và Newbold.
- **Bootstrap ghép cặp** [efron1993introduction]: tái lấy mẫu có hoàn lại $B = 2{,}000$ lần để ước lượng phân phối của $\bar{d}$ mà không cần giả định lý thuyết.

Một cải thiện chỉ được công nhận khi đạt ý nghĩa thống kê nhất quán trên cả ba fold và ba seed.

## 2.5. Công trình liên quan

### 2.5.1. Phạm vi và phương pháp khảo sát

Nhóm khảo sát sáu công trình về dự báo thời điểm tàu đến cảng, xuất bản từ 2015 đến 2025: Pani và cs. [pani2015prediction], El Mekkaoui và cs. [elmekkaoui2023deep], Kolley và cs. [kolley2023robust], Abdi và Amrit [abdi2024enhancing], Guan và cs. [guan2024research], Chu và cs. [chu2025vessel]. Các công trình được chọn vì cùng giải quyết bài toán thay thế hoặc bổ sung cho ETA tự khai báo bằng dữ liệu AIS hay dữ liệu cảng, và đại diện cho bốn hướng tiếp cận: phân loại sớm hoặc trễ, hồi quy học máy dạng bảng, học sâu chuỗi thời gian, và mô hình vật lý kết hợp phân cụm.

Để so sánh có hệ thống, nhóm xây dựng bộ 20 khía cạnh (K1-K20) riêng cho bài toán ETA/ATA, chia thành ba nhóm:

- **(A) Bài toán và dữ liệu:** cập nhật động, sai số theo khoảng chân trời, phủ khoảng 24-72 giờ, chia theo thời gian, nhãn ATA suy từ AIS, dữ liệu thực lọc nhẹ, dữ liệu công khai, thời tiết và yếu tố ngoại sinh;
- **(B) Mô hình và đánh giá:** so với ETA khai báo, baseline vật lý, hàm mất mát bất đối xứng, sai số có dấu, khoảng dự báo kèm độ bao phủ, chi phí tính toán, khả năng giải thích, kiểm định thống kê, mã nguồn và tái lập;
- **(C) Vận hành và triển khai:** đa cảng, tích hợp quyết định cầu bến, giám sát trôi dữ liệu và chất lượng dữ liệu, công cụ cho người dùng.

Mỗi cặp (bài báo, khía cạnh) được chấm ● (giải quyết trực tiếp), ◐ (một phần), ○ (không) hoặc N/A. Điểm độ sâu của một khía cạnh là:

$$\text{Điểm độ sâu} = \frac{N_{●} + 0.5 \times N_{◐}}{N_{\text{áp dụng}}}$$

trong đó $N_{\text{áp dụng}}$ là số bài mà khía cạnh đó áp dụng được. Khía cạnh có điểm dưới 0.3 được xem là khoảng trống nghiên cứu. Mỗi bài còn được xếp mức bằng chứng (mạnh, trung bình, yếu) theo quy mô dữ liệu, giao thức chia dữ liệu và khả năng tái lập. Mọi nhận định đều được đối chiếu với nguyên văn bài báo kèm số trang (tệp `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx`).

### 2.5.2. Tóm lược các công trình

**Bảng 2.4.** Sáu công trình được khảo sát (sắp theo năm).

| Công trình | Bài toán | Dữ liệu và bối cảnh | Phương pháp | Kết quả nổi bật | Mức bằng chứng |
|---|---|---|---|---|---|
| Pani và cs., 2015 [pani2015prediction] | Phân loại tàu đến sớm hoặc trễ so với ETA cuối | Cảng Cagliari (Ý), Antwerp (Bỉ); 1,298 đến 9,857 lượt cập cảng | LR, CART, Random Forest | RF tốt nhất: Antwerp sai 16% ($\kappa$ = 0.72), Cagliari sai 31.5% ($\kappa$ = 0.21) | Yếu |
| El Mekkaoui và cs., 2023 [elmekkaoui2023deep] | Hồi quy thời gian còn lại, cập nhật theo bản tin | Cảng hàng rời Jorf Lasfar (Maroc), 2019-2020; 155,734 quan sát, 2,834 hành trình; thời tiết CMEMS, ERA5 | MLP, LSTM, 1D-CNN, WaveNet | LSTM MAE 4.00 giờ so với 48.9 giờ của ETA trong AIS | Trung bình |
| Kolley và cs., 2023 [kolley2023robust] | Hồi quy thời gian còn lại và xếp cầu bến bền vững | NOAA MarineCadastre AIS, terminal SFCT (Miami), 2018-2020; tàu hàng mã 70-79 | LR, kNN, cây hồi quy, ANN, MILP | kNN MAE 131.4 phút (khoảng ≤ 24 giờ); thời gian chờ giảm từ 902 xuống 566 phút mỗi lịch | Trung bình |
| Abdi và Amrit, 2024 [abdi2024enhancing] | Hồi quy thời gian đến | AIS từ các kho trực tuyến không nêu tên; thời tiết và hải văn ERDDAP | VATP (CNN, Attention, LSTM) | RMSE 10.63 (bài không nêu đơn vị), MAPE 35.11% | Trung bình (thấp) |
| Guan và cs., 2024 [guan2024research] | Dự báo thời điểm đến khu neo (trước khoảng 1 giờ) | Hai khu neo, cảng Đại Liên (Trung Quốc) | MeanShift, quãng đường chia tốc độ | Sai số trung bình khoảng 30 phút (8 phút đến 1 giờ) | Yếu |
| Chu và cs., 2025 [chu2025vessel] | Hồi quy thời gian còn lại, cập nhật theo bản tin | Cảng Hồng Kông, 01-02/2021; 314,212 bản ghi, 1,863 chuyến; hồ sơ cảng và AIS | Stacking RF, XGBoost, LightGBM | Chia theo thời gian: MAE 3.11 giờ, RMSE 5.29 giờ (ETA khai báo: 6.84 và 10.61 giờ) | Trung bình |

Các công trình có thể nhóm theo hướng tiếp cận:

- **Hồi quy thời gian còn lại, cập nhật theo từng bản tin AIS.** El Mekkaoui và cs., Kolley và cs. và Chu và cs. đều tạo một mẫu cho mỗi bản tin, với nhãn là thời gian từ bản tin đến lúc cập bến. Đây cũng là cách đặt bài toán của đề tài. Chu và cs. cho thấy cách chia dữ liệu quyết định độ tin cậy của kết quả: MAE của mô hình stacking là 1.06 giờ khi chia ngẫu nhiên, nhưng 3.11 giờ khi chia theo thời gian và 3.70 giờ khi chia theo chuyến. Kolley và cs. là công trình duy nhất dùng cùng nguồn NOAA MarineCadastre AIS với đề tài và suy nhãn ATA trực tiếp từ AIS, nhưng chỉ đánh giá khoảng ≤ 24 giờ.
- **Học sâu kết hợp dữ liệu ngoại sinh.** Abdi và Amrit ghép AIS với 24 biến thời tiết, hải văn và thông số tàu; RMSE giảm từ 17.33 (chỉ AIS) xuống 10.63 (đầy đủ). Ngược lại, El Mekkaoui và cs. ghi nhận thời tiết đóng góp không ổn định giữa các mô hình. Tác động của thời tiết vì vậy phụ thuộc bối cảnh.
- **Mô hình vật lý kết hợp phân cụm.** Guan và cs. dùng MeanShift để tìm vùng tiếp cận khu neo, rồi tính thời gian bằng quãng đường chia tốc độ. Cách này phù hợp làm baseline vật lý, nhưng chỉ có tầm dự báo khoảng 1 giờ và không công bố cỡ mẫu.
- **Phân loại sớm hoặc trễ.** Pani và cs. dự báo một lần cho mỗi lượt cập cảng. Công trình đưa ra luận cứ định tính quan trọng: chi phí của việc đánh giá thấp nguồn lực cần huy động khác với chi phí đánh giá thừa, tức là chi phí sai số bất đối xứng.

### 2.5.3. Ma trận khía cạnh và điểm độ sâu

**Bảng 2.5.** Điểm độ sâu của 20 khía cạnh trên 6 công trình (sắp tăng dần; in đậm là khoảng trống, điểm < 0.3).

| Mã | Khía cạnh | ● | ◐ | ○ | N/A | Điểm độ sâu | Công trình xử lý tốt nhất |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| **K13** | **Khoảng dự báo kèm độ bao phủ** | 0 | 1 | 5 | 0 | **0.083** | - |
| **K20** | **Trôi dữ liệu, chất lượng dữ liệu, công cụ** | 0 | 1 | 5 | 0 | **0.083** | - |
| **K11** | **Hàm mất mát bất đối xứng** | 0 | 2 | 4 | 0 | **0.167** | - |
| **K16** | **Kiểm định thống kê** | 1 | 0 | 5 | 0 | **0.167** | Abdi và Amrit, 2024 |
| **K3** | **Phủ khoảng 24-72 giờ** | 0 | 2 | 3 | 1 | **0.200** | - |
| **K5** | **Nhãn ATA suy từ AIS** | 1 | 1 | 4 | 0 | **0.250** | Kolley và cs., 2023 |
| K4 | Chia theo thời gian | 2 | 0 | 4 | 0 | 0.333 | Kolley và cs.; Chu và cs. |
| K7 | Dữ liệu công khai | 1 | 2 | 3 | 0 | 0.333 | Kolley và cs. |
| K10 | Baseline ngây thơ hoặc vật lý | 2 | 0 | 4 | 0 | 0.333 | Guan và cs.; Chu và cs. |
| K12 | Sai số có dấu | 1 | 2 | 3 | 0 | 0.333 | Pani và cs. |
| K14 | Chi phí tính toán | 1 | 2 | 3 | 0 | 0.333 | Chu và cs. |
| K17 | Mã nguồn, tái lập | 1 | 2 | 3 | 0 | 0.333 | El Mekkaoui và cs. |
| K18 | Đa cảng, tổng quát hóa | 1 | 2 | 3 | 0 | 0.333 | Pani và cs. |
| K2 | Sai số theo khoảng chân trời | 2 | 1 | 2 | 1 | 0.500 | Kolley và cs.; Chu và cs. |
| K8 | Thời tiết, ngoại sinh | 3 | 1 | 2 | 0 | 0.583 | Pani; El Mekkaoui; Abdi và Amrit |
| K9 | So với ETA khai báo | 2 | 3 | 1 | 0 | 0.583 | El Mekkaoui và cs.; Chu và cs. |
| K1 | Cập nhật động | 3 | 2 | 1 | 0 | 0.667 | El Mekkaoui; Kolley; Chu |
| K6 | Dữ liệu thực, lọc nhẹ | 2 | 4 | 0 | 0 | 0.667 | El Mekkaoui và cs.; Chu và cs. |
| K19 | Tích hợp quyết định cầu bến | 2 | 4 | 0 | 0 | 0.667 | Kolley và cs.; Chu và cs. |
| K15 | Khả năng giải thích | 2 | 3 | 0 | 1 | 0.700 | Pani và cs.; Chu và cs. |

Xét theo công trình, điểm độ sâu trung bình trên 20 khía cạnh cao nhất thuộc về Chu và cs. (0.55: ba giao thức chia dữ liệu, so với ETA khai báo, đo thời gian chạy, SHAP) và Kolley và cs. (0.475: cùng nguồn NOAA, nhãn ATA từ AIS, tích hợp xếp cầu bến). Thấp nhất là Abdi và Amrit (0.25) và Guan và cs. (0.26). Không công trình nào vượt 0.6, nghĩa là mỗi công trình chỉ giải quyết sâu một phần nhỏ của bài toán vận hành.

### 2.5.4. Những điểm kế thừa và lưu ý khi so sánh số liệu

Đề tài kế thừa: cách đặt bài toán "thời gian còn lại theo từng bản tin" và cửa sổ 7 ngày (168 giờ) [elmekkaoui2023deep]; quy tắc suy nhãn ATA từ AIS trên cùng nguồn NOAA [kolley2023robust]; baseline vật lý quãng đường chia tốc độ [guan2024research], [chu2025vessel]; luận cứ chia dữ liệu theo thời gian [chu2025vessel]; luận cứ chi phí bất đối xứng và bài học không lọc ngoại lai trên chính biến đích [pani2015prediction].

Không so sánh trực tiếp con số MAE giữa các công trình. Các con số trong Bảng 2.4 khác nhau về tầm dự báo (≤ 1 giờ, ≤ 24 giờ, ≤ 48 giờ hay 7 ngày), cách chia dữ liệu, cảng và loại tàu. Ví dụ, MAE 4.00 giờ của El Mekkaoui và cs. tính gộp mọi tầm và không nêu cách chia; một số đặc trưng mạnh nhất của Chu và cs. dựa trên ETA khai báo, trường không có trong dữ liệu NOAA AIS công khai. Vì vậy các con số này chỉ là bối cảnh; đối chứng định lượng chính là các baseline do nhóm tự chạy trên cùng dữ liệu và cùng giao thức (Chương 5).

## 2.6. Khoảng trống nghiên cứu và điểm khác biệt của đề tài

Sáu khía cạnh có điểm độ sâu dưới 0.3 là các khoảng trống mà đề tài nhắm tới. Bảng 2.6 đối chiếu từng khoảng trống với cách đề tài giải quyết.

**Bảng 2.6.** Khoảng trống nghiên cứu và cách đề tài giải quyết.

| Khoảng trống | Hiện trạng trong 6 công trình | Cách đề tài giải quyết |
|---|---|---|
| K13. Khoảng dự báo kèm độ bao phủ (0.083) | 5/6 công trình chỉ có dự báo điểm; Kolley và cs. có độ phân tán giữa các mô hình nhưng không gắn mức tin cậy | Khoảng dự báo 90% bằng dự báo phù hợp, báo cáo đồng thời PICP, MPIW, Winkler (M7, M7+) |
| K20. Trôi dữ liệu, chất lượng dữ liệu, công cụ (0.083) | Chỉ El Mekkaoui và cs. nêu nhu cầu huấn luyện lại | Kiểm toán DAMA 6 chiều, chỉ số AccTEMPO, giám sát PSI/JSD qua 4 quý, Web Demo cho điều độ viên |
| K11. Hàm mất mát bất đối xứng (0.167) | Pani và cs. chỉ lập luận định tính; Kolley và cs. đưa bất đối xứng vào tầng MILP | Hàm mất mát bất đối xứng trong huấn luyện GBDT và học sâu (M6), báo cáo tỉ lệ dự báo sớm |
| K16. Kiểm định thống kê (0.167) | Chỉ Abdi và Amrit dùng Wilcoxon | Wilcoxon kèm hiệu chỉnh Holm-Bonferroni, Diebold-Mariano, bootstrap trên 3 fold và 3 seed |
| K3. Phủ khoảng 24-72 giờ (0.200) | El Mekkaoui và cs. chỉ báo sai số gộp; Chu và cs. phủ tới 48 giờ; Kolley và cs. dừng ở 24 giờ | Đánh giá riêng 5 khoảng rời H1, H2a, H2b, H3, H4 trên toàn bộ tập đánh giá không lọc nhãn |
| K5. Nhãn ATA suy từ AIS (0.250) | 4/6 công trình phụ thuộc hồ sơ cảng hoặc không nêu cách xác định | Suy thời điểm và tọa độ bến trực tiếp từ quỹ đạo AIS, áp dụng được cho mọi cảng có AIS công khai |

Ngoài sáu khoảng trống trên, đề tài mở rộng hai khía cạnh mới được nghiên cứu một phần: dữ liệu công khai (K7), vì NOAA AIS và NOAA RTMA năm 2025 đều công khai nên người khác tái lập được; và chia theo thời gian (K4), với ba fold mở rộng theo quý (Q1 → Q2, Q1-Q2 → Q3, Q1-Q3 → Q4), trong đó Q4 là tập kiểm thử độc lập.

Khía cạnh tích hợp quyết định cầu bến (K19, 0.667) không phải khoảng trống, vì Kolley và cs. và Chu và cs. đã có thí nghiệm tối ưu xếp bến. Đề tài chỉ dừng ở mức gợi ý vận hành và quy đổi chi phí; tối ưu xếp bến là hướng phát triển (Chương 7).

## 2.7. Tiểu kết chương

Chương 2 đã xác lập ba nền tảng cho các chương sau. Thứ nhất, bài toán được đặt là hồi quy thời gian còn lại theo từng bản tin AIS, đánh giá theo năm khoảng chân trời gắn với quyết định vận hành và có quy ước dấu sai số rõ ràng. Thứ hai, chất lượng dữ liệu được đo theo hai lớp bổ trợ: sáu chiều DAMA-DMBOK (độc lập với tác vụ) và AccTEMPO (định hướng tác vụ, phát hiện rò rỉ), cùng PSI/JSD cho giám sát trôi. Thứ ba, khảo sát sáu công trình cho thấy sáu khoảng trống (khoảng dự báo kèm độ bao phủ, giám sát chất lượng dữ liệu, hàm mất mát bất đối xứng, kiểm định thống kê, đánh giá khoảng 24-72 giờ, nhãn ATA từ AIS) mà các module M1-M8 và M7+ của đề tài lần lượt giải quyết. Chương 3 trình bày dữ liệu và kết quả đo chất lượng; Chương 4 mô tả phương pháp và kịch bản thực nghiệm.
