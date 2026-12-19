# Chương 1: Tổng quan đề tài

- **Học phần:** DS317 - Khai phá dữ liệu trong doanh nghiệp (Lớp `DS317.R11` - Nhóm `03`)
- **Thành viên phụ trách:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Chuẩn cấu trúc:** Bám sát `DS317_Huong_dan_DO_AN_MON_HOC.pdf` (không đưa mục Tổng quan nghiên cứu SOTA 1.4 vào Chương 1; phần SOTA được trình bày tại Chương 2).
- **Quy chuẩn số liệu:** Đối chiếu theo `Báo cáo kiểm toán số liệu thiếu và bất đồng bộ.md`, `benchmark_5horizons_mean_std.csv` và `m7_plus_summary_12strata.csv` (chuẩn thực nghiệm 3 Seeds `[42, 100, 999]`, sử dụng dấu `-` ASCII chuẩn).

---

## 1.1. Bối cảnh và Bài toán doanh nghiệp

### 1.1.1. Bối cảnh vận hành cảng biển và bất cập của ETA tự khai báo
Trong chuỗi cung ứng hàng hải toàn cầu, việc điều phối cầu bến (berth allocation), sắp xếp đội tàu lai dắt (tugboat), hoa tiêu hàng hải (pilotage) và tổ công nhân bốc xếp cầu tàu phụ thuộc trực tiếp vào thời điểm tàu cập bến dự kiến (Estimated Time of Arrival - ETA). Theo quy chuẩn vận hành cảng biển quốc tế (chuẩn IMO Just-In-Time Arrival và thỏa ước lao động cảng Bờ Tây Hoa Kỳ ILWU/PMA), cảng cần chốt kế hoạch cầu bến sơ bộ trước `-48` giờ, chốt phân ca công nhân bốc xếp trong khung `[0, 24]` giờ và điều động hoa tiêu - tàu lai dắt trước `-3` giờ.

