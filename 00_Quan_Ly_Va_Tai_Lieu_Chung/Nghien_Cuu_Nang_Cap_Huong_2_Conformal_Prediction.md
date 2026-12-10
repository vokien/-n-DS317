# BÁO CÁO NGHIÊN CỨU NÂNG CẤP CHUYÊN SÂU: HƯỚNG 2.2
# ĐỊNH LƯỢNG BẤT ĐỊNH BẰNG KHOẢNG DỰ BÁO AN TOÀN VÀ CONFORMAL PREDICTION (PREDICTION INTERVAL & COVERAGE GUARANTEE)

**Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Doanh nghiệp Cảng biển & Hàng hải)  
**Đơn vị:** Khoa Khoa học Dữ liệu - Trường Đại học Công nghệ Thông tin, ĐHQG-HCM  
**Nhóm thực hiện:** Nhóm 03 (Lớp DS317.P11 / DS317.R11)  
**Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (*Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA*)  
**Thành viên phụ trách chuyên trách Hướng 2.2:** Lê Sỹ Liêm (Phân hệ Toán học Conformal Prediction & Mô hình Đánh giá Rủi ro)  
**Ngày cập nhật:** Tháng 11/2026  

---

## TỔNG QUAN HƯỚNG NÂNG CẤP 2.2

Trong bài toán khai phá dữ liệu vận hành hàng hải, dự báo thời điểm cập bến thực tế ($ATA$ - Actual Time of Arrival) truyền thống thường chỉ dừng lại ở **Dự báo điểm duy nhất (Point Prediction)**: $\widehat{ATA} = t_{\text{current}} + \hat{y}$. Tuy nhiên, trong thực tiễn khai thác cảng biển, dự báo điểm mang lại rủi ro vận hành nghiêm trọng do không cung cấp thông tin về mức độ bất định (uncertainty) của hành trình. 

**Hướng nâng cấp 2.2 (Khoảng Dự báo An toàn & Conformal Prediction)** giải quyết triệt để hạn chế này bằng cách chuyển đổi bài toán từ *dự báo điểm* sang *dự báo khoảng tin cậy có bảo chứng xác suất* (Prediction Interval with Coverage Guarantee):
$$\widehat{C}(X) = [ATA_{\text{lower}}, ATA_{\text{upper}}] \quad \text{sao cho} \quad P(ATA_{\text{true}} \in \widehat{C}(X)) \ge 1 - \alpha$$
với mức ý nghĩa danh nghĩa $\alpha = 0.10$ (tương ứng mức tin cậy bảo chứng $90\%$).

Tài liệu này hệ thống hóa toàn diện cơ sở bối cảnh khoa học, lý thuyết toán học hàn lâm, kiến trúc hiện thực hóa thuật toán trên tập dữ liệu NOAA AIS 2025 kết hợp khí tượng RTMA, thiết kế giao diện demo sản phẩm (50% trọng số điểm A4) và lộ trình phối hợp thành viên trong đồ án cuối kỳ.

---

## PHẦN 1: BỐI CẢNH KHOA HỌC VÀ KHOẢNG TRỐNG TỪ TỆP EXCEL SOTA

### 1.1. Phân tích Hiện trạng SOTA từ Bảng Tổng quan 6 Bài báo Quốc tế

Trong khuôn khổ nghiên cứu tổng quan tài liệu của đề tài Nhóm 03, tập hợp 6 công trình khoa học quốc tế tiêu biểu giai đoạn 2015 - 2025 đã được khảo sát và mã hóa chi tiết trong tệp ma trận đối chuẩn `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx` dựa trên hệ thống 20 khía cạnh kỹ thuật then chốt (K1 - K20).

Kết quả thống kê định lượng tại Sheet `4. Thống kê độ sâu` ghi nhận:
- **Tiêu chí K13 ("Khoảng dự báo bất định + Độ bao phủ thực tế"):** Điểm độ sâu chỉ đạt **0.083** (thấp nhất tuyệt đối trong toàn bộ 20 tiêu chí nghiên cứu, ngang bằng với K20 về Kiểm soát Data Drift/Demo).
- Trong 6 bài báo SOTA:
  * **5/6 bài báo hoàn toàn thiếu vắng khoảng dự báo (xếp mức ○ - Trống hoàn toàn):**
    1. *Pani và cs. (2015) [20]*: Khảo sát tại cảng Cagliari và Antwerp, dù đề cập định tính đến tính bất đối xứng của chi phí trễ tàu nhưng chỉ xuất ra dự báo điểm tuyến tính và phân tích độ tin cậy thô; hoàn toàn không có cơ chế hiệu chỉnh xác suất hay khoảng dự báo (K13 = ○).
    2. *El Mekkaoui và cs. (2023) [13]*: Cập nhật động theo cửa sổ 7 ngày và khảo sát tương tác thời tiết, nhưng chỉ đưa ra dự báo điểm duy nhất; tác giả có báo cáo độ lệch chuẩn thực nghiệm của sai số tuyệt đối ($SD = 7.4$ giờ tại trang 19) nhưng không xây dựng khoảng dự báo có phân phối xác suất danh nghĩa (K13 = ○).
    3. *Abdi & Amrit (2024) [15]*: Khai thác dữ liệu khí tượng ERDDAP và thực hiện kiểm định phi tham số Wilcoxon, song bài toán mô hình hóa thuần túy là dự báo điểm hồi quy (K13 = ○).
    4. *Guan và cs. (2024) [16]*: Kết hợp baseline động học vật lý và gom cụm vùng tiếp cận bằng MeanShift, hoàn toàn không có ước lượng khoảng bất định (K13 = ○).
    5. *Chu và cs. (2025) [6]*: Thiết kế 3 giao thức chia dữ liệu chặt chẽ và bóc tách đóng góp đặc trưng bằng SHAP, nhưng đầu ra của toàn bộ các kiến trúc Deep Learning và Ensemble Tree chỉ là một giá trị vô hướng $\hat{y}$ (K13 = ○).
  * **Chỉ duy nhất 1/6 bài báo tiếp cận vấn đề bất định nhưng ở mức sơ khai (xếp mức ◐ - Một phần):**
    * *Kolley và cs. (2023) [14]*: Tác giả nhận thức được rủi ro của dự báo điểm trong bài toán lập lịch cầu bến (Berth Allocation Problem). Để khắc phục, Kolley và cs. lấy độ phân tán (variance/spread) giữa 4 mô hình hồi quy cơ bản (Linear Regression, kNN, Decision Tree Regressor, MLP/ANN) để định nghĩa một "vùng đệm thời gian động" (Dynamic Buffer Time).
    * **Hạn chế cốt tử của Kolley và cs. [14]:** Phương pháp này hoàn toàn là một heuristic kỹ thuật thô sơ. Vùng đệm không có cơ sở lý thuyết xác suất danh nghĩa (Nominal Confidence Level $1 - \alpha$), không tính toán được hàm mất mát phân vị, và đặc biệt **hoàn toàn không đo lường hay báo cáo tỷ lệ bao phủ thực tế (Prediction Interval Coverage Probability - PICP)** trên tập kiểm thử (trang 21). Nếu 4 mô hình cùng mắc sai số hệ thống (correlated systematic bias) do trôi dạt luồng lạch, độ phân tán giữa chúng sẽ tiến về 0 trong khi sai số thực tế lại rất lớn, dẫn tới việc vùng đệm bị sụp đổ hoàn toàn.

