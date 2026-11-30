# Chương 1 - Mục 1.4: Tổng quan tình hình nghiên cứu và khoảng trống nghiên cứu

> Bản thảo tiểu mục 1.4 (người viết: Nguyễn Hữu Bảo Lộc). Nội dung dựa trên bảng `TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx` đã được nhóm đối chiếu với nguyên văn từng bài: mọi nhận định đều có bằng chứng kèm số trang PDF ở sheet "3. Chi tiết khía cạnh". Trích dẫn ghi theo khóa BibTeX trong `references.bib`; khi ghép báo cáo sẽ đổi sang số thứ tự IEEE.

## 1.4.1. Phạm vi và phương pháp khảo sát

Nhóm khảo sát sáu công trình về dự báo thời điểm tàu đến cảng, xuất bản từ 2015 đến 2025, gồm:
- Pani và cs. [pani2015prediction];
- El Mekkaoui và cs. [elmekkaoui2023deep];
- Kolley và cs. [kolley2023robust];
- Abdi và Amrit [abdi2024enhancing];
- Guan và cs. [guan2024research];
- Chu và cs. [chu2025vessel].

Các công trình được chọn vì cùng giải quyết bài toán thay thế hoặc bổ sung cho ETA tự khai báo bằng dữ liệu AIS hay dữ liệu cảng. Chúng đại diện cho bốn hướng tiếp cận: phân loại sớm/trễ, hồi quy học máy dạng bảng, học sâu chuỗi thời gian, và mô hình vật lý - phân cụm. Một công trình khảo sát ở giai đoạn đầu (Saber và cs., 2025) đã được loại khỏi phạm vi theo quyết định của nhóm.

Để so sánh có hệ thống, nhóm xây dựng bộ **20 khía cạnh (K1-K20)** riêng cho bài toán ETA/ATA, chia thành ba nhóm:
- **(A) Bài toán và dữ liệu:** cập nhật động, sai số theo khung tầm, phủ khung 24-72 h, chia theo thời gian, nhãn ATA suy từ AIS, dữ liệu thực lọc nhẹ, dữ liệu công khai, thời tiết - ngoại sinh;
- **(B) Mô hình và đánh giá:** so với ETA khai báo, baseline vật lý, loss bất đối xứng, sai số có dấu, khoảng dự báo kèm độ bao phủ, chi phí tính toán, khả năng giải thích, kiểm định thống kê, mã nguồn - tái lập;
- **(C) Vận hành và triển khai:** đa cảng, tích hợp quyết định cầu bến, giám sát trôi dữ liệu - chất lượng dữ liệu - công cụ cho người dùng.

Mỗi cặp (bài báo, khía cạnh) được chấm ● (giải quyết trực tiếp), ◐ (một phần), ○ (không) hoặc N/A. **Điểm độ sâu** của một khía cạnh được tính theo:

$$Điểm độ sâu = (N● + 0.5 × N◐) / N(áp dụng)$$

trong đó N● và N◐ là số bài được chấm ● và ◐, N(áp dụng) là số bài mà khía cạnh đó áp dụng được (không tính N/A). Khía cạnh có điểm **dưới 0.3** được xem là **khoảng trống nghiên cứu**. Mỗi bài còn được xếp **mức bằng chứng** (mạnh / trung bình / yếu) dựa trên quy mô dữ liệu, giao thức chia dữ liệu và khả năng tái lập.

## 1.4.2. Tóm lược các công trình

**Bảng 1.x.** Sáu công trình được khảo sát (sắp theo năm).