Tuy nhiên, nguồn thông tin ETA truyền thống từ thông điệp AIS (Automatic Identification System) do thủy thủ đoàn tự nhập thủ công thường tồn tại độ trễ cập nhật cao, sai số lớn do ảnh hưởng bởi gió bão ngoài khơi, hải lưu và tình trạng tắc nghẽn luồng vào cảng. Khi dự báo bị lệch, doanh nghiệp khai thác cảng phải gánh chịu đồng thời hai nhóm thiệt hại bất đối xứng:
1. **Dự báo sớm (tàu đến muộn hơn dự kiến - `Pred < Actual`):** Cầu bến bị phong tỏa bỏ trống (idle berth), thiết bị cẩu giàn và tổ công nhân bốc xếp chuẩn bị sẵn nhưng phải chờ việc không tải. Theo đơn giá tham chiếu ILWU trong mô hình kinh tế cảng biển (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`), chi phí nhân công ở mức `56.85 USD/giờ/người` (tổ `12` người tương đương `682.20 USD/giờ`, ca tối thiểu `4` giờ = `227.40 USD/người/lượt` tức `2,728.80 USD/tổ/ca`).
2. **Dự báo muộn (tàu đến sớm hơn dự kiến - `Pred > Actual`):** Tàu thương mại tới vùng nước cảng nhưng chưa có bến trống phải neo chờ ngoài phao số 0, phát sinh chi phí thuê/lưu tàu dôi nhật (demurrage) rất cao trong dải `15,800 - 90,500 USD/ngày` (kịch bản chuẩn tham chiếu `22,500 USD/ngày` đối với tàu hàng và `55,000 USD/ngày` đối với tàu dầu Tanker), kéo theo tiêu hao nhiên liệu máy phụ và phát thải CO2.

### 1.1.2. Phát biểu bài toán doanh nghiệp
Trung tâm Điều độ Cầu cảng cần một hệ thống dự báo thời điểm cập bến thực tế (ATB/ATA) dựa trên dữ liệu hành hải AIS và phân tích thời tiết biển quy mô lớn, cập nhật liên tục theo mỗi bản tin mới và cung cấp kèm khoảng an toàn tin cậy 90% Conformal Prediction trên 5 khoảng thời gian rời:
- `H1_LE_24h` (`[0, 24]` giờ): Điều phối hoa tiêu (`-3h`), tàu lai dắt và phân ca công nhân bốc xếp.
- `H2a_24_48h` (`(24, 48]` giờ): Chốt khung lịch phân bổ cầu bến (`-48h berth planning`).
- `H2b_48_72h` (`(48, 72]` giờ): Kế hoạch giải phóng bãi container và điều chuyển sà lan nội địa.
- `H3_72_168h` (`(72, 168]` giờ): Hoạch định cửa sổ cầu bến 7 ngày và điều phối tốc độ hành trình tiết kiệm nhiên liệu (slow-steaming).
- `H4_GT_168h` (`> 168` giờ): Theo dõi tàu hành trình dài ngày ngoài khơi để cảnh báo lưu lượng đội tàu trung - dài hạn.

---

## 1.2. Mục tiêu của đề tài

Mục tiêu tổng quát của đề tài là xây dựng quy trình khai phá dữ liệu lớn kết hợp học máy/học sâu và lượng hóa bất định có kiểm soát nhân quả chuỗi thời gian nhằm dự báo thời gian còn lại tới lúc cập bến (`Target_Hours`) và đưa ra công cụ hỗ trợ quyết định trực quan cho điều phối viên cầu bến. Các mục tiêu đo lường được cụ thể gồm:

1. **Chuẩn hóa và kiểm toán chất lượng dữ liệu quy mô lớn (DAMA-DMBOK 6 chiều):** Tinh lọc kho dữ liệu thô AIS NOAA 2025 (`320,776,922` bản tin gốc pre-split; `208,622,888` bản tin `RAW_18`) thành bộ dữ liệu chuẩn hóa `PREP_27` (`96,998,859` dòng, `102,050` chuyến đi, `11,632` tàu duy nhất) ghép kèm `12` thuộc tính thời tiết NOAA RTMA; nâng điểm Nhất quán động học (Consistency) từ `51.14%` lên `99.99%`, Tính hợp lệ (Validity) từ `49.66%` lên `97.39%` và Tính duy nhất đạt `100.00%`.
2. **Triệt tiêu rò rỉ dữ liệu chuỗi thời gian (`Zero-Leakage`):** Thực thi kiểm soát chia tập Expanding Window 3 Folds theo thời gian (`Q1 -> Q2`, `Q1-Q2 -> Q3`, `Q1-Q3 -> Q4`) với tỷ lệ `80% Fit / 10% Val_ES / 10% Val_Cal` theo từng chuyến, khôi phục NaN gốc Q1 (`RECOVER_Q1_RAW_NANS = True`) và kiểm chứng độ ổn định qua 3 hạt giống ngẫu nhiên (`Seeds = 42, 100, 999`).
3. **Cải thiện độ chính xác điều độ 7 ngày (`LE_168h`) và 5 khoảng rời có ý nghĩa thống kê:** Giảm sai số tuyệt đối trung bình `MAE` trên phân tầng điều độ cốt lõi `LE_168h` (`<= 168h`, chiếm `79.06%` tập kiểm thử) xuống mức `<= 21.5h` (thực nghiệm `C3_Full_Log1p - XGBoost` sau cập nhật RTMA `q1..q4` đạt `20.9445 +/- 0.3513h` trên `experiment_log.csv` và `20.9209 +/- 0.3899h` trên bảng phân rã 5 khoảng rời pre-RTMA `2026-12-10`, cải thiện rõ rệt so với `B0 Bi-LSTM` `24.27h`), đồng thời nâng tỷ lệ dự báo đúng trong ngưỡng `+-3h` (`Within_3h_pct`) lên `56.25%` ở khung cận cảng `H1_LE_24h` (`MAE = 4.29h`) với kiểm định Wilcoxon Holm-Bonferroni (`p < 0.05`).
4. **Kiểm soát rủi ro bất đối xứng và thu hẹp khoảng an toàn 90% (`M6` & `M7+`):** Áp dụng hàm mất mát bất đối xứng (`w = 2.5`) để hạ tỷ lệ dự báo sớm và triển khai Conformal Prediction cải tiến (`M7+ E4_Asym_Norm_0.030_0.070`) nhằm nâng độ bao phủ `PICP_90` từ `91.43%` (`E0_M7_Adaptive`) lên `95.74%` tại khung cận cảng `[0, 24]h` trong khi thu hẹp độ rộng khoảng đệm `MPIW` từ `785.09h` xuống còn `133.77h` (giảm `82.96%` đối với `XGBoost`), qua đó mang lại hiệu quả kinh tế ước tính `Gross = 2,689,154.95 USD/năm`, `Net = 2,539,154.95 USD/năm` (sau chi phí MLOps `150,000 USD/năm`, `ROI = 1,692.77%`, hoàn vốn `0.67` tháng ở kịch bản Base `2,400` lượt/năm).
5. **Triển khai ứng dụng Web Demo tương tác và bộ hồ sơ tái lập:** Xây dựng ứng dụng Streamlit ba tab (`Điều độ & Lịch cầu bến`, `Hiệu quả điều phối & Rủi ro`, `Thống kê Đội tàu & Lưu lượng`) tích hợp trọng số thật từ Kaggle, lược đồ dữ liệu ẩn danh `demo_sample_3000` (`Trip_Hash_ID`, `Vessel_Hash_ID`) và quy chuẩn giám sát trôi dữ liệu `PSI/JSD`.

---

## 1.3. Phát biểu bài toán Khai phá dữ liệu theo 5 thành phần

Để chuyển hóa nhu cầu nghiệp vụ cảng biển thành bài toán kỹ thuật minh bạch, đề tài phát biểu bài toán theo khung 5 thành phần:

| Thành phần | Nội dung đặc tả trong đồ án (`Engine v2.1 - 3 Seeds`) |
| :--- | :--- |
| **1. Đầu vào (Input `X`)** | Bản tin AIS lịch sử có thời gian `base_date_time` thuộc `PREP_27` gồm các đặc trưng động học (`latitude`, `longitude`, `sog`, `cog_sin/cos`, `heading_sin/cos`), khoảng cách địa lý tới cầu bến đích (`Dist_To_Berth_NM`), đặc trưng kích thước/mớn nước tàu (`length`, `width`, `draft`, `Area_Proxy`, `Volume_Proxy`, `Is_Tanker`), tập đặc trưng kỹ thuật `M3` (góc tiếp cận, vận tốc đóng, gia tốc `acc_sog`, xoay mũi `rot_approx`), biến lịch sử chuỗi hành trình `M8_C10` (`sog_lag_1`, `sog_roll_mean_5`, `closing_speed_past`, `eta_kinematic_prior`) và 12 biến thời tiết biển đồng bộ theo không-thời gian `M4` (`NOAA RTMA`). |
| **2. Đầu ra (Output `Y`)** | Giá trị liên tục `Target_Hours >= 0` biểu diễn số giờ còn lại từ thời điểm bản tin `base_date_time` đến lúc tàu cập và buộc dây ổn định tại cầu bến (`ata_time`, xác định qua `status == 5.0` và `sog < 0.5` hải lý/giờ), đi kèm **khoảng dự báo an toàn 90%** `[Conformal_Lower_h, Conformal_Upper_h]` và phân tầng chân trời `5` khoảng rời (`H1..H4`). |
| **3. Hàm mục tiêu & Học máy** | Bài toán **Hồi quy có giám sát (Supervised Regression)** kết hợp **Hàm mất mát bất đối xứng (`M6` với trọng số phạt dự báo sớm `w = 2.5`)**, **Biến đổi mục tiêu `log1p(Y)` (`M5/C3`)** giúp nén sai số ở vùng cận cảng, và **Phân cụm hành trình không giám sát `GMM/K-Means` (`M7`, `M8`)** để hiệu chuẩn khoảng tin cậy Conformal theo từng chế độ tàu. |
| **4. Kiến trúc mô hình đánh giá** | Đánh giá công bằng 7 đại diện thuật toán thuộc hai trường phái: **3 mô hình GBDT** (`LightGBM`, `XGBoost`, `CatBoost`) và **4 mô hình Học sâu chuỗi/đồ thị** (`Bi-LSTM`, `PatchTST`, `TFT`, `ST-GNN`), đối chiếu với Baseline tuyến tính `Ridge Regression` và `B0` thô. |
| **5. Hệ thống độ đo & Tiêu chí nghiệm thu** | - **Độ chính xác điểm:** `MAE` (giờ), `RMSE`, `MedAE`, `R2`, `WAPE (%)`, `MASE` (so với Naive Median) theo 5 khoảng rời và 3 tầng tổng (`All`, `LE_168h`, `GT_168h`).<br>- **Độ đo nghiệp vụ cảng:** `Underprediction_pct` (tỷ lệ báo sớm), `Within_3h_pct` (tỷ lệ khớp mốc -3h hoa tiêu), `AsymCost_w2_5`.<br>- **Độ tin cậy khoảng & Kiểm định:** `PICP_90 >= 90%`, `MPIW_hours`, `Winkler_90`, `Exp_Berth_Cost_USD`, kiểm định Wilcoxon hai phía ghép Holm-Bonferroni (`p < 0.05`). |

---

## 1.4. Phạm vi, giả định và giới hạn nghiên cứu

1. **Phạm vi dữ liệu địa lý và thời gian:** Nghiên cứu sử dụng dữ liệu AIS công khai của NOAA MarineCadastre và phân tích khí tượng RTMA trong trọn năm `2025` (`01/01/2025 - 31/12/2025`) tại vùng biển lãnh hải Hoa Kỳ (bao gồm các cụm cảng lớn như Los Angeles / Long Beach, Vịnh Mexico, Bờ Đông và Alaska). Dữ liệu tập trung vào hai nhóm tàu thương mại cốt lõi: tàu hàng (`vessel_type 70-79`) và tàu dầu (`vessel_type 80-89`).
2. **Quy ước định nghĩa sự kiện cập bến (`ATB/ATA`):** Trong dữ liệu AIS công khai không có cột nhật ký giờ mở/đóng cầu bến nội bộ của cảng (Terminal Operating System); do đó mốc `ata_time` được xác định thuật toán ở Pass 1 thông qua trạng thái buộc dây (`status == 5.0`) kết hợp vận tốc gần bằng không (`sog < 0.5` hải lý/giờ) và chuẩn hóa bằng bộ kiểm định `merge_asof(..., direction='forward')`.
3. **Giới hạn về dữ liệu ETA tự khai báo và điều kiện RTMA:** Dữ liệu công khai không cung cấp lịch sử cột ETA do thuyền trưởng tự nhập ở từng thời điểm làm nhãn đối chiếu gốc toàn cục; trên Web Demo, biến `Self_Reported_Offset_h` được gắn nhãn rõ ràng là tham số mô phỏng minh họa (`rng(42)`) phục vụ so sánh kịch bản, tách biệt hoàn toàn với `Pred_Hours` và khoảng 90% tính từ mô hình AI thật. Ngoài ra, bộ RTMA sử dụng dữ liệu phân tích bề mặt (reanalysis/as-of tại thời điểm ghi nhận) nên phần trình bày tránh suy diễn vượt quá phạm vi công bố điểm thời gian thực (`availability_note` trong audit).
4. **Giới hạn pháp lý và ứng dụng:** Cơ chế `MMSI -> Vessel_Hash_ID` và `trip_id -> Trip_Hash_ID` thực hiện bút danh hóa bảo mật (pseudonymization) theo khuyến nghị Luật 91/2025/QH15. Ứng dụng Demo chỉ đóng vai trò công cụ tham khảo lập kế hoạch học thuật và nghiên cứu, **không dùng thay thế thiết bị dẫn đường hay quyết định an toàn hàng hải trực tiếp**.

---

## 1.5. Đóng góp chính của đề tài

Đề tài đóng góp đồng thời ở ba khía cạnh khoa học dữ liệu, kỹ thuật hệ thống và giá trị nghiệp vụ cảng biển:
1. **Về phương pháp thực nghiệm chống rò rỉ dữ liệu:** Thiết lập chuẩn kiểm chứng Out-of-Time 3-Fold Expanding Window kèm kiểm toán DAMA 6 chiều và chỉ số `AccTEMPO` trên `320.78M` dòng thô, chứng minh tường minh sự sụp đổ "lạc quan ảo" khi tồn tại rò rỉ (`V3_Leak_Control` cho `S_perf = 0.989` giả tạo nhưng `S_san = 0.392`) so với giao thức tách `80/10/10` sạch hoàn toàn.
2. **Về mô hình hóa 5 khoảng rời và tối ưu bất đối xứng (`M1-M8`, `M7+`):** Kết hợp đồng bộ 8 module (xử lý ngoại lai, điền khuyết 3 cấp, đặc trưng thủy động lực học `M3`, thời tiết `RTMA`, biến đổi `log1p`, hàm phạt bất đối xứng `M6`, đặc trưng chuỗi quá khứ `M8` và hiệu chuẩn bất định `M7+`), tạo ra mức giảm sai số và thu hẹp khoảng an toàn có kiểm chứng bằng `3` hạt giống (`35` cấu hình Wilcoxon Holm và `663/735` cặp `M7+` đạt ý nghĩa thống kê `p < 0.05`).
3. **Về cầu nối kinh tế doanh nghiệp và sản phẩm vận hành:** Lượng hóa trực tiếp lợi ích kỹ thuật sang bảng tài chính USD 5 khoảng rời theo chuẩn ILWU/demurrage và hiện thực hóa toàn bộ mô hình trọng số thật lên Web Demo Streamlit phục vụ điều phối viên tra cứu lịch bến, phát hiện trùng giờ và thống kê đội tàu trực quan.

---

## 1.6. Bố cục báo cáo

Ngoài Chương 1 giới thiệu tổng quan bài toán, mục tiêu và phạm vi nghiên cứu, phần còn lại của báo cáo được tổ chức thành 6 chương:
- **Chương 2 - Tổng quan nghiên cứu và Cơ sở lý thuyết:** Trình bày khảo sát công trình liên quan về dự báo ETA hàng hải, nền tảng toán học các thuật toán GBDT/Học sâu, hàm mất mát bất đối xứng (`M6`), Conformal Prediction (`M7/M7+`), khung quản trị chất lượng DAMA/AccTEMPO và kiểm định thống kê.
- **Chương 3 - Dữ liệu, Kiểm toán DAMA và Tiền xử lý:** Mô tả kho dữ liệu NOAA AIS + RTMA (`RAW_18 -> PREP_27`), phân tích khám phá EDA trên 5 khoảng rời, kết quả đo lường 6 chiều DAMA, giám sát trôi phân phối `PSI/JSD`, và quy trình tiền xử lý chống rò rỉ.
- **Chương 4 - Phương pháp đề xuất và Kiến trúc hệ thống:** Trình bày kiến trúc Dữ liệu lớn 7 thành phần (Lakehouse Parquet Medallion), lược đồ hình sao BI, quy trình kết hợp 8 module (`M1-M8`), thiết kế thực nghiệm 3-Seed `80/10/10` và hệ thống độ đo - ngưỡng chấp nhận.
- **Chương 5 - Kết quả thực nghiệm và Đánh giá mô hình:** Phân tích toàn diện kết quả Benchmark 7 mô hình qua 5 khoảng rời, Ablation Study `M1-M8` & `C0-C3`, giải thích SHAP, hiệu năng `M7+`, kiểm định Wilcoxon/Bootstrap, phân tích lỗi Case Study và mô hình tài chính ROI cảng biển.
- **Chương 6 - Ứng dụng, Triển khai và Giám sát vận hành:** Trình bày chi tiết Web Demo Streamlit (`app.py`), sơ đồ Use Case, luồng xử lý suy luận, giám sát trôi dữ liệu & các chế độ lỗi `F1-F4`, cơ chế tái huấn luyện, cùng đánh giá rủi ro thiên lệch và tuân thủ pháp lý.
- **Chương 7 - Kết luận và Hướng phát triển:** Tổng kết các kết quả đạt được đối chiếu mục tiêu Chương 1, hạn chế còn tồn tại và định hướng mở rộng hệ thống trong thực tế.