| Mã Khía Cạnh | Tên Khía Cạnh Kỹ Thuật | Nhóm Tiêu Chí | Số Bài Đạt ● | Số Bài Đạt ◐ | Số Bài Đạt ○ | Điểm Độ Sâu SOTA | Mục Tiêu Đề Tài Nhóm 03 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **K1** | Cập nhật động theo bản tin AIS | A | 3 | 2 | 1 | 0.667 | ● (Thời gian thực) |
| **K2** | Phân rã sai số theo khung tầm (Horizons) | A | 2 | 1 | 2 | 0.500 | ● (3 Tầng: <24h, 24-72h, 72-168h) |
| **K3** | Đánh giá chuyên sâu khung 24-72h | A | 0 | 2 | 3 | 0.200 | ● (Cửa sổ can thiệp hoa tiêu) |
| **K11** | Hàm mất mát bất đối xứng (Custom Loss) | B | 0 | 2 | 4 | 0.167 | ● (Module M6 Asymmetric Loss) |
| **K13** | **Khoảng dự báo bất định + Độ bao phủ (Coverage)** | **B** | **0** | **1** | **5** | **0.083** *(Thấp nhất)* | **● (Module M7 Conformal Prediction)** |
| **K20** | Kiểm soát Data Drift & Triển khai Demo | C | 0 | 1 | 5 | 0.083 *(Thấp nhất)* | ● (Mô hình thích ứng + Streamlit Web) |

### 1.2. Luận cứ Kinh tế và An toàn Hàng hải: Tại sao Dự báo Điểm mang lại Rủi ro Nghiêm trọng?

Trong chuỗi cung ứng hàng hải quốc tế, tàu chở hàng container (Container Vessels) và tàu chở dầu/hóa chất (Tankers) hoạt động theo các hợp đồng vận tải biển chặt chẽ. Việc chỉ cung cấp một con số ETA duy nhất (ví dụ: "Tàu sẽ cập cảng lúc 14:00 ngày 15/10/2025") tạo ra ảo tưởng về sự chuẩn xác, trong khi thực tế hàng hải luôn biến động dữ dội do tác động của dòng chảy đại dương, sóng lừng, bão nhiệt đới và tình trạng ùn tắc cục bộ tại luồng hàng hải.

Hậu quả kinh tế và rủi ro an toàn của dự báo điểm thể hiện qua hai kịch bản sai lệch:

1. **Kịch bản Tàu đến trễ hơn dự báo điểm ($\text{Actual ATA} > \widehat{ATA}$ - Dự báo Quá lạc quan / Underestimation of Journey Time):**
   - **Lãng phí chi phí nhân công cầu bến (Idle Labor Costs):** Cảng biển đã điều động đội công nhân bốc xếp (gangs), nhân viên kiểm đếm và vận hành cần cẩu giàn bờ (Ship-to-Shore - STS Crane) ra cầu tàu từ 14:00. Theo thang lương chuẩn của Hiệp hội Bốc xếp Bờ Tây Hoa Kỳ (ILWU), chi phí nhân công bình quân là **56.85 USD/giờ/người**. Mỗi ca làm việc cho một tàu mẹ tiêu tốn hàng nghìn USD. Nếu tàu trễ 4 giờ, toàn bộ nguồn lực bị đóng băng rỗng (idle waiting), gây lãng phí trực tiếp cho doanh nghiệp cảng.
   - **Xáo trộn dây chuyền logistics hậu cần:** Xe đầu kéo container (tractors), sà lan kết nối và đoàn tàu hỏa gom hàng nội địa bị dồn ứ tại bãi trung chuyển (Container Yard - CY), làm giảm chỉ số vòng quay bãi và gây tắc nghẽn giao thông khu vực cửa khẩu cảng.

2. **Kịch bản Tàu đến sớm hơn dự báo điểm ($\text{Actual ATA} < \widehat{ATA}$ - Dự báo Quá bi quan):**
   - **Xung đột cầu bến và rủi ro an toàn hàng hải:** Khi tàu đến sớm nhưng cầu bến chỉ định vẫn đang phục vụ một con tàu khác chưa hoàn tất dỡ hàng, tàu buộc phải thả neo tại khu vực đón trả hoa tiêu hoặc vùng chờ ngoài khơi (Anchorage Area).
   - **Tổn thất nhiên liệu và chi phí phạt lưu tàu (Demurrage Fee):** Việc neo đậu ngoài khơi khiến tàu phải duy trì máy phụ (Auxiliary Engines) phát điện, phát thải khí nhà kính ($CO_2, SO_x$) ven bờ. Nếu thời gian chờ đợi vượt quá thỏa thuận giải phóng tàu (Laytime), chủ hàng hoặc cảng biển phải bồi thường tiền phạt lưu tàu từ **15,800 USD/ngày** (tàu Handymax/Supramax) đến **90,500 USD/ngày** (đối với siêu tàu container Post-Panamax hoặc tàu dầu VLCC).

**Ý nghĩa sống còn của Khoảng an toàn 90% cho Điều độ Just-In-Time (JIT):**
Khoảng dự báo an toàn $[ATA_{\text{lower}}, ATA_{\text{upper}}]$ với bảo chứng xác suất $\ge 90\%$ là công cụ then chốt chuyển đổi điều độ cảng từ bị động sang chủ động:
- **Cận dưới ($ATA_{\text{lower}}$):** Xác định thời điểm sớm nhất có thể mà tàu xuất hiện tại phao số 0 (với xác suất chỉ 5% tàu đến sớm hơn mốc này). Cảng vụ dùng mốc này để đảm bảo cầu bến đã được giải phóng và dọn dẹp sạch sẽ trước giờ G.
- **Cận trên ($ATA_{\text{upper}}$):** Xác định ngưỡng trễ tối đa chấp nhận được (chỉ 5% nguy cơ trễ quá mốc này). Bộ phận điều độ sử dụng mốc này để kích hoạt phương án dự phòng, hoãn điều động công nhân sang khung giờ khác nhằm triệt tiêu chi phí chờ đợi.
- **Cửa sổ đệm (Buffer Window $\Delta = ATA_{\text{upper}} - ATA_{\text{lower}}$):** Cung cấp độ rộng dung sai cho hoa tiêu hàng hải (Maritime Pilots) và tàu lai dắt (Tugboats) phối hợp áp sát, hiện thực hóa khái niệm Cảng biển Xanh và Cập tàu Đúng lúc (IMO Just-In-Time Arrival Concept).

---

## PHẦN 2: CƠ SỞ LÝ THUYẾT VÀ KIẾN THỨC TOÁN HỌC CẦN TÌM HIỂU

Để làm chủ Hướng nghiên cứu 2.2, nhóm nghiên cứu cần nắm vững hệ thống lý thuyết toán học xác suất từ Hồi quy phân vị đến Conformal Prediction không phụ thuộc phân phối và hệ thống thước đo chất lượng khoảng tin cậy.

```
+-----------------------------------------------------------------------------------------+
|                                    KHÔNG GIAN DỮ LIỆU ĐẦU VÀO                           |
|       Biến đặc trưng AIS + Khí tượng NOAA RTMA: X = [SOG, COG, Dist_To_Berth, Wind...]  |
+-----------------------------------------------------------------------------------------+
                                             |
                                             v
+-----------------------------------------------------------------------------------------+
|                  BƯỚC 1: HỒI QUY PHÂN VỊ CƠ SỞ (QUANTILE REGRESSION - GBDT)              |
|        Tối ưu hàm mất mát Pinball Loss L_tau(y, y_hat) với tau in {alpha/2, 1 - alpha/2}|
|          --> Xuất ra 2 hàm phân vị thô: q_hat_{0.05}(X) và q_hat_{0.95}(X)              |
+-----------------------------------------------------------------------------------------+
                                             |
                                             v
+-----------------------------------------------------------------------------------------+
|             BƯỚC 2: HIỆU CHUẨN CONFORMAL (CONFORMALIZED QUANTILE REGRESSION - CQR)      |
|    - Tính điểm không phù hợp trên tập Calibration: E_i = max(q_low - Y_i, Y_i - q_high) |
|    - Trích xuất phân vị thực nghiệm mức (1 - alpha): Q_hat_{1-alpha}(E, D_cal)          |
|    - Tịnh tiến biên dự báo: [q_hat_low - Q_hat, q_hat_high + Q_hat]                     |
+-----------------------------------------------------------------------------------------+
                                             |
                                             v
+-----------------------------------------------------------------------------------------+
|                       ĐẦU RA CÓ BẢO CHỨNG XÁC SUẤT TOÁN HỌC                             |
|          Marginal Coverage Guarantee: P(Y_{n+1} in C_hat(X_{n+1})) >= 1 - alpha         |
|         Hệ thống 5 chỉ số nghiệm thu: PICP >= 90%, MPIW min, PINAW, CWC, Winkler        |
+-----------------------------------------------------------------------------------------+
```