| Công trình | Bài toán | Dữ liệu và bối cảnh | Phương pháp | Kết quả nổi bật | Mức bằng chứng |
|---|---|---|---|---|---|
| Pani và cs., 2015 [pani2015prediction] | Phân loại tàu đến sớm/trễ so với ETA cuối (tĩnh) | Cảng Cagliari (Ý), Antwerp (Bỉ); 1,298-9,857 lượt cập cảng | LR, CART, Random Forest | RF tốt nhất: Antwerp sai 16% (κ = 0.72), Cagliari sai 31.5% (κ = 0.21) | Yếu |
| El Mekkaoui và cs., 2023 [elmekkaoui2023deep] | Hồi quy thời gian còn lại, cập nhật theo bản tin | Cảng hàng rời Jorf Lasfar (Maroc), 2019-2020; 155,734 quan sát / 2,834 hành trình; thời tiết CMEMS, ERA5 | MLP, LSTM, 1D-CNN, WaveNet | LSTM MAE 4.00 h so với 48.9 h của ETA trong AIS | Trung bình |
| Kolley và cs., 2023 [kolley2023robust] | Hồi quy thời gian còn lại và xếp cầu bến bền vững | NOAA MarineCadastre AIS, terminal SFCT (Miami), 2018-2020; tàu hàng mã 70-79 | LR, kNN, cây hồi quy, ANN + MILP | kNN MAE 131.4 phút (khung ≤ 24 h); thời gian chờ giảm từ 902 xuống 566 phút/lịch | Trung bình |
| Abdi và Amrit, 2024 [abdi2024enhancing] | Hồi quy thời gian đến | AIS từ các kho trực tuyến không nêu tên; thời tiết - biển ERDDAP | VATP (CNN + Attention + LSTM) | RMSE 10.63 (bài không nêu đơn vị), MAPE 35.11% | Trung bình (thấp) |
| Guan và cs., 2024 [guan2024research] | Dự báo thời điểm đến khu neo (trước khoảng 1 h) | Hai khu neo, cảng Đại Liên (Trung Quốc) | MeanShift + quãng đường ÷ tốc độ | Sai số trung bình khoảng 30 phút (8 phút - 1 h) | Yếu |
| Chu và cs., 2025 [chu2025vessel] | Hồi quy thời gian còn lại, cập nhật theo bản tin | Cảng Hồng Kông, 01-02/2021; 314,212 bản ghi / 1,863 chuyến; hồ sơ cảng + AIS | Stacking RF + XGBoost + LightGBM | Chia theo thời gian: MAE 3.11 h, RMSE 5.29 h (ETA khai báo: 6.84 / 10.61 h) | Trung bình |

Các công trình có thể nhóm theo hướng tiếp cận:

- **Hồi quy thời gian còn lại, cập nhật theo từng bản tin AIS.** El Mekkaoui và cs. [elmekkaoui2023deep], Kolley và cs. [kolley2023robust] và Chu và cs. [chu2025vessel] đều tạo một mẫu cho mỗi bản tin, với nhãn là thời gian từ bản tin đến lúc cập bến. Đây cũng là cách đặt bài toán của đề tài. Chu và cs. còn cho thấy cách chia dữ liệu quyết định độ tin cậy của kết quả: MAE của mô hình stacking là 1.06 h khi chia ngẫu nhiên, nhưng 3.11 h khi chia theo thời gian và 3.70 h khi chia theo chuyến. Kolley và cs. là công trình duy nhất dùng **cùng nguồn NOAA MarineCadastre AIS** với đề tài và suy nhãn ATA trực tiếp từ AIS (bản tin đầu tiên có trạng thái *moored* trong vùng cầu tàu), nhưng chỉ đánh giá khung ≤ 24 h.
- **Học sâu kết hợp dữ liệu ngoại sinh.** Abdi và Amrit [abdi2024enhancing] ghép AIS với 24 biến thời tiết - biển và thông số tàu, RMSE giảm từ 17.33 (chỉ AIS) xuống 10.63 (đầy đủ). Ngược lại, El Mekkaoui và cs. ghi nhận thời tiết đóng góp không ổn định giữa các mô hình. Tác động của thời tiết vì vậy còn phụ thuộc bối cảnh.
- **Mô hình vật lý - phân cụm.** Guan và cs. [guan2024research] dùng MeanShift để tìm vùng tiếp cận khu neo, rồi tính thời gian bằng quãng đường chia tốc độ. Cách này phù hợp làm baseline vật lý và gợi ý cách xác định vùng địa lý (geofence) cho nhãn ATA, nhưng chỉ có tầm dự báo khoảng 1 h và không công bố cỡ mẫu.
- **Phân loại sớm/trễ.** Pani và cs. [pani2015prediction] dự báo một lần cho mỗi lượt cập cảng xem tàu đến trước hay sau ETA cuối. Công trình đưa ra luận cứ định tính quan trọng: chi phí của việc đánh giá thấp nguồn lực cần huy động khác với chi phí đánh giá thừa, tức là chi phí sai số **bất đối xứng**.

## 1.4.3. Ma trận khía cạnh và điểm độ sâu

**Bảng 1.y.** Điểm độ sâu của 20 khía cạnh trên 6 công trình (sắp tăng dần; in đậm là khoảng trống, điểm < 0.3).

