# Chương 2: Cơ sở Toán học về Hàm Phạt Bất đối xứng (M6), Khoảng Tin cậy Phân cụm (M7) và Kiểm định Thống kê

> **Bối cảnh chương này:** Chương 2 giải thích 3 nền tảng toán học đứng sau các thí nghiệm đánh giá cuối kỳ của nhóm:
> 1. **Hàm mất mát bất đối xứng (`M6`):** Tại sao hệ thống phải phạt việc "báo tàu đến sớm nhưng tàu chưa tới" nặng gấp `2.5` lần so với lỗi ngược lại?
> 2. **Khoảng tin cậy thích nghi theo cụm (`M7_Adaptive`):** Làm thế nào để đưa ra một khoảng giờ an toàn (độ tin cậy `90%`) vừa vặn cho từng loại tàu và cự ly, thay vì dùng một con số đệm khổng lồ cho mọi chuyến?
> 3. **Bộ 3 kiểm định thống kê:** Cách chứng minh mức cải thiện của mô hình là thật và ổn định chứ không phải do ăn may ngẫu nhiên.

---

## 2.1. Mô tả Bài toán và Quy ước Dấu Sai số

Hệ thống giải quyết bài toán dự báo thời gian tàu còn phải di chuyển cho đến khi cập bến (`Target_Hours`) từ tập dữ liệu AIS gồm $N$ quan sát:

$$\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^{N}$$

Trong đó $\mathbf{x}_i \in \mathbb{R}^p$ là các thông tin ghi nhận tại thời điểm quan sát $t_{\text{obs}}^{(i)}$ (vị trí, khoảng cách tới cảng, vận tốc, hướng đi, kích thước tàu, loại tàu dầu hay tàu hàng, thời tiết RTMA...), còn $y_i$ là thời gian thực tế còn lại tính bằng giờ cho tới lúc tàu cập bến ($t_{\text{ATA}}^{(i)}$):

$$y_i = \frac{t_{\text{ATA}}^{(i)} - t_{\text{obs}}^{(i)}}{3600}$$

Bài toán tập trung vào cửa sổ kế hoạch 7 ngày của cảng biển, tức $y_i \in (0, 168.0]$ giờ (`LE_168h`). Ký hiệu $\hat{y}_i = f(\mathbf{x}_i)$ là giá trị dự báo của mô hình. Sai số dự báo có dấu được tính bằng:

$$e_i = \hat{y}_i - y_i$$

Tùy theo dấu của $e_i$, hậu quả vận hành tại cảng hoàn toàn khác nhau:
- **Dự báo sớm ($e_i < 0$, tức $\hat{y}_i < y_i$):** Mô hình dự báo thời gian còn lại ít hơn thực tế (hẹn tàu cập cảng sớm hơn giờ tàu tới thật). Cảng đã điều động sẵn cầu bến, cẩu bờ, hoa tiêu, tàu lai dắt và chia ca công nhân (`ILWU`) ra chờ nhưng tàu chưa tới, gây lãng phí trực tiếp tiền nhân công và kẹt lịch bến.
- **Dự báo trễ ($e_i > 0$, tức $\hat{y}_i > y_i$):** Tàu tới sớm hơn giờ mô hình dự báo, nên phải thả neo chờ ngoài phao. Khi đó chi phí phát sinh chủ yếu do hãng tàu tự gánh.

---

## 2.2. Hàm Mất mát Bất đối xứng (Module M6)

### 2.2.1. Công thức Phạt Lệch $w = 2.5$

Các hàm sai số thông thường như bình phương sai số (MSE) hay sai số tuyệt đối (MAE) phạt công bằng cả hai chiều $e_i < 0$ và $e_i > 0$. Để mô hình AI tự ưu tiên tránh việc khiến cảng chờ hụt, đề tài định nghĩa hàm chi phí bất đối xứng (`AsymCost_w2_5`) với trọng số phạt dự báo sớm $\lambda_{\text{early}} = 2.5$ và trọng số phạt dự báo trễ $\lambda_{\text{late}} = 1.0$:

$$\mathcal{L}_{\text{asym}}(y_i, \hat{y}_i) = w(e_i) \cdot e_i^2 = w(\hat{y}_i - y_i) \cdot (\hat{y}_i - y_i)^2$$

trong đó hàm trọng số theo dấu sai số được xác định là:

$$w(e_i) = \begin{cases} \lambda_{\text{early}} = 2.5, & \text{nếu } e_i < 0 \text{ (dự báo sớm)} \\ \lambda_{\text{late}} = 1.0, & \text{nếu } e_i \ge 0 \text{ (dự báo đúng hoặc trễ)} \end{cases}$$

### 2.2.2. Đạo hàm Bậc 1 và Bậc 2 cho Nhóm Mô hình Cây (GBDT)

Các mô hình cây tăng cường độ dốc (`LightGBM`, `XGBoost`, `CatBoost`) cần biết độ dốc (Gradient $g_i$) và độ cong (Hessian $h_i$) của hàm mất mát để điều chỉnh dự báo qua từng bước học. Lấy đạo hàm theo $\hat{y}_i$ ta thu được hai nhánh đơn giản:

$$g_i = \frac{\partial \mathcal{L}_{\text{asym}}}{\partial \hat{y}_i} = \begin{cases} 5.0 \, e_i, & \text{nếu } e_i < 0 \\ 2.0 \, e_i, & \text{nếu } e_i \ge 0 \end{cases}$$

$$h_i = \frac{\partial^2 \mathcal{L}_{\text{asym}}}{\partial \hat{y}_i^2} = \begin{cases} 5.0, & \text{nếu } e_i < 0 \\ 2.0, & \text{nếu } e_i \ge 0 \end{cases}$$

Do độ cong $h_i$ luôn dương ($2.0$ hoặc $5.0$), hàm mất mát này có dạng chảo cong đều hướng lên và chỉ có một điểm đáy duy nhất, giúp thuật toán cây hội tụ ổn định. Trong các thí nghiệm M6, bộ biến thể `V0c`, `V1`, `V2`, `V3` thử nghiệm tăng dần mức độ ưu tiên tránh báo sớm kết hợp hiệu chỉnh cân bằng, còn `A0.5` và `A2.0` kiểm tra hướng hồi quy lệch phân vị (`Expectile`).

---

## 2.3. Khoảng Dự báo An toàn 90% Phân cụm Thích nghi (Module M7)

### 2.3.1. Vì sao Cách làm Chung Toàn cục (`B0`) Bị Phình Quá Rộng?

Trong thực tế, đội điều phối cảng không chỉ cần một con số giờ cập bến đơn lẻ $\hat{y}_i$, mà cần một **khoảng thời gian an toàn $90\%$** (`[giờ sớm nhất, giờ trễ nhất]`) sao cho `90%` số chuyến tàu thực tế sẽ cập bến lọt vào trong khoảng này.

Với mô hình nền `B0` (Split Conformal toàn cục), hệ thống đo độ lệch $|y_j - \hat{y}_j|$ trên một tập dữ liệu kiểm chứng (`ValCal`, gồm $n_{\text{cal}}$ mẫu), rồi lấy đúng giá trị ở mốc phần trăm thứ $90$ (ký hiệu $\hat{q}_{1-\alpha}^{\text{global}}$ với $\alpha = 0.1$) làm biên độ đệm chung cho tất cả mọi tàu:

$$\hat{C}^{\text{global}}(\mathbf{x}_i) = \left[ \hat{y}_i - \hat{q}_{1-\alpha}^{\text{global}}, \; \hat{y}_i + \hat{q}_{1-\alpha}^{\text{global}} \right]$$