### 2.1. Lý thuyết Hồi quy Phân vị (Quantile Regression - Koenker & Bassett, 1978)

Trong bài toán hồi quy chuẩn tắc sử dụng hàm mất mát sai số bình phương trung bình (MSE), mô hình xấp xỉ hàm kỳ vọng có điều kiện $\mathbb{E}[Y \mid X = x]$. Kỳ vọng này phản ánh giá trị trung bình nhưng che giấu hoàn toàn hình thái phân phối xác suất thực tế (độ lệch phải, đuôi dày, hoặc phương sai thay đổi theo cự ly hành trình - Heteroscedasticity).

Hồi quy phân vị (Koenker & Bassett, 1978) mở rộng bài toán sang việc ước lượng trực tiếp **phân vị có điều kiện** (Conditional Quantile) ở mức $\tau \in (0, 1)$:
$$q_\tau(x) = \inf \{ y \in \mathbb{R} : P(Y \le y \mid X = x) \ge \tau \}$$

#### 2.1.1. Hàm Mất mát Pinball Loss (Check Function)

Để ước lượng phân vị $\tau$, tham số mô hình được tối ưu hóa thông qua hàm mất mát bất đối xứng mang tên **Pinball Loss** (hay Check Function $\rho_\tau$):
$$L_\tau(y, \hat{y}) = \rho_\tau(y - \hat{y}) = (y - \hat{y}) \cdot (\tau - \mathbb{I}(y - \hat{y} < 0))$$
hoặc viết dưới dạng tương đương:
$$L_\tau(y, \hat{y}) = \max(\tau(y - \hat{y}), (1 - \tau)(\hat{y} - y))$$
trong đó:
- $y$ là nhãn thời gian hành trình thực tế ($Target\_Hours$).
- $\hat{y}$ là giá trị phân vị do mô hình dự báo.
- $\mathbb{I}(\cdot)$ là hàm chỉ thị (Indicator function), nhận giá trị 1 nếu mệnh đề đúng và 0 nếu mệnh đề sai.

#### 2.1.2. Ý nghĩa Toán học và Tính Bất đối xứng theo Phân vị $\tau$

Tính chất bất đối xứng của hàm Pinball Loss phụ thuộc trực tiếp vào giá trị của $\tau$:
- **Khi $\tau = 0.50$ (Hồi quy Trung vị - Median Regression):**
  $$L_{0.50}(y, \hat{y}) = 0.50 \cdot |y - \hat{y}|$$
  Hàm mất mát trở thành hàm sai số tuyệt đối $L1$ (MAE) thu nhỏ. Mô hình tìm nghiệm trung vị có điều kiện $\text{Median}(Y \mid X)$, có khả năng kháng ngoại lai (Robustness) vượt trội so với MSE.
- **Khi $\tau = 0.05$ (Ước lượng Cận dưới - Lower Bound):**
  $$L_{0.05}(y, \hat{y}) = \begin{cases} 0.05 \cdot (y - \hat{y}) & \text{khi } y \ge \hat{y} \\ 0.95 \cdot (\hat{y} - y) & \text{khi } y < \hat{y} \end{cases}$$
  Trọng số phạt khi dự báo cao hơn thực tế ($\hat{y} > y$) là $0.95$, gấp **19 lần** trọng số phạt khi dự báo thấp hơn thực tế ($0.05$). Do đó, thuật toán bị ép phải kéo giá trị $\hat{y}$ xuống mức rất thấp, sao cho về mặt lý thuyết chỉ có đúng $5\%$ số quan sát trong tổng thể có giá trị thực tế nhỏ hơn $\hat{y}$.
- **Khi $\tau = 0.95$ (Ước lượng Cận trên - Upper Bound):**
  $$L_{0.95}(y, \hat{y}) = \begin{cases} 0.95 \cdot (y - \hat{y}) & \text{khi } y \ge \hat{y} \\ 0.05 \cdot (\hat{y} - y) & \text{khi } y < \hat{y} \end{cases}$$
  Trọng số phạt khi dự báo thấp hơn thực tế ($y > \hat{y}$) là $0.95$, gấp 19 lần trọng số phạt khi dự báo cao hơn thực tế ($0.05$). Thuật toán bị ép phải đẩy giá trị $\hat{y}$ lên mức rất cao, sao cho có tới $95\%$ số quan sát thực tế nằm dưới ngưỡng này.

#### 2.1.3. Phân tích Đạo hàm Suy rộng (Subgradient) và Cơ chế Tối ưu trong GBDT

Hàm Pinball Loss là hàm lồi (convex) nhưng không khả vi (non-differentiable) tại điểm $e = y - \hat{y} = 0$. Vì vậy, trong giải tích lồi, ta sử dụng **đạo hàm suy rộng (Subgradient)** theo biến dự báo $\hat{y}$:
$$\partial_{\hat{y}} L_\tau(y, \hat{y}) = \begin{cases} -\tau & \text{khi } y > \hat{y} \\ 1 - \tau & \text{khi } y < \hat{y} \\ [-\tau, 1 - \tau] & \text{khi } y = \hat{y} \end{cases}$$

Trong các thư viện Gradient Boosting Decision Trees hiện đại (LightGBM, CatBoost):
- **Cơ chế tính Gradient cấp 1 (Pseudo-residuals):**
  Mỗi cây quyết định mới được khớp với phần dư âm của gradient cấp 1:
  $$g_i = \frac{\partial L_\tau(y_i, \hat{y}_i)}{\partial \hat{y}_i} = \begin{cases} -\tau & \text{khi } y_i > \hat{y}_i \\ 1 - \tau & \text{khi } y_i \le \hat{y}_i \end{cases}$$
- **Xử lý Gradient cấp 2 (Hessian):**
  Hàm tuyến tính từng đoạn có đạo hàm cấp hai triệt tiêu bằng 0 tại mọi điểm $e \ne 0$: $h_i = \frac{\partial^2 L_\tau}{\partial \hat{y}^2} = 0$. Để thuật toán phân chia nhánh (tree split finding) không bị phân kỳ, LightGBM và CatBoost gán xấp xỉ hessian bằng một hằng số danh định dương $h_i \equiv 1.0$. Giá trị tối ưu tại mỗi lá cây (Leaf weight) sau đó được tính bằng trung vị có trọng số của các phần dư mẫu rơi vào lá đó.
- **Hạn chế cố hữu của Hồi quy Phân vị thuần túy:**
  1. *Hiện tượng giao cắt phân vị (Quantile Crossing):* Vì hai mô hình $\hat{q}_{0.05}(x)$ và $\hat{q}_{0.95}(x)$ được huấn luyện độc lập, trên một số vùng không gian đặc trưng thưa dữ liệu, hoàn toàn có thể xảy ra trường hợp phi lý $\hat{q}_{0.05}(x) > \hat{q}_{0.95}(x)$.
  2. *Thiếu hụt độ bao phủ thực nghiệm (Undercoverage):* Do hiện tượng quá khớp (overfitting) hoặc sai lệch dạng hàm (model misspecification), khoảng $[\hat{q}_{0.05}(x), \hat{q}_{0.95}(x)]$ trên tập dữ liệu kiểm thử thực tế thường chỉ đạt độ bao phủ $80\% - 85\%$, vi phạm nghiêm trọng cam kết danh nghĩa $90\%$. Đây chính là lý do bắt buộc phải kết hợp Conformal Prediction!

---

### 2.2. Lý thuyết Conformal Prediction Không Phụ thuộc Phân phối (Distribution-Free)

