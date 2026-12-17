# TV04 | Chú thích hình và phạm vi số liệu Đợt 1

Các khoảng tính bằng giờ theo Target_Hours. H1 [0,24], H2a (24,48], H2b (48,72], H3 (72,168], H4 trên 168. Engine v2.1 dùng seeds 42, 100, 999. Hình 5 và 6 trình bày riêng Fold 3, seed 42.

## EDA 1 | Số bản ghi theo tháng

PREP_27 có 5,48 triệu bản ghi vào tháng 2 và 10,72 triệu vào tháng 5. Khi tổng hợp sai số theo từng bản ghi, tháng 5 đóng góp gần gấp đôi tháng 2. Cần theo dõi thêm hiệu năng theo quý để nhận diện biến động theo thời gian.

## EDA 2 | Khoảng cách và thời gian còn lại

Trong mẫu 320.000 bản ghi PREP_27, nhóm dưới 25 hải lý có trung vị 2,92 giờ và trung bình 58,45 giờ. Chênh lệch lớn cho thấy một số hành trình gần bến vẫn kéo dài. Khi chốt lịch cho tàu ở gần cảng, cần xem thêm khoảng dự báo. Mẫu này chỉ dùng để phân tích khoảng cách.

## EDA 3 | Cơ cấu bản ghi theo mã loại tàu

Mã 70 và 80 chiếm khoảng 73,64% số bản ghi PREP_27. Khi đánh giá trên toàn bộ dữ liệu, hai mã này có ảnh hưởng lớn. Nên đối chiếu thêm sai số của những mã ít gặp trước khi áp dụng cho các nhóm đó.

## EDA 4 | Trạng thái AIS

Tỷ trọng mã 0 tăng từ 58,98% ở RAW_18 lên 98,67% ở PREP_27. Mã 5 và mã 1 không còn bản ghi ở PREP_27. Vì vậy, kết quả thực nghiệm chủ yếu phản ánh các bản ghi ở trạng thái 0. Việc suy rộng sang giai đoạn tàu neo hoặc đã cập bến cần dữ liệu riêng.

## EDA 5 | Phân bố thời gian còn lại theo quý

Trong 96.998.859 bản ghi PREP_27, H1 chiếm 44,68% ở Q1 và 33,08% ở Q2. Tỷ trọng H4 tăng từ 8,88% lên 21,62% giữa hai quý này. Khi so sánh MAE giữa các quý, cần xem cả cơ cấu thời gian dự báo vì H4 có sai số lớn hơn nhiều so với H1. Đơn vị thống kê là bản ghi AIS, một chuyến có thể đóng góp nhiều bản ghi.

## EDA 6 | Tỷ lệ bản ghi thiếu ít nhất một trường

Tỷ lệ được tính bằng 100% trừ completeness_rec_all_pct của từng phiên bản. Q1 giảm từ 4,65% xuống 0,46%. Q3 có tỷ lệ thiếu sau xử lý cao nhất, 3,90%. RAW_18 và PREP_27 khác cả số trường và số dòng, nên chênh lệch phản ánh toàn bộ quy trình chọn lọc và xử lý dữ liệu.

## Fig3 | Đóng góp của từng cấu hình CatBoost

Delta MAE bằng MAE thử nghiệm trừ MAE đối chứng, tính bằng giờ. Ô âm cho biết MAE giảm. Bảng nhiệt dùng năm khoảng với M4, C2, C3 cập nhật theo quy ước cuối tài liệu, đối chứng B0, riêng M2 dùng V0 và M6 dùng V0c. M8 EXP2 giảm MAE trên cả năm khoảng, từ 0,23 giờ ở H1 đến 7,30 giờ ở H4. M7 Adaptive giữ nguyên MAE điểm, cần đánh giá thêm độ bao phủ và độ rộng khoảng. Phần C0-C3 bên dưới dùng combined_3seed_mean_std.csv ở phạm vi All với C0 làm đối chứng.

## Fig5 | Phân bố sai số có dấu

Sai số bằng thời gian dự báo trừ thời gian thực. Biểu đồ hiển thị phân vị 1 đến 99 của hai mẫu gộp ở từng khoảng. Thống kê trong CSV dùng toàn bộ mẫu. Tại H4, trung vị sai số của B0 CatBoost là -279,35 giờ và của C3 XGBoost là -283,45 giờ. Cả hai có xu hướng dự báo tàu đến sớm ở nhóm này, cần thận trọng khi dùng để bố trí cầu cảng dài hạn.

## Fig6 | MAE và tỷ lệ dự báo lệch tối đa 3 giờ

Ở H1, B0 XGBoost đạt MAE 5,94 giờ và Within_3h 41,08%, còn C3 XGBoost đạt 3,94 giờ và 58,80%. Tại H4, MAE tương ứng là 435,15 và 435,21 giờ. Trục MAE dùng thang log. Hình 5 và 6 so sánh các tập đánh giá riêng, có số dòng khác nhau giữa B0 và C3. Kết luận về ý nghĩa thống kê cần dùng bảng ghép cặp.

## Fig9 M7+ | Độ bao phủ, độ rộng và chi phí cầu cảng