**Vấn đề lớn của `B0`:** Cả con tàu chỉ còn cách cảng 10 hải lý lẫn con tàu còn ở ngoài khơi cách cảng 300 hải lý đều bị áp chung một biên độ đệm khổng lồ như nhau (có lúc vọt lên tới `714h - 725h`, tức gần `30 ngày`!). Điều này khiến khoảng tin cậy ở gần bờ rộng một cách vô nghĩa, không dùng để xếp cầu bến được.

### 2.3.2. Chia Cụm Thích nghi Theo Chặng và Loại Tàu (`M7_Adaptive`)

Để khắc phục, Module M7 áp dụng phương pháp Conformal phân cụm có điều kiện (`Mondrian / Group-Conditional Conformal Prediction`). Hệ thống chia toàn bộ chuyến tàu vào 8 cụm dựa trên **4 chặng khoảng cách tới cảng** kết hợp với **loại tàu** (`Is_Tanker` $= 1$ là tàu dầu, $0$ là tàu hàng):

$$c(\mathbf{x}_i) = \big(\text{Chặng khoảng cách}_i, \; \text{Is\_Tanker}_i\big)$$

trong đó 4 chặng khoảng cách gồm:
- `Stage_0_LE_25NM`: cách cảng $\le 25$ hải lý (vùng tiếp cận luồng cảng)
- `Stage_1_25_75NM`: $25 \text{ đến } 75$ hải lý (vùng duyên hải gần)
- `Stage_2_75_250NM`: $75 \text{ đến } 250$ hải lý (vùng duyên hải xa)
- `Stage_3_GT_250NM`: $> 250$ hải lý (vùng biển mở / ngoài khơi)

Với từng cụm $k$, hệ thống chỉ thu thập sai số $|y_j - \hat{y}_j|$ của riêng các chuyến tàu nằm trong cụm $k$ ($\mathcal{I}_k$, có kích thước $n_k$) để tìm biên độ đệm riêng $\hat{q}_{1-\alpha}^{(k)}$:

$$\hat{C}^{\text{adaptive}}(\mathbf{x}_i) = \left[ \hat{y}_i - \hat{q}_{1-\alpha}^{(k)}, \; \hat{y}_i + \hat{q}_{1-\alpha}^{(k)} \right], \quad k = c(\mathbf{x}_i)$$

Nhờ giả định các chuyến tàu trong cùng một cụm hành hải có đặc tính sai số tương đồng nhau, phương pháp này bảo đảm toán học cho xác suất bao phủ đúng mục tiêu $90\%$ ngay trong từng nhóm riêng lẻ:

$$1 - \alpha \le \mathbb{P}\big(y_i \in \hat{C}^{\text{adaptive}}(\mathbf{x}_i) \mid c(\mathbf{x}_i) = k\big) \le 1 - \alpha + \frac{1}{n_k + 1}$$

Hai chỉ số đánh giá chất lượng khoảng dự báo trên tập kiểm thử ($N_{\text{eval}}$ mẫu) gồm:
- **Tỷ lệ bao phủ thực tế (`PICP_90`):** Phần trăm số chuyến tàu có giờ cập bến thật nằm lọt trong khoảng `[L_i, U_i]` (mục tiêu chuẩn là $\ge 90\%$):

$$\text{PICP}_{90} = \frac{1}{N_{\text{eval}}} \sum_{i=1}^{N_{\text{eval}}} \mathbb{I}\left( y_i \in [L_i, U_i] \right) \times 100\%$$

- **Độ rộng trung bình của khoảng (`MPIW`):** Khoảng thời gian phải dự phòng trung bình tính bằng giờ (cùng đạt chuẩn phủ $90\%$ thì khoảng càng hẹp càng có ích cho việc xếp lịch cảng):

$$\text{MPIW} = \frac{1}{N_{\text{eval}}} \sum_{i=1}^{N_{\text{eval}}} (U_i - L_i)$$

---

## 2.4. Bộ 3 Kiểm định Thống kê Xác nhận Kết quả

Để khẳng định mô hình mới $C$ thực sự vượt trội hơn mô hình nền $B$ chứ không phải do chênh lệch ngẫu nhiên, tại mỗi bản ghi $i$ ta tính hiệu số mức mất mát cặp đôi:

$$d_i = L(y_i, \hat{y}_i^{(C)}) - L(y_i, \hat{y}_i^{(B)})$$

Trong đó $L$ có thể là sai số tuyệt đối $|e_i|$ (`MAE_abs`), chi phí bất đối xứng $w(e_i)e_i^2$ (`AsymCost_w2_5`), hoặc bề rộng khoảng tin cậy $U_i - L_i$ (`MPIW_width`). Nếu **$d_i < 0$ tức là mô hình mới $C$ tốt hơn $B$**. Đề tài sử dụng đồng thời 3 kiểm định bổ trợ cho nhau:

1. **Kiểm định Wilcoxon Signed-Rank (Phi tham số):** Không đòi hỏi sai số phải tuân theo phân phối hình chuông chuẩn. Hệ thống bỏ qua các cặp hòa ($d_i = 0$), lấy mẫu tối đa `200,000` cặp mỗi tầng, xếp hạng độ lớn chênh lệch $R_i = \text{rank}(|d_i|)$ rồi so sánh tổng hạng bên thắng và bên thua:

$$W^+ = \sum_{d_i > 0} R_i, \qquad W^- = \sum_{d_i < 0} R_i, \qquad W = \min(W^+, W^-)$$

2. **Kiểm định Diebold-Mariano Hiệu chỉnh HLN & HAC:** Vì nhiều bản ghi AIS nối tiếp trên cùng một chuyến tàu có sự liên hệ lẫn nhau theo thời gian (sai số ở thời điểm trước ảnh hưởng thời điểm sau), phép thử trung bình thông thường dễ thổi phồng độ tự tin. Kiểm định DM sử dụng bộ điều chỉnh phương sai nhất quán tự tương quan Newey-West HAC ($\hat{V}_{\text{HAC}}$) kết hợp hiệu chỉnh mẫu hữu hạn Harvey-Leybourne-Newbold (1997):

$$\text{DM}_{\text{HLN}} = \sqrt{\frac{T + 1 - 2h + \frac{h(h-1)}{T}}{T}} \cdot \frac{\bar{d}}{\sqrt{\hat{V}_{\text{HAC}}(\bar{d})}}$$

với $\bar{d}$ là mức cải thiện trung bình trên $T$ quan sát và chân trời một bước $h = 1$, so sánh với phân phối Student-$t$ ($T - 1$ bậc tự do).

3. **Kiểm định Paired Bootstrap (`2,000` lần tái lấy mẫu):** Để kiểm chứng trực tiếp bằng dữ liệu thực tế mà không cần giả định công thức lý thuyết, thuật toán bốc ngẫu nhiên có hoàn lại $B = 2,000$ lần trên tập dữ liệu. Vì mỗi Fold có tới $\sim 3.55$ triệu dòng, mã nguồn sử dụng kỹ thuật **chia $M = 10,000$ giỏ ngẫu nhiên có trọng số (`Partition-Sum Bootstrap`)**, giúp giữ nguyên 100% dữ liệu và độ chính xác phương sai $\frac{\sigma^2}{N}$ nhưng chạy nhanh hơn hàng chục lần. Giá trị $p$-value được tính bằng cách dịch kết quả tái lấy mẫu về tâm $0$ (trạng thái hai mô hình ngang nhau) và đếm tần suất xuất hiện mức chênh lệch lớn hơn hoặc bằng $|\bar{d}|$:

$$p_{\text{boot}} = \frac{1 + \sum_{b=1}^{B} \mathbb{I}\left( \left| \bar{d}^*_b - \frac{1}{B}\sum_{k=1}^B \bar{d}^*_k \right| \ge |\bar{d}| \right)}{B + 1}$$

Mọi kết luận cải thiện trong báo cáo chỉ được công nhận khi **cả 3 kiểm định cùng cho $p < 0.001$ trên cả 3 Folds** (`Fold_1`, `Fold_2`, `Fold_3`).