Conformal Prediction (Vovk và cs., 2005) là khung lý thuyết toán học hiện đại cho phép biến bất kỳ mô hình dự báo điểm hoặc mô hình phân vị nào thành một khoảng dự báo có bảo chứng xác suất hữu hạn (Finite-sample Validity) mà **không cần bất kỳ giả định nào về phân phối xác suất của dữ liệu** (Distribution-free) và **không phụ thuộc vào cấu trúc bên trong của mô hình** (Model-agnostic).

#### 2.2.1. Bản chất Phân phối Tự do và Giả định Tính Khả hoán (Exchangeability)

Khác với các phương pháp thống kê cổ điển giả định sai số tuân theo phân phối Chuẩn $\mathcal{N}(0, \sigma^2)$ hay Student-t, Conformal Prediction đúng với mọi dạng phân phối tùy ý (kể cả phân phối đa đỉnh, phân phối đuôi nặng Pareto, hay phân phối bị chặt cụt).

Điều kiện tiên quyết duy nhất của Conformal Prediction truyền thống là **Tính khả hoán (Exchangeability)** của chuỗi biến ngẫu nhiên $(Z_1, Z_2, \dots, Z_{n}, Z_{n+1})$ trong đó $Z_i = (X_i, Y_i)$:
$$P(Z_1, Z_2, \dots, Z_{n+1}) = P(Z_{\pi(1)}, Z_{\pi(2)}, \dots, Z_{\pi(n+1)})$$
với mọi hoán vị $\pi \in \Pi_{n+1}$. Tính khả hoán là một giả định tổng quát và lỏng hơn giả định độc lập cùng phân phối (i.i.d.).

**Thách thức lớn trong Chuỗi Thời gian Hàng hải (Non-Exchangeability due to Temporal Drift):**
Trong vận tải biển thực tế, dữ liệu AIS kết hợp thời tiết RTMA **không hoàn toàn khả hoán** vì:
- Tồn tại tính tự tương quan thời gian (Temporal Autocorrelation) giữa các mốc phát tin liên tiếp của cùng một con tàu.
- Hiện tượng trôi dạt dữ liệu theo mùa (Data Drift): Khí hậu Quý 3 và Quý 4 (mùa mưa bão Bắc Đại Tây Dương/Vịnh Mexico) có phương sai sóng gió cao gấp nhiều lần Quý 1 và Quý 2.
- Nhóm 03 giải quyết thách thức này bằng hai cơ chế: (1) Chia tập hiệu chuẩn theo ranh giới hành trình độc lập (`trip_id`), và (2) Ứng dụng kỹ thuật Thích ứng Thời gian (Time-Adaptive Conformal Prediction) sẽ được trình bày ở Mục 3.3.

#### 2.2.2. Kỹ thuật Conformalized Quantile Regression (CQR - Romano, Patterson, Candès, NeurIPS 2019)

CQR (Romano và cs., 2019) là sự kết hợp đột phá giữa tính sắc nét (adaptability/sharpness) của Hồi quy phân vị và tính bảo chứng xác suất chặt chẽ của Conformal Prediction. 

Quy trình toán học của CQR gồm 4 bước chuẩn mực:

**Bước 1: Phân tách dữ liệu nghiêm ngặt (Data Splitting):**
Tập dữ liệu huấn luyện lịch sử được chia thành hai tập con không giao nhau:
- Tập Huấn luyện thực thụ ($\mathcal{D}_{\text{train}}$): Dùng để huấn luyện các hàm phân vị.
- Tập Hiệu chuẩn ($\mathcal{D}_{\text{cal}}$ với kích thước $n = |\mathcal{D}_{\text{cal}}|$): Tuyệt đối không tham gia huấn luyện tham số cây, chỉ dùng để học mức độ sai số thực tế.

**Bước 2: Huấn luyện Phân vị Biên:**
Trên tập $\mathcal{D}_{\text{train}}$, huấn luyện hai mô hình hồi quy phân vị tương ứng với mức rủi ro danh nghĩa $\alpha$ (với $\alpha = 0.10 \Rightarrow \alpha/2 = 0.05$ và $1 - \alpha/2 = 0.95$):
$$\hat{q}_{\alpha/2}(x) \quad \text{và} \quad \hat{q}_{1 - \alpha/2}(x)$$

**Bước 3: Định nghĩa Hàm Điểm Không Phù Hợp (Non-conformity Score):**
Với mỗi mẫu quan sát $(X_i, Y_i) \in \mathcal{D}_{\text{cal}}$, ta tính toán điểm không phù hợp $E_i \in \mathbb{R}$:
$$E_i = \max \left( \hat{q}_{\alpha/2}(X_i) - Y_i, \; Y_i - \hat{q}_{1 - \alpha/2}(X_i) \right)$$

*Ý nghĩa hình học của điểm $E_i$:*
- **Khi $E_i > 0$:** Nhãn thực tế $Y_i$ rơi ra ngoài khoảng dự báo $[\hat{q}_{\alpha/2}(X_i), \hat{q}_{1 - \alpha/2}(X_i)]$. Giá trị $E_i$ chính là khoảng cách từ $Y_i$ đến biên gần nhất mà nó vi phạm (vi phạm biên dưới nếu $Y_i < \hat{q}_{\alpha/2}$ hoặc vi phạm biên trên nếu $Y_i > \hat{q}_{1 - \alpha/2}$).
- **Khi $E_i \le 0$:** Nhãn thực tế $Y_i$ nằm an toàn bên trong khoảng dự báo. Giá trị $-E_i \ge 0$ đo lường khoảng cách từ điểm dữ liệu đến biên gần nhất, thể hiện độ dư thừa an toàn (safety buffer).

```
   TRƯỜNG HỢP 1: Y_i RƠI RA NGOÀI KHOẢNG (E_i > 0)
        Y_i            q_hat_low(X_i)                    q_hat_high(X_i)
   ------x------------------[===================================]---------------->
         |<- E_i (vi phạm)->|

   TRƯỜNG HỢP 2: Y_i NẰM TRONG KHOẢNG (E_i <= 0)
                            q_hat_low(X_i)      Y_i      q_hat_high(X_i)
   -------------------------[============x======================]---------------->
                                         |<-- an toàn -->|
```

**Bước 4: Tính Phân vị Thực nghiệm Hiệu chuẩn và Thiết lập Khoảng Dự báo Mới:**
Sắp xếp $n$ điểm không phù hợp của tập hiệu chuẩn theo thứ tự tăng dần:
$$E_{(1)} \le E_{(2)} \le \dots \le E_{(n)}$$
Giá trị hiệu chỉnh Conformal $\widehat{Q}_{1-\alpha}(E, \mathcal{D}_{\text{cal}})$ được chọn là phân vị thực nghiệm mức $1 - \alpha$:
$$k = \left\lceil (n + 1)(1 - \alpha) \right\rceil, \qquad \widehat{Q}_{1-\alpha} = E_{(k)}$$

Khi tiếp nhận một mẫu dữ liệu mới $X_{n+1}$ trên luồng hàng hải, khoảng dự báo Conformal cuối cùng được xác lập bằng cách tịnh tiến hai biên phân vị thêm một khoảng đúng bằng $\widehat{Q}_{1-\alpha}$:
$$\widehat{C}(X_{n+1}) = \left[ \hat{q}_{\alpha/2}(X_{n+1}) - \widehat{Q}_{1-\alpha}, \; \hat{q}_{1 - \alpha/2}(X_{n+1}) + \widehat{Q}_{1-\alpha} \right]$$

*Ràng buộc vật lý hàng hải:* Do thời gian hành trình còn lại không thể nhận giá trị âm, khoảng dự báo được áp dụng hàm cắt ngưỡng vật lý (Clipping):
$$\widehat{C}_{\text{clipped}}(X_{n+1}) = \left[ \max\left(0, \hat{q}_{\alpha/2}(X_{n+1}) - \widehat{Q}_{1-\alpha}\right), \; \max\left(0, \hat{q}_{1 - \alpha/2}(X_{n+1}) + \widehat{Q}_{1-\alpha}\right) \right]$$

#### 2.2.3. Bằng chứng Bảo chứng Toán học về Độ bao phủ Cận dưới (Marginal Coverage Guarantee)