Mỗi hình ứng với một mô hình trong m7plus.csv. Đường tham chiếu độ bao phủ là 90%. Với CatBoost tại H1, E4 Asym Norm đạt PICP 95,22%, MPIW 134,25 giờ và chi phí kỳ vọng 18.519,56 USD. Tại H4, PICP giảm còn 69,03% và chi phí lên 276.030,18 USD, cao hơn E0 Adaptive ở mức 189.683,04 USD. Khi đưa vào slide ROI, ghi rõ tên mô hình hoặc phạm vi tổng hợp.

### Hình tổng hợp dùng cho ROI và slide

Hình fig9_m7plus_7models lấy trung bình số học của bảy mô hình trong từng khoảng. E4 Asym Norm có chi phí kỳ vọng lần lượt 18.587, 37.296, 55.005, 90.944 và 276.640 USD từ H1 đến H4. Đây là mức chi phí, không phải khoản tiết kiệm. Ở H3, độ bao phủ chỉ đạt 87,05%, thấp hơn mục tiêu 90% dù chi phí thấp hơn E0 Adaptive. Ở H4, E4 vừa có chi phí cao hơn E0 Adaptive (190.290 USD), vừa có độ bao phủ thấp hơn (68,89% so với 83,48%). Kết quả ủng hộ việc đánh giá từng khoảng riêng trước khi chọn phương án điều độ.

## Nguồn và tái lập

- EDA 1-4 dùng các bảng tháng, mẫu khoảng cách, mã tàu và trạng thái trong 05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung của nhóm. Đây là bộ hình mới thay cho các hình EDA 100 DPI. Các tệp CSV đi kèm giữ nguyên tên nguồn.

- EDA 5-6 dùng CPU01_EDA và dama_quarterly_before_after_summary.csv. Fig3 và Fig6 dùng CPU02 với benchmark_5horizons_mean_std.csv, combined_3seed_mean_std.csv và benchmark_5horizons_all_runs.csv.

- Fig5 dùng CPU03_Fig5_FromSource. Tệp fig5.csv lưu thống kê tổng hợp. Muốn vẽ lại đường phân bố cần dự báo từng dòng của hai cấu hình. Chạy generate_buoc4_fig5_fig6.py với tham số là thư mục chứa hai tệp dự báo trong seed_42, hoặc chạy notebook CPU03 với AIS và RTMA.

- Các hình theo mô hình dùng CPU04_M7plus và m7_plus_summary_12strata.csv. Hình tổng hợp dùng m7plus.csv. Chạy python Ma_nguon/ve_bieu_do.py để dựng lại EDA 1-6, Fig3, Fig6 và Fig9 từ Du_lieu. Cần pandas, numpy và matplotlib.

- Fig7 và Fig8 trong BT2_TV03 là bản gốc của nhóm dùng cho BT2. Fig7 đối chiếu sáu chiều DAMA theo quý. Fig8 trình bày AccTEMPO.

## Cập nhật RTMA Q1–Q4 cho Phần 4 và Phần 6

AccTEMPO V2_Enriched_M3_M4 đạt M1 trung bình 0,8188 ± 0,0011, tăng 0,0494 so với bản cũ và cao hơn V1_Prep27_Clean (0,8144).

![AccTEMPO](fig8_acctempo_diagnostic_plane.png)

Với CatBoost, C2 đạt MAE toàn tập 106,611 giờ và WAPE 71,971%. C3 đạt MAE 21,038 giờ trong 168 giờ cuối. Thứ hạng SHAP Fold 3, seed 42 giữ nguyên.

Hình 3 dùng MAE CatBoost. Với M4, C2 và C3, bốn khoảng đầu lấy trung bình đều các bảng theo fold ở mục 3.2 rồi trừ B0 của benchmark năm khoảng. Riêng H4 dùng GT168_MAE_Mean của cả hai phía trong wape_mase_summary_3seeds.csv. Đây là đối chiếu mô tả giữa các bảng tổng hợp. Các dòng còn lại giữ nguồn benchmark cũ.

![Đợt 24](Dot24_C3_TPE.png)

Trong 78 cấu hình sau cập nhật RTMA, CatBoost trộn theo mức bất đồng dẫn đầu Fold 1 và 2 với MAE 19,840 và 18,788 giờ. XGBoost trộn hai checkpoint dẫn đầu Fold 3 với 19,679 giờ. Trong nhóm macro_hours, XGBoost sau TPE đạt 19,988, 19,384 và 19,989 giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Ở Đợt 27, CatBoost quantile_log có MAE gộp trong 168 giờ cuối lần lượt là 20,869, 19,696 và 20,272 giờ theo thứ tự Fold 1, 2 và 3.

[Đối chiếu RTMA Q1–Q4](https://github.com/vokien/-n-DS317/blob/0d5463420a625d2da3fa909895362c6f3ae7f066/03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

Đợt 25 là đối chứng trước khi cập nhật RTMA. Lịch sử AIS ba giờ cải thiện nhẹ kết quả CatBoost và LightGBM theo mae_log. Chi tiết physical và ordinal đặt ở phụ lục.
