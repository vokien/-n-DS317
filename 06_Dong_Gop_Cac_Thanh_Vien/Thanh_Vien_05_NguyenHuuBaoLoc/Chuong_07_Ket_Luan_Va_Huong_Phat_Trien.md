# Chương 7. Kết luận và hướng phát triển

> Người biên soạn: Nguyễn Hữu Bảo Lộc (TV05). Số liệu lấy trực tiếp từ các tệp kết quả Engine v2.1 (3 seeds 42, 100, 999 và 3 fold): `benchmark_5horizons_mean_std.csv`, `m7_plus_summary_12strata.csv`, `24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md`, `26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md`, `07_Demo/Ban_Giao_CatBoost_Quantile_Demo.md`, `wape_mase_summary_3seeds.csv` và mô hình ROI `Maritime_Logistics_ROI_Model_3Seeds.xlsx`. Các số của M4, C2, C3, Đợt 24, Đợt 27, AccTEMPO và WAPE/MASE là bản sau khi chạy lại với dữ liệu thời tiết RTMA `q1..q4` (PR #40, đối chiếu tại `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md`).

## 7.1. Tóm tắt kết quả theo từng mục tiêu

Đề tài đặt mục tiêu xây dựng quy trình khai phá dữ liệu lớn để dự báo thời gian còn lại đến khi tàu cập bến từ dữ liệu AIS và thời tiết công khai, kèm khoảng dự báo có kiểm soát độ bao phủ và công cụ hỗ trợ điều độ cầu bến. Bảng 7.1 đối chiếu năm mục tiêu cụ thể ở Chương 1 với kết quả đạt được.

**Bảng 7.1.** Đối chiếu mục tiêu đề tài với kết quả đạt được.

| Mục tiêu | Tiêu chí | Kết quả | Đánh giá |
|---|---|---|---|
| 1. Chuẩn hóa và kiểm toán chất lượng dữ liệu | Tinh lọc dữ liệu thô thành bộ dữ liệu sạch, đo theo 6 chiều DAMA | 320,776,922 bản tin thô → 208,622,888 (`RAW_18`) → 96,998,859 (`PREP_27`, 102,050 chuyến, 11,632 tàu) ghép 12 biến RTMA. Nhất quán 51.14% → 99.99%; Hợp lệ 49.66% → 97.39%; Chính xác 50.32% → 77.29%; Duy nhất 100.00% | Đạt |
| 2. Chống rò rỉ dữ liệu chuỗi thời gian | Chia theo thời gian, kiểm chứng nhiều seed | 3 fold mở rộng theo quý, tách 80/10/10 theo chuyến, 3 seed. AccTEMPO: `PREP_27` đạt $M_1$ = 0.814, $S_{\text{san}}$ = 0.770; đối chứng có rò rỉ chỉ đạt $S_{\text{san}}$ = 0.392. PSI giữa Q1-Q3 và Q4 của 7 biến giám sát đều < 0.10 | Đạt |
| 3. Cải thiện độ chính xác cửa sổ 7 ngày | MAE `LE_168h` ≤ 21.5 giờ và thấp hơn B0; MAE H1 thấp hơn B0 | `LE_168h`: 24.27 giờ (B0 tốt nhất, Bi-LSTM) → 20.94 giờ (C3, XGBoost), giảm 13.69%. H1: 5.97 giờ (B0 tốt nhất, PatchTST) → 4.06 giờ (C3, TFT), giảm 31.99% | Đạt |
| 4. Kiểm soát rủi ro bất đối xứng và khoảng dự báo 90% | Giảm tỉ lệ dự báo sớm; PICP ≥ 90% với MPIW và chi phí thấp hơn `E0_M7_Adaptive` | M6 (CatBoost, tầng All): tỉ lệ dự báo sớm 49.91% → 40.73%, `AsymCost` giảm 4.31% so với V0c. M7+ `E4_Asym_Norm` (trung bình 7 mô hình, `LE_168h`): PICP 93.75%, MPIW 309.10 giờ so với 928.36 giờ, `Exp_Berth_Cost_USD` giảm 65.90% | Đạt |
| 5. Web Demo và hồ sơ tái lập | Ứng dụng chạy trọng số thật, phản hồi < 2 giây mỗi chuyến | Ứng dụng Streamlit 2 tab dùng CatBoost `quantile_log` kèm M7+; dự báo 3,000 dòng mẫu trong 268.3 ms; dữ liệu mẫu đã bút danh hóa mã tàu và mã chuyến (`Vessel_Hash_ID`, `Trip_Hash_ID`). Mã nguồn, trọng số, tham số hiệu chuẩn và nhật ký thực nghiệm được lưu đủ trong hồ sơ nộp | Đạt |

Các kết quả chính có thể tóm lại như sau.

**Về dữ liệu.** Quy trình làm sạch loại bỏ phần lớn bản ghi tàu neo hoặc buộc bến (39.20% của `RAW_18`) vốn gây nhiễu cho bài toán dự báo thời gian còn lại, đồng thời giữ nguyên các giá trị khuyết thật ở quý đánh giá thay vì điền bằng thông tin tương lai. Tương quan thứ hạng giữa khoảng cách đến bến và `Target_Hours` tăng từ 0.274 lên 0.623, cho thấy dữ liệu sau làm sạch phản ánh đúng quan hệ vật lý hơn.

**Về mô hình.** Kết hợp tuần tự các module (C1 → C3) giảm MAE `LE_168h` 13.69% so với baseline tốt nhất, với WAPE `LE_168h` 47.50% và MASE 0.665 (so với 54.94% và 0.769 ở B0 XGBoost). Các thực nghiệm mở rộng ở Đợt 24 (tinh chỉnh Optuna TPE 30 lượt và trộn checkpoint cho cả 7 mô hình) đưa MAE `<= 168h` xuống 19.840, 18.788 và 19.702 giờ ở ba fold với `cat_tpe_disagreement_grouped_mix` (ở Fold 3, `xgb_tpe_two_checkpoint` nhỉnh hơn với 19.679 giờ); Đợt 25 và Đợt 26 hoàn tất toàn bộ các nhánh còn lại trên 7 mô hình và không có biến thể nào vượt hai cấu hình dẫn đầu của Đợt 24.

**Về lượng hóa bất định.** M7+ giải quyết được điểm yếu của M7 gốc: với CatBoost ở tầng H1, độ rộng khoảng giảm từ 784.47 giờ xuống 134.25 giờ trong khi PICP vẫn đạt 95.22%. Kiểm định Wilcoxon ghép cặp theo chuyến kèm hiệu chỉnh Holm-Bonferroni cho thấy 197 trên 210 tổ hợp (mô hình, biến thể M7+, tầng, chỉ số) đạt ý nghĩa thống kê ở cả 9 lượt seed và fold.

**Về giá trị nghiệp vụ.** Mô hình tài chính 5 khoảng rời (TV06, PR #28) quy đổi mức cải thiện sang chi phí nhân công theo đơn giá ILWU và chi phí lưu tàu cho kết quả: lợi ích gộp 2,689,154.95 USD/năm, lợi ích ròng 2,539,154.95 USD/năm sau chi phí vận hành, ROI 1,692.77%, thời gian hoàn vốn 0.67 tháng ở kịch bản cơ sở 2,400 lượt tàu mỗi năm.

**Về sản phẩm.** Web Demo dùng cấu hình `C3_Full_Log1p + CatBoost (Quantile, alpha = 0.5, mục tiêu log1p)` kèm bộ hiệu chuẩn M7+ riêng. Cấu hình này được chọn vì có MAE khoảng H1 [0, 24] giờ thấp nhất trong nhóm GBDT ở cả ba fold (4.139, 3.383 và 3.295 giờ). So với toàn bộ 78 cấu hình của Đợt 24, nó thấp nhất ở Fold 1 và Fold 3, và ở Fold 2 chỉ kém cấu hình TFT tốt nhất 0.13 giờ. Khoảng H1 là khoảng quyết định điều động hoa tiêu, tàu lai và phân ca công nhân, nơi sai số gây chi phí trực tiếp lớn nhất.

## 7.2. Hạn chế

1. **Tầng tàu neo chờ dài ngày (H4, > 168 giờ) chưa được giải quyết.** Đây là nhóm chiếm khoảng 21% bản ghi đánh giá với sai số hàng trăm giờ. Trên trọng số Demo (seed 42, Fold 3), MAE tầng H4 là 437.81 giờ và PICP của khoảng 90% chỉ đạt 67.41%. Thời gian neo chờ phụ thuộc lịch cầu bến và quyết định thương mại, không quan sát được từ AIS.
2. **Nhãn ATA được suy từ AIS, không phải nhật ký cầu bến.** Dữ liệu công khai không có hệ thống quản lý bến (TOS), nên thời điểm cập bến được xác định bằng luật trạng thái và vận tốc. Sai lệch giữa thời điểm buộc dây theo AIS và thời điểm khai thác thực tế chưa được đo.
3. **Chưa so sánh trực tiếp với ETA tự khai báo.** Dữ liệu NOAA công khai không lưu lịch sử trường ETA theo thời gian, nên độ lệch ETA trên Web Demo (`Self_Reported_Offset_h`) chỉ là tham số mô phỏng và không được dùng làm bằng chứng cải thiện.
4. **Phạm vi dữ liệu.** Dữ liệu chỉ gồm vùng biển Hoa Kỳ trong năm 2025 và hai nhóm tàu hàng, tàu dầu. Chiều Chính xác chênh lệch giữa Q1 (100%) và Q2-Q4 (khoảng 71-72%), và PSI của `Target_Hours` giữa từng cặp quý nằm ở mức cần theo dõi (0.12 đến 0.15), cho thấy có biến động mùa vụ cần dữ liệu nhiều năm để mô hình hóa.
5. **Đánh đổi khi chọn mô hình Demo.** Cấu hình Demo tối ưu cho khoảng H1, nhưng MAE gộp `<= 168h` (20.869, 19.696, 20.272 giờ) cao hơn cấu hình trộn checkpoint tốt nhất của Đợt 24 khoảng 0.6 đến 1.0 giờ. Cấu hình trộn checkpoint chưa được đưa vào Demo vì cần nạp nhiều mốc cây và quy tắc trộn theo tập hiệu chuẩn, làm phức tạp vận hành.
6. **Giá trị kinh tế là ước tính.** ROI được tính từ đơn giá tham chiếu và kịch bản lưu lượng giả định, chưa được kiểm chứng tại một cảng cụ thể.
7. **Giới hạn tài nguyên tính toán.** Một số nhánh thực nghiệm bị dừng sớm do giới hạn GPU (ví dụ tinh chỉnh TPE cho Random Forest dừng ở 2 trên 30 lượt); một nhánh (Đợt 20) bị dừng và loại khỏi xếp hạng do phát hiện rò rỉ dữ liệu. Các trường hợp này được ghi đầy đủ trong Phụ lục.

## 7.3. Hướng phát triển

1. **Mô hình riêng cho chế độ neo chờ.** Tách bài toán thành hai giai đoạn: phân loại tàu có neo chờ hay không, sau đó ước lượng thời gian chờ bằng mô hình sống sót hoặc mô hình hàng đợi dựa trên số tàu đang chờ tại cảng. Hướng này nhắm trực tiếp vào hạn chế lớn nhất ở tầng H4.
2. **Tích hợp tối ưu xếp cầu bến.** Đưa khoảng dự báo M7+ vào bài toán xếp cầu bến bền vững dạng quy hoạch nguyên hỗn hợp, theo hướng của Kolley và cs. [kolley2023robust], để chuyển dự báo thành lịch bến cụ thể và đo lợi ích bằng thời gian chờ thực tế.
3. **Bổ sung dữ liệu vận hành.** Kết hợp nhật ký cầu bến, lịch sử ETA tự khai báo và dữ liệu thủy triều, hải lưu nếu có hợp tác với cảng, để kiểm chứng nhãn ATA và so sánh trực tiếp với ETA khai báo.
4. **Học chuyển giao sang cảng Việt Nam.** Dùng trọng số đã huấn luyện trên dữ liệu Hoa Kỳ làm điểm khởi đầu, tinh chỉnh với dữ liệu AIS của cụm cảng Việt Nam (ví dụ Cái Mép - Thị Vải), và đánh giá mức suy giảm khi chuyển miền.
5. **Vận hành liên tục.** Triển khai cơ chế tự thích nghi theo thời gian (biến thể E5 của M7+) với phản hồi trễ, kết hợp cảnh báo PSI > 0.25 để kích hoạt huấn luyện lại, và đưa cấu hình trộn checkpoint vào dịch vụ khi hạ tầng cho phép.
6. **Mở rộng dữ liệu nhiều năm.** Bổ sung dữ liệu AIS và RTMA của các năm trước để mô hình hóa tính mùa vụ và kiểm tra độ ổn định của kết luận qua nhiều năm.

## 7.4. Kết luận chung

Đề tài đã xây dựng hoàn chỉnh quy trình từ 320.78 triệu bản tin AIS thô đến một ứng dụng hỗ trợ điều độ cầu bến chạy trên trọng số thật. Kết quả cho thấy ba điểm chính. Thứ nhất, kiểm soát chất lượng dữ liệu và rò rỉ quan trọng không kém lựa chọn thuật toán: các chỉ số AccTEMPO cho thấy dữ liệu có rò rỉ tạo ra hiệu năng ảo cao trong khi độ lành mạnh thấp. Thứ hai, trên cùng giao thức đánh giá, các mô hình GBDT kết hợp đặc trưng thủy động lực học, thời tiết và biến đổi mục tiêu đạt độ chính xác ngang hoặc tốt hơn các mô hình học sâu ở cửa sổ 7 ngày (MAE `LE_168h` tốt nhất thuộc XGBoost), trong khi mô hình học sâu chỉ nhỉnh hơn ở khoảng H1 và đòi hỏi GPU để huấn luyện. Thứ ba, một khoảng dự báo được hiệu chuẩn đúng (M7+) mang lại giá trị vận hành lớn hơn việc giảm thêm vài phần trăm MAE, vì nó cho điều độ viên biết mức đệm thời gian cần chuẩn bị cho từng tàu. Những hạn chế ở tầng neo chờ dài ngày và về nhãn ATA là cơ sở cho các hướng phát triển tiếp theo.