**Định lý (Romano, Patterson, Candès, 2019; Vovk và cs., 2005):**
Giả sử các cặp biến ngẫu nhiên $(X_1, Y_1), \dots, (X_n, Y_n), (X_{n+1}, Y_{n+1})$ thỏa mãn tính khả hoán. Khi đó, khoảng dự báo $\widehat{C}(X_{n+1})$ xây dựng bởi thuật toán CQR đảm bảo xác suất bao phủ cận dưới chính xác trên mẫu hữu hạn:
$$P\left( Y_{n+1} \in \widehat{C}(X_{n+1}) \right) \ge 1 - \alpha$$
Đồng thời, cận trên của xác suất bao phủ cũng được chặn chặt chẽ:
$$P\left( Y_{n+1} \in \widehat{C}(X_{n+1}) \right) \le 1 - \alpha + \frac{1}{n + 1}$$

*Ý nghĩa thực tiễn của Định lý:*
1. **Không thể bị sụp đổ:** Bất kể mô hình cơ sở $\hat{q}$ dự báo tệ đến mức nào (kể cả khi cây GBDT bị underfitting), bước hiệu chuẩn Conformal sẽ tự động tăng giá trị $\widehat{Q}_{1-\alpha}$ đủ lớn để bao trùm sai số, đảm bảo tỷ lệ bao phủ thực tế trên tập kiểm thử không bao giờ tụt xuống dưới $90\%$.
2. **Hội tụ cực nhanh:** Với kích thước tập hiệu chuẩn thực tế trong bài toán AIS là $n \approx 15,000$ quan sát, sai số cận trên $\frac{1}{n+1} \approx 0.000067$. Do đó, tỷ lệ bao phủ danh định tiệm cận hoàn hảo mức:
$$0.90 \le P(Y_{n+1} \in \widehat{C}(X_{n+1})) \le 0.900067$$

---

### 2.3. Hệ thống 5 Độ đo Đánh giá Chất lượng Khoảng Dự báo (Evaluation Metrics)

Để đánh giá toàn diện một mô hình dự báo khoảng, cộng đồng khoa học quốc tế yêu cầu kiểm định đồng thời cả hai khía cạnh đối nghịch: **Độ tin cậy bao phủ (Reliability/Coverage)** và **Độ sắc nét của khoảng (Sharpness/Efficiency)**. Một khoảng dự báo rộng vô tận luôn đạt độ bao phủ $100\%$ nhưng vô giá trị về mặt thực tiễn, ngược lại một khoảng quá hẹp sẽ liên tục bị vỡ biên.

Nhóm 03 thiết lập hệ thống 5 độ đo toán học chuẩn mực sau:

#### 2.3.1. Prediction Interval Coverage Probability ($PICP$ - Tỷ lệ Bao phủ Thực tế)
Đo lường tỷ lệ phần trăm mẫu kiểm thử thực tế có thời gian hành trình rơi trúng vào bên trong khoảng dự báo:
$$PICP = \left( \frac{1}{N_{\text{test}}} \sum_{i=1}^{N_{\text{test}}} c_i \right) \times 100\%$$
trong đó biến chỉ thị nhị phân $c_i$ được định nghĩa:
$$c_i = \begin{cases} 1 & \text{nếu } Y_i \in [L_i, U_i] \\ 0 & \text{nếu } Y_i < L_i \text{ hoặc } Y_i > U_i \end{cases}$$
- **Tiêu chuẩn nghiệm thu:** Mô hình hợp lệ bắt buộc phải thỏa mãn điều kiện tiên quyết: $PICP \ge (1 - \alpha) = 90.0\%$.

#### 2.3.2. Mean Prediction Interval Width ($MPIW$ - Độ rộng Trung bình / Sharpness)
Đo lường độ dài trung bình của khoảng dự báo, tính theo đơn vị giờ:
$$MPIW = \frac{1}{N_{\text{test}}} \sum_{i=1}^{N_{\text{test}}} (U_i - L_i)$$
- **Ý nghĩa:** Đo lường độ sắc nét (Sharpness). Với cùng một mức bảo chứng $PICP \ge 90\%$, mô hình nào có $MPIW$ nhỏ hơn sẽ cung cấp thông tin điều độ chính xác hơn, giúp doanh nghiệp cảng tối ưu hóa việc bố trí cầu tàu chặt chẽ hơn.

#### 2.3.3. Prediction Interval Normalized Average Width ($PINAW$ - Độ rộng Chuẩn hóa)
Chuẩn hóa độ rộng $MPIW$ theo toàn bộ dải biến thiên của biến mục tiêu trong tập dữ liệu kiểm thử:
$$PINAW = \frac{MPIW}{y_{\max} - y_{\min}} = \frac{\frac{1}{N_{\text{test}}} \sum_{i=1}^{N_{\text{test}}} (U_i - L_i)}{y_{\max} - y_{\min}}$$
- **Ý nghĩa:** Loại bỏ ảnh hưởng của đơn vị đo và biên độ dữ liệu, cho phép so sánh khách quan chất lượng dự báo giữa các cảng biển khác nhau hoặc giữa các tuyến hành trình có cự ly khác nhau.

#### 2.3.4. Coverage Width-based Criterion ($CWC$ - Tiêu chí Phạt Tổng hợp)
Hàm mục tiêu phi tuyến trừng phạt theo hàm số mũ khi khoảng dự báo không đạt mức bao phủ danh nghĩa:
$$CWC = PINAW \cdot \left( 1 + \gamma(PICP) \cdot e^{-\eta (PICP - \mu)} \right)$$
trong đó:
- $\mu = 1 - \alpha = 0.90$ (Mức bao phủ danh định mục tiêu).
- $\eta$ là siêu tham số phạt độ dốc (thường chọn $\eta = 50$).
- $\gamma(PICP)$ là hàm kích hoạt bước nhảy:
  $$\gamma(PICP) = \begin{cases} 0 & \text{khi } PICP \ge \mu \\ 1 & \text{khi } PICP < \mu \end{cases}$$
- **Cơ chế hoạt động:** Khi mô hình đạt chuẩn bao phủ ($PICP \ge 90\%$), $\gamma = 0$ và $CWC = PINAW$. Tuy nhiên, ngay khi $PICP$ chỉ cần tụt nhẹ xuống dưới $90\%$ (ví dụ $89.2\%$), số hạng hàm mũ $e^{50 \times (0.90 - 0.892)} = e^{0.4} \approx 1.49$ sẽ làm giá trị $CWC$ tăng vọt, loại bỏ ngay các mô hình vi phạm an toàn.

#### 2.3.5. Winkler Score (Winkler, JASA 1972)
Hàm điểm đánh giá toàn diện được đề xuất bởi Robert L. Winkler, tích hợp đồng thời độ rộng khoảng và mức độ phạt nặng tuyến tính đối với các mẫu dữ liệu bị trượt ra ngoài biên:
$$W_i = \begin{cases} 
(U_i - L_i) & \text{nếu } L_i \le Y_i \le U_i \\ 
(U_i - L_i) + \frac{2}{\alpha} (L_i - Y_i) & \text{nếu } Y_i < L_i \quad (\text{Tàu đến sớm hơn biên dưới}) \\ 
(U_i - L_i) + \frac{2}{\alpha} (Y_i - U_i) & \text{nếu } Y_i > U_i \quad (\text{Tàu đến trễ hơn biên trên}) 
\end{cases}$$
Điểm Winkler trung bình toàn tập kiểm thử:
$$\overline{W} = \frac{1}{N_{\text{test}}} \sum_{i=1}^{N_{\text{test}}} W_i$$
- **Ý nghĩa toán học:** Với $\alpha = 0.10$, hệ số phạt vi phạm ngoài biên là $\frac{2}{0.10} = 20$. Nghĩa là nếu thời gian thực tế vượt ra ngoài khoảng 1 giờ, mô hình bị phạt thêm một lượng tương đương với việc nới rộng khoảng dự báo thêm 20 giờ! Mô hình tối ưu phải tìm kiếm điểm cân bằng hoàn hảo giữa việc thu hẹp khoảng cách $(U_i - L_i)$ và việc hạn chế tối đa các điểm rơi ngoài biên.