| Mã | Khía cạnh | ● | ◐ | ○ | N/A | Điểm độ sâu | Công trình xử lý tốt nhất |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| **K13** | **Khoảng dự báo + độ bao phủ** | 0 | 1 | 5 | 0 | **0.083** | - |
| **K20** | **Trôi dữ liệu / chất lượng dữ liệu / công cụ** | 0 | 1 | 5 | 0 | **0.083** | - |
| **K11** | **Hàm mất mát bất đối xứng** | 0 | 2 | 4 | 0 | **0.167** | - |
| **K16** | **Kiểm định thống kê** | 1 | 0 | 5 | 0 | **0.167** | Abdi và Amrit, 2024 |
| **K3** | **Phủ khung 24-72 h** | 0 | 2 | 3 | 1 | **0.200** | - |
| **K5** | **Nhãn ATA suy từ AIS** | 1 | 1 | 4 | 0 | **0.250** | Kolley và cs., 2023 |
| K4 | Chia theo thời gian | 2 | 0 | 4 | 0 | 0.333 | Kolley và cs.; Chu và cs. |
| K7 | Dữ liệu công khai / NOAA | 1 | 2 | 3 | 0 | 0.333 | Kolley và cs. |
| K10 | Baseline ngây thơ / vật lý | 2 | 0 | 4 | 0 | 0.333 | Guan và cs.; Chu và cs. |
| K12 | Sai số có dấu (sớm/muộn) | 1 | 2 | 3 | 0 | 0.333 | Pani và cs. |
| K14 | Chi phí tính toán | 1 | 2 | 3 | 0 | 0.333 | Chu và cs. |
| K17 | Mã nguồn / tái lập | 1 | 2 | 3 | 0 | 0.333 | El Mekkaoui và cs. |
| K18 | Đa cảng / tổng quát hóa | 1 | 2 | 3 | 0 | 0.333 | Pani và cs. |
| K2 | Sai số theo khung tầm | 2 | 1 | 2 | 1 | 0.500 | Kolley và cs.; Chu và cs. |
| K8 | Thời tiết / ngoại sinh | 3 | 1 | 2 | 0 | 0.583 | Pani; El Mekkaoui; Abdi và Amrit |
| K9 | So với ETA khai báo | 2 | 3 | 1 | 0 | 0.583 | El Mekkaoui và cs.; Chu và cs. |
| K1 | Cập nhật động | 3 | 2 | 1 | 0 | 0.667 | El Mekkaoui; Kolley; Chu |
| K6 | Dữ liệu thực, lọc nhẹ | 2 | 4 | 0 | 0 | 0.667 | El Mekkaoui và cs.; Chu và cs. |
| K19 | Tích hợp quyết định cầu bến | 2 | 4 | 0 | 0 | 0.667 | Kolley và cs.; Chu và cs. |
| K15 | Khả năng giải thích | 2 | 3 | 0 | 1 | 0.700 | Pani và cs.; Chu và cs. |

Xét theo công trình, điểm độ sâu trên 20 khía cạnh cao nhất thuộc về:
- Chu và cs. (0.55): ba giao thức chia dữ liệu, so với ETA khai báo, đo thời gian chạy, SHAP;
- Kolley và cs. (0.475): cùng nguồn NOAA, nhãn ATA từ AIS, tích hợp xếp cầu bến.

Thấp nhất là Abdi và Amrit (0.25) và Guan và cs. (0.26). **Không công trình nào vượt 0.6**, nghĩa là mỗi công trình chỉ giải quyết sâu một phần nhỏ của bài toán vận hành.

## 1.4.4. Khoảng trống nghiên cứu và định vị đề tài

Sáu khía cạnh có điểm độ sâu dưới 0.3 tạo thành các khoảng trống mà đề tài nhắm tới:

1. **Khoảng dự báo kèm độ bao phủ (K13, 0.083).** Năm trong sáu công trình chỉ đưa ra dự báo điểm. Kolley và cs. có ước lượng bất định thô (độ phân tán giữa bốn mô hình) nhưng không gắn mức tin cậy danh nghĩa và không báo tỉ lệ bao phủ thực tế. Đề tài xây dựng khoảng dự báo 90% và báo cáo đồng thời độ bao phủ thực tế (PICP) và độ rộng (MPIW), kèm phiên bản thích nghi theo cụm hành trình (Module M7) dựa trên lý thuyết dự báo phù hợp (conformal prediction) [vovk2005algorithmic], [romano2019conformalized].
2. **Trôi dữ liệu, chất lượng dữ liệu và công cụ cho người dùng (K20, 0.083).** Chỉ El Mekkaoui và cs. nêu nhu cầu huấn luyện lại; không công trình nào giám sát trôi dữ liệu hay đo chất lượng dữ liệu đầu vào. Đề tài kiểm toán chất lượng dữ liệu theo 6 chiều của DAMA-DMBOK [dama2017dmbok], [iso2022data], giám sát trôi phân phối qua bốn quý bằng chỉ số PSI [yurdakul2020psi], và cung cấp ứng dụng web demo cho người dùng nghiệp vụ.
3. **Hàm mất mát bất đối xứng (K11, 0.167).** Không công trình nào huấn luyện mô hình với hàm mất mát phạt dự báo sớm và muộn khác nhau. Pani và cs. chỉ lập luận định tính; Kolley và cs. chỉ đưa bất đối xứng vào tầng tối ưu lịch MILP. Đề tài đưa trực tiếp hàm mất mát bất đối xứng vào quá trình huấn luyện của cả mô hình GBDT lẫn học sâu (Module M6) và báo cáo tỉ lệ dự báo sớm ở cấp mô hình. Cơ sở lý thuyết là hồi quy phân vị và expectile [koenker1978regression], [newey1987asymmetric].
4. **Kiểm định thống kê (K16, 0.167).** Chỉ Abdi và Amrit dùng kiểm định Wilcoxon. Chu và cs. gọi chênh lệch MAE 3.11 h so với 3.16 h là "lợi thế nhẹ" mà không kiểm định. Đề tài đặt mục tiêu kiểm định ý nghĩa thống kê các khác biệt chính bằng Wilcoxon [wilcoxon1945individual] và Diebold-Mariano [diebold1995comparing].
5. **Đánh giá riêng khung 24-72 h (K3, 0.200).** Đây là khung lập kế hoạch cầu bến, nhân lực và bãi. El Mekkaoui và cs. có dữ liệu 7 ngày nhưng chỉ báo sai số gộp; Chu và cs. chỉ phủ tới 48 h; Kolley và cs. dừng ở 24 h. Đề tài đánh giá theo tầng chân trời (`≤ 168 h` và `> 168 h`, chi tiết hơn là `< 24 h`, `24-72 h`, `72-168 h`) trên toàn bộ tập đánh giá không lọc nhãn.
6. **Nhãn ATA suy từ AIS (K5, 0.250).** Bốn công trình phụ thuộc hồ sơ cảng hoặc không nêu cách xác định thời điểm đến thực tế. Chỉ Kolley và cs. suy nhãn từ AIS. Đề tài suy thời điểm cập bến và tọa độ bến trực tiếp từ quỹ đạo AIS, nên quy trình áp dụng được cho mọi cảng có dữ liệu AIS công khai mà không cần hồ sơ cảng.

Ngoài sáu khoảng trống trên, đề tài còn mở rộng hai khía cạnh mới được nghiên cứu một phần:
- **K7 dữ liệu công khai (0.333):** dữ liệu NOAA AIS và NOAA RTMA năm 2025 đều công khai [noaa2025ais], [depondeca2011real], [noaa2026rtma], giúp người khác tái lập được;
- **K4 chia theo thời gian (0.333):** đề tài dùng ba fold mở rộng theo quý (Q1→Q2, Q1-Q2→Q3, Q1-Q3→Q4), trong đó Q4 là tập kiểm thử độc lập.

Khía cạnh **K19 (tích hợp quyết định cầu bến, 0.667) không phải khoảng trống**, vì Kolley và cs. và Chu và cs. đã có thí nghiệm tối ưu xếp bến. Đề tài chỉ dừng ở mức gợi ý vận hành và quy đổi chi phí.

## 1.4.5. Những điểm kế thừa và lưu ý khi so sánh số liệu

**Kế thừa.** Đề tài kế thừa:
- cách đặt bài toán "thời gian còn lại theo từng bản tin" và cửa sổ 7 ngày (168 h) [elmekkaoui2023deep];
- quy tắc suy nhãn ATA từ AIS và bảng mã lỗi AIS trên cùng nguồn NOAA [kolley2023robust];
- baseline vật lý quãng đường ÷ tốc độ [guan2024research], [chu2025vessel];
- luận cứ chia dữ liệu theo thời gian [chu2025vessel];
- luận cứ chi phí bất đối xứng và bài học không lọc ngoại lai trên chính biến đích [pani2015prediction].

**Không so sánh trực tiếp con số MAE giữa các công trình.** Các con số trong Bảng 1.x khác nhau về tầm dự báo (≤ 1 h, ≤ 24 h, ≤ 48 h hay 7 ngày), cách chia dữ liệu (ngẫu nhiên hay theo thời gian), cảng và loại tàu. Ví dụ, MAE 4.00 h của El Mekkaoui và cs. tính gộp mọi tầm và không nêu cách chia; một số đặc trưng mạnh nhất trong mô hình của Chu và cs. dựa trên ETA khai báo, trường không có trong dữ liệu NOAA AIS. Vì vậy, đề tài dùng các con số này làm bối cảnh và động lực, còn đối chứng định lượng chính là baseline do nhóm tự chạy trên cùng dữ liệu và cùng giao thức (Chương 5).