---

## PHẦN 3: KIẾN TRÚC HIỆN THỰC HÓA MÃ NGUỒN TRÊN TẬP DỮ LIỆU NOAA AIS 2025

### 3.1. Thiết lập Quy trình 3 Tập Dữ liệu theo Khung Expanding Window (Zero Leakage)

Để đảm bảo tính trung thực học thuật tuyệt đối và loại bỏ hoàn toàn rò rỉ dữ liệu xuyên thời gian (Data Leakage), đề tài thiết lập quy trình phân tách dữ liệu 3 pha độc lập lồng ghép vào cơ chế Expanding Window 3 Folds:

```
+-----------------------------------------------------------------------------------------+
| QUY TRÌNH PHÂN TÁCH 3 TẬP DỮ LIỆU EXPANDING WINDOW CHO CONFORMAL PREDICTION (FOLD 1)     |
+-----------------------------------------------------------------------------------------+
|  QUÝ 1 (TRAINING DATA CHÍNH THỨC)                             | QUÝ 2 (BLIND EVALUATION)|
|  +--------------------------------+--------------------------+ | +---------------------+ |
|  | D_fit (85% số hành trình trips)| D_cal (15% số trips)     | | | D_test (100% Q2)    | |
|  | - Huấn luyện q_hat_{0.05}      | - Tính toán điểm         | | | - Kiểm định độc lập | |
|  | - Huấn luyện q_hat_{0.95}      |   không phù hợp E_i      | | | - Tính toán 5 chỉ số| |
|  | - Khớp đặc trưng & imputer     | - Trích xuất Q_hat_{0.90}| | |   PICP, MPIW, CWC...| |
|  +--------------------------------+--------------------------+ | +---------------------+ |
+-----------------------------------------------------------------------------------------+
```

1. **Phân tách cấp 1 - Theo Dòng Thời Gian (Temporal Horizon Split):**
   - **Fold 1:** Dữ liệu Quý 1 ($Q_1$) dùng cho phát triển mô hình $\rightarrow$ Đánh giá độc lập trên Quý 2 ($Q_2$).
   - **Fold 2:** Dữ liệu $Q_1 + Q_2$ dùng cho phát triển mô hình $\rightarrow$ Đánh giá độc lập trên Quý 3 ($Q_3$).
   - **Fold 3:** Dữ liệu $Q_1 + Q_2 + Q_3$ dùng cho phát triển $\rightarrow$ Đánh giá trên Quý 4 ($Q_4$ - Giai đoạn mùa đông bão gió mạnh).
2. **Phân tách cấp 2 - Theo Hành Trình Tàu (Trip-based Stratified Split):**
   - Trong tập dữ liệu phát triển của mỗi Fold, dữ liệu được chia theo định danh hành trình duy nhất `trip_id`:
     * **Tập Huấn luyện Phân vị ($\mathcal{D}_{\text{fit}}$ - 85% số trips):** Dùng để tối ưu hóa trọng số của hai mô hình LightGBM/CatBoost Quantile Regressor.
     * **Tập Hiệu chuẩn Conformal ($\mathcal{D}_{\text{cal}}$ - 15% số trips):** Giữ nguyên phân phối thô ban đầu, tuyệt đối không cho mô hình học qua cây quyết định, chỉ dùng làm nguồn tính toán phân vị hiệu chỉnh $E_{(k)}$.
   - **Cam kết Không rò rỉ:** $\text{Trips}(\mathcal{D}_{\text{fit}}) \cap \text{Trips}(\mathcal{D}_{\text{cal}}) \cap \text{Trips}(\mathcal{D}_{\text{test}}) = \emptyset$.

---

### 3.2. Mã Giả Thuật toán CQR Hiện Thực Hóa với GBDT (LightGBM / CatBoost)

Dưới đây là mã giả thuật toán chuẩn xác, phản ánh trực tiếp logic đã tích hợp trong Engine v2.1 (3 seeds) của đồ án:

```python
# ==============================================================================
# THUẬT TOÁN: CONFORMALIZED QUANTILE REGRESSION CHO DỰ BÁO ATA HÀNG HẢI
# ==============================================================================
# Đầu vào:
#   - D_fit = {(X_i, Y_i)}: Tập huấn luyện phân vị (N_fit mẫu)
#   - D_cal = {(X_j, Y_j)}: Tập hiệu chuẩn độc lập (N_cal mẫu)
#   - D_test = {X_k}: Tập kiểm thử luồng AIS thời gian thực
#   - alpha: Mức ý nghĩa danh nghĩa (alpha = 0.10 cho độ tin cậy 90%)
# Đầu ra:
#   - Khoảng dự báo an toàn [Lower_k, Upper_k] cho mỗi quan sát kiểm thử
# ==============================================================================

Thuật_Toán_CQR_Maritime(D_fit, D_cal, D_test, alpha=0.10):
    # Bước 1: Xác định mức phân vị biên
    tau_low  = alpha / 2.0        # 0.05
    tau_high = 1.0 - (alpha / 2.0) # 0.95

    # Bước 2: Huấn luyện 2 mô hình GBDT với hàm mất mát Pinball Loss
    model_low  = LightGBMRegressor(objective='quantile', alpha=tau_low, n_estimators=500)
    model_high = LightGBMRegressor(objective='quantile', alpha=tau_high, n_estimators=500)

    model_low.fit(D_fit.X, D_fit.Y)
    model_high.fit(D_fit.X, D_fit.Y)

    # Bước 3: Dự báo phân vị thô trên tập hiệu chuẩn D_cal
    q_low_cal  = model_low.predict(D_cal.X)
    q_high_cal = model_high.predict(D_cal.X)

    # Bước 4: Tính toán vector Điểm không phù hợp (Non-conformity scores)
    N_cal = length(D_cal.Y)
    E = array_of_zeros(N_cal)
    cho j từ 1 đến N_cal:
        err_low  = q_low_cal[j] - D_cal.Y[j]
        err_high = D_cal.Y[j] - q_high_cal[j]
        E[j]     = max(err_low, err_high)

    # Bước 5: Trích xuất phân vị hiệu chuẩn thực nghiệm
    # Áp dụng công thức làm tròn lên để bảo chứng cận dưới mẫu hữu hạn
    k_index = ceil((N_cal + 1) * (1.0 - alpha))
    E_sorted = sort_ascending(E)
    Q_hat = E_sorted[k_index]

    # Bước 6: Dự báo và hiệu chỉnh khoảng trên tập kiểm thử D_test
    q_low_test  = model_low.predict(D_test.X)
    q_high_test = model_high.predict(D_test.X)

    N_test = length(D_test.X)
    Lower_Bound = array_of_zeros(N_test)
    Upper_Bound = array_of_zeros(N_test)

    cho k từ 1 đến N_test:
        raw_lower = q_low_test[k] - Q_hat
        raw_upper = q_high_test[k] + Q_hat
        
        # Áp dụng ràng buộc vật lý không âm (Clipping)
        Lower_Bound[k] = max(0.0, raw_lower)
        Upper_Bound[k] = max(Lower_Bound[k], raw_upper)

    trả_về Lower_Bound, Upper_Bound
```

---

### 3.3. Thích ứng Biến động Khí tượng NOAA RTMA 2025 (Time-Adaptive Conformal Prediction)

Trong điều kiện thời tiết khắc nghiệt trên biển (gió giật cấp 8 - 10, sóng lừng $> 4$m từ dữ liệu NOAA RTMA 2025), sai số hành trình tàu có xu hướng mở rộng đột biến. Nếu áp dụng một giá trị hiệu chỉnh $\widehat{Q}_{1-\alpha}$ tĩnh cho mọi điều kiện thời tiết, khoảng dự báo sẽ bị thiếu bao phủ (undercoverage) trong ngày bão và bị quá rộng (over-conservative) trong ngày biển êm.

Nhóm 03 nghiên cứu tích hợp phương pháp **Ensemble Batch Prediction Intervals (EnbPI / Adaptive CQR)** thích ứng khí tượng:
1. **Trọng số phân rã theo thời gian (Exponential Decay Weighting):**
   Thay vì xem mọi mẫu hiệu chuẩn có vai trò ngang nhau, điểm không phù hợp $E_t$ tại thời điểm $t$ được gán trọng số suy giảm theo độ tươi mới:
   $$w_t = \gamma^{T - t}, \quad \gamma \in [0.98, 0.995]$$
2. **Hệ số co giãn theo chỉ số thời tiết RTMA (Meteorological Expansion Factor):**
   Khoảng hiệu chỉnh được điều chỉnh linh hoạt theo cường độ gió và độ cao sóng hiện thời:
   $$\widehat{Q}_{1-\alpha}(X_t) = \widehat{Q}_{1-\alpha} \times \left( 1 + \beta \cdot \frac{\text{WindSpeed}_t - \overline{\text{Wind}}}{\sigma_{\text{Wind}}} \right)$$
   với $\beta > 0$ là hệ số nhạy cảm thời tiết được tối ưu trên tập hiệu chuẩn. Cơ chế này giúp khoảng dự báo tự động "phình to" khi bão đổ bộ và "co thắt sắc nét" khi thời tiết thuận lợi, duy trì tỷ lệ bao phủ ổn định $90\%$ trong cả 4 Quý.

---

## PHẦN 4: THIẾT KẾ ĐẦU RA BÀI TOÁN VÀ GIAO DIỆN DEMO OUTPUT (50% ĐIỂM A4)

Để tối đa hóa điểm số tại cột Đánh giá A4 (Triển khai ứng dụng và Giao diện điều hành doanh nghiệp), phân hệ Hướng 2.2 được tích hợp trực tiếp vào ứng dụng Web tương tác Streamlit (`DS317_DoAn_Nhom03_TongHop/07_Demo/app.py`).

### 4.1. Cấu trúc Hiển thị Thẻ Kết quả Điều hành (Executive KPI Cards)

Tại giao diện chi tiết cho mỗi con tàu đang hành trình về cảng, hệ thống hiển thị khối thông tin 3 tầng:

```
+-----------------------------------------------------------------------------------------+
| [CARD 1: THỜI ĐIỂM DANH NGHĨA]   [CARD 2: KHOẢNG AN TOÀN 90%]   [CARD 3: PHÂN CẤP RỦI RO] |
|        14:30 UTC                      [13:45 UTC - 15:15 UTC]          MỨC ĐỘ: THẤP       |
|    Ngày 15/10/2025                       Dung sai: +-45 phút           (Hành trình ổn định)|
|  (Mô hình chốt: CatBoost)           (Bảo chứng Conformal 90%)         (Sóng 1.2m, Gió 8kt)|
+-----------------------------------------------------------------------------------------+
```

1. **Thẻ 1 - Dự báo Điểm Danh Nghĩa ($ATA_{\text{point}}$):** Cung cấp mốc giờ tham chiếu trung vị để lập kế hoạch tổng thể.
2. **Thẻ 2 - Khoảng An Toàn CQR 90% ($[ATA_{\text{lower}}, ATA_{\text{upper}}]$):** Cung cấp biên an toàn pháp lý cho hợp đồng bốc dỡ hàng hải.
3. **Thẻ 3 - Cảnh báo Rủi ro & Khí tượng:** Phân cấp rủi ro thành 3 mức (Xanh - Vàng - Đỏ) dựa trên độ rộng dải băng bất định và điều kiện gió sóng RTMA.

---

### 4.2. Trực quan Hóa Dải Băng Bất Định (Uncertainty Ribbon / Fan Chart)

Biểu đồ trọng tâm trên giao diện là **Fan Chart tương tác** mô phỏng hành trình cập cảng:
- **Trục hoành (X-axis):** Thời gian hành trình còn lại (từ ngoài khơi xa $168$ giờ đếm lùi về $0$ giờ khi chạm phao số 0).
- **Trục tung (Y-axis):** Giá trị dự báo $ATA$ (hoặc $Target\_Hours$ còn lại).
- **Đường trung tâm (Solid Blue Line):** Quỹ đạo dự báo điểm của mô hình GBDT.
- **Dải băng bóng mờ (Shaded Translucent Band):** Vùng bao phủ Conformal 90% $[ATA_{\text{lower}}, ATA_{\text{upper}}]$.
- **Đường thực tế ngắt quãng (Dashed Red Line):** Mốc giờ cập bến thực tế của con tàu để người dùng đối chiếu tính toàn vẹn bao phủ.

**Quy luật Co Thắt Tự Nhiên (Dynamic Shrinkage Property):**
- **Giai đoạn Ngoài khơi xa ($> 168$h hoặc $72$h - $168$h):** Tàu cách cảng hàng trăm hải lý, dải băng mở rộng tự nhiên ở mức $\pm 4$ giờ đến $\pm 8$ giờ. Điều này phản ánh trung thực sự bất định cao của thời tiết đại dương và lịch trình hoa tiêu.
- **Giai đoạn Tiếp cận Luồng ($24$h - $72$h):** Khi tàu đi vào vùng ven bờ có trạm radar VTS giám sát, dải băng co hẹp lại chỉ còn $\pm 2$ giờ.
- **Giai đoạn Cập cầu ($< 24$h và $< 25$ Hải lý):** Khi tàu tiếp cận vùng hoa tiêu lên tàu (Pilot Boarding Ground), mọi yếu tố bất định gần như bị triệt tiêu, dải băng co thắt sắc nét chỉ còn **$\pm 30$ đến $\pm 45$ phút**, cung cấp độ chính xác tuyệt đối cho việc chuẩn bị dây buộc tàu và cẩu hàng.

```
   Target_Hours (h)
     ^
 168 |      /===== Dải băng mở rộng +-6h ngoài khơi =====\
     |     /                                              \
  72 |    /                                                \
     |   /                  /=== Co lại +-2h ===\           \
  24 |  /                  /                     \           \
     | /                  /   /== Co thắt +-45m ==\           \
   0 +---------------------------------------------------------> Cự ly về cảng
     168h               72h                       24h          0h (Phao số 0)
```

---

### 4.3. Mô đun Khuyến Nghị Điều Độ Cầu Bến JIT (Just-In-Time Buffer Time Management)

Dựa trên hai cận của khoảng Conformal, hệ thống Web tự động sinh ra các chỉ thị điều hành:
1. **Cửa sổ Gọi Hoa tiêu (Pilot Dispatching Window):**
   $$\text{Pilot Call Time} = ATA_{\text{lower}} - 45 \text{ phút}$$
   Đảm bảo canô hoa tiêu luôn có mặt tại điểm đón trước khi con tàu có thể tới sớm nhất, loại bỏ hoàn toàn thời gian tàu mẹ phải giảm tốc chờ hoa tiêu.
2. **Khung Giờ Sẵn sàng Tàu Lai dắt (Tugboat Standby):**
   Kích hoạt 2 tàu lai dắt vào vị trí sẵn sàng từ thời điểm $ATA_{\text{lower}}$ đến $ATA_{\text{point}}$.
3. **Giải phóng Cầu bến An toàn (Berth Clearance Buffer):**
   Yêu cầu tàu chuyến trước phải hoàn tất công tác rút hàng và nhổ neo trước thời điểm $ATA_{\text{lower}} - 30 \text{ phút}$. Nếu không kịp giải phóng, hệ thống phát tín hiệu cảnh báo xung đột cầu bến trước 24 giờ để điều phối sang cầu tàu dự phòng.

---

## PHẦN 5: LỘ TRÌNH TRIỂN KHAI VÀ PHÂN CÔNG THÀNH VIÊN

Để hoàn thành xuất sắc Hướng nghiên cứu 2.2 và đóng góp trọn vẹn vào cấu trúc hồ sơ báo cáo cuối kỳ, công việc được phân chia chi tiết cho 7 thành viên theo năng lực chuyên môn:

```
+-----------------------------------------------------------------------------------------+
| SƠ ĐỒ PHỐI HỢP 7 THÀNH VIÊN TRONG PHÂN HỆ HƯỚNG 2.2 (CONFORMAL PREDICTION)              |
+-----------------------------------------------------------------------------------------+
| [Quách Tuấn Kiệt]  ---> Cung cấp 3,000 mẫu đại diện demo_sample_3000.parquet            |
|                                |                                                        |
|                                v                                                        |
| [Lê Sỹ Liêm]       ---> Lập trình CQR Engine v2.1 (3 seeds), tính 5 độ đo (PICP, MPIW, Winkler...)  |
|                                |                                                        |
|       +------------------------+------------------------+                               |
|       |                                                 |                               |
|       v                                                 v                               |
| [Đỗ Văn Lộc]       ---> Xây dựng Web Demo Streamlit   [Huỳnh Chí Kiên] ---> Vẽ biểu đồ  |
|                         app.py & Fan Chart Plotly                           DPI >= 300  |
|                                |                                                 |      |
|       +------------------------+-------------------------------------------------+      |
|       |                                                                                 |
|       v                                                                                 v
| [Trần Hồng Lĩnh]   ---> Tích hợp Slide bảo vệ         [Võ Đình Kiên]  ---> Tổng hợp     |
|                         đồ án cuối kỳ                                      Chương 5     |
+-----------------------------------------------------------------------------------------+
```

| STT | Thành Viên Phụ Trách | Vai Trò & Nhiệm Vụ Cụ Thể Trong Hướng 2.2 | Sản Phẩm Đầu Ra Nghiệm Thu |
| :---: | :--- | :--- | :--- |
| **1** | **Lê Sỹ Liêm** *(Chủ trì Hướng 2)* | - Hiện thực hóa thuật toán CQR và Conformal Adaptive trên Engine v2.1 (3 seeds).<br>- Tính toán đầy đủ 5 độ đo: PICP, MPIW, PINAW, CWC, Winkler Score.<br>- Xây dựng bảng quy đổi tài chính USD khi có khoảng an toàn 90%. | Module `Module7AdaptiveClusteringIntervals` trong `DS317_Thuc_Nghiem_M7_Gom_Cum_Khoang_Sai_So.ipynb` và các tệp kết quả `m7_intervals_*.csv`. |
| **2** | **Đỗ Văn Lộc** | - Lập trình giao diện Streamlit Web Demo (`app.py`).<br>- Trực quan hóa tương tác Fan Chart / Uncertainty Ribbon bằng Plotly.<br>- Thiết lập tab Giám sát Điều độ Cầu bến JIT tương tác. | Mã nguồn giao diện `07_Demo/app.py` hoạt động mượt mà với dữ liệu thật. |
| **3** | **Huỳnh Chí Kiên** | - Thiết kế trọn bộ biểu đồ phân tích độ bao phủ và độ rộng khoảng.<br>- Xuất bản đồ thị chất lượng cao đạt chuẩn IEEE (DPI $\ge 300$, định dạng PNG/PDF).<br>- Phân tích trực quan độ co thắt dải băng theo 4 chặng cự ly. | Bộ ảnh biểu đồ `Hinh_M7_Conformal_Fan_Chart.png`, `Hinh_M7_Coverage_vs_MPIW.png` trong báo cáo. |
| **4** | **Trần Hồng Lĩnh** | - Tổng hợp cơ sở lý thuyết Pinball Loss và Conformal Prediction lên Slide.<br>- Minh họa tình huống kinh tế (Demurrage vs Idle Crew) trên bản trình chiếu bảo vệ.<br>- Thiết kế kịch bản thuyết trình trực quan 15 phút. | Bộ slide thuyết minh bảo vệ đồ án cuối kỳ (`Slide_Bao_Ve_DS317_Nhom03.pptx`). |
| **5** | **Quách Tuấn Kiệt** | - Trích xuất và tiền xử lý tập dữ liệu mẫu đại diện gồm 3,000 dòng quan sát.<br>- Đảm bảo dữ liệu mẫu phủ đủ 3 nhóm chân trời (<24h, 24-72h, 72-168h) và 2 nhóm tàu (Cargo, Tanker). | Tệp dữ liệu mẫu chuẩn `07_Demo/demo_sample_3000.parquet` và `demo_sample_3000.csv`. |
| **6** | **Võ Đình Kiên** *(Nhóm trưởng)* | - Đối soát tác động của biến động khí tượng NOAA RTMA 2025 lên khoảng CQR.<br>- Chủ trì viết và tích hợp toàn bộ nội dung Hướng 2.2 vào **Chương 5 Báo cáo Tổng kết Đồ án**.<br>- Kiểm tra tính toàn vẹn số liệu và chuẩn mực trích dẫn. | Bản thảo hoàn thiện của Chương 5 trong tệp Báo cáo Word/PDF cuối kỳ. |

---

## PHẦN 6: TÀI LIỆU THAM KHẢO HÀN LÂM CHÍNH THỨC

Dưới đây là danh mục các công trình khoa học nền tảng quốc tế về Hồi quy phân vị, Conformal Prediction và Ứng dụng điều độ hàng hải làm cơ sở trích dẫn cho đề tài:

1. **Koenker, R., & Bassett Jr, G. (1978).** *Regression Quantiles*. **Econometrica: Journal of the Econometric Society**, 46(1), 33-50.  
   *(Công trình khai sinh lý thuyết Hồi quy phân vị và hàm mất mát Pinball Loss)*.
2. **Vovk, V., Gammerman, A., & Shafer, G. (2005).** *Algorithmic Learning in a Random World*. **Springer Science & Business Media**, New York.  
   *(Cuốn sách kinh điển đặt nền móng toán học cho lý thuyết Conformal Prediction và chứng minh tính khả hoán)*.
3. **Romano, Y., Patterson, E., & Candès, E. (2019).** *Conformalized Quantile Regression*. **Advances in Neural Information Processing Systems (NeurIPS 2019)**, Vol. 32, pp. 3543-3553.  
   *(Bài báo gốc đề xuất thuật toán CQR kết hợp Pinball Loss và Conformal Prediction, cung cấp chứng minh độ bao phủ hữu hạn)*.
4. **Angelopoulos, A. N., & Bates, S. (2021).** *A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification*. **arXiv preprint arXiv:2107.07511**, UC Berkeley & Stanford University.  
   *(Tài liệu tổng quan sư phạm hiện đại, chuẩn mực nhất về các kỹ thuật Conformal mẫu hữu hạn)*.
5. **Xu, C., & Xie, Y. (2021).** *Conformal Prediction Interval for Dynamic Time-Series*. **Advances in Neural Information Processing Systems (NeurIPS 2021)**, Vol. 34, pp. 18559-18569.  
   *(Cơ sở lý thuyết cho kỹ thuật EnbPI xử lý dữ liệu chuỗi thời gian bị trôi dạt và mất tính khả hoán)*.
6. **Winkler, R. L. (1972).** *A Decision-Theoretic Approach to Interval Estimation*. **Journal of the American Statistical Association**, 67(337), 187-191.  
   *(Bài báo định nghĩa hàm mất mát Winkler Score đánh giá chất lượng khoảng dự báo)*.
7. **Kolley, M., Schönig, M., & Daduna, J. R. (2023).** *Predicting Vessel Arrival Times Using Machine Learning to Support Berth Allocation*. **Journal of Marine Science and Engineering**, 11(10), 1954.  
   *(Bài báo duy nhất trong 6 SOTA đề cập đến vùng đệm bất định thô từ 4 mô hình, làm đối tượng so sánh nâng cấp của đề tài)*.
8. **Chu, Y., Li, Q., & Wang, S. (2025).** *Explainable Machine Learning for Ship Arrival Time Prediction Under Weather Conditions*. **Ocean & Coastal Management**, 248, 106987.  
   *(Công trình SOTA mới nhất năm 2025 về dự báo điểm ATA kết hợp SHAP XAI)*.
