# TV04 cập nhật kết quả RTMA Q1–Q4

[Đối chiếu RTMA Q1–Q4](https://github.com/vokien/-n-DS317/blob/0d5463420a625d2da3fa909895362c6f3ae7f066/03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md)

## TV05 và TV06 · Chương 5

Dùng bảng 5.4 và 5.5 trong bản Word hoặc Markdown. Với CatBoost, C2 đạt MAE toàn tập 106,611 giờ và WAPE 71,971%. C3 đạt MAE 21,038 giờ trong 168 giờ cuối. Thứ hạng SHAP Fold 3, seed 42 giữ nguyên.

## TV07 · Phần 4

AccTEMPO V2_Enriched_M3_M4 đạt M1 trung bình 0,8188 ± 0,0011, tăng 0,0494 so với bản cũ và cao hơn V1_Prep27_Clean (0,8144).

## TV07 · Phần 6

Hình 3 dùng MAE CatBoost. Với M4, C2 và C3, bốn khoảng đầu lấy trung bình đều các bảng theo fold ở mục 3.2 rồi trừ B0 của benchmark năm khoảng. Riêng H4 dùng GT168_MAE_Mean của cả hai phía trong wape_mase_summary_3seeds.csv. Đây là đối chiếu mô tả giữa các bảng tổng hợp. Các dòng còn lại giữ nguồn benchmark cũ.

Trong 78 cấu hình sau cập nhật RTMA, CatBoost trộn theo mức bất đồng dẫn đầu Fold 1 và 2 với MAE 19,840 và 18,788 giờ. XGBoost trộn hai checkpoint dẫn đầu Fold 3 với 19,679 giờ. Trong nhóm macro_hours, XGBoost sau TPE đạt 19,988, 19,384 và 19,989 giờ. Bảng Đợt 24 không có XGBoost mặc định sau cập nhật.

Ở Đợt 27, CatBoost quantile_log có MAE gộp trong 168 giờ cuối lần lượt là 20,869, 19,696 và 20,272 giờ theo thứ tự Fold 1, 2 và 3.

Dùng fig3.png cho năm khoảng. Hình fig3_delta_ablation_m1_m7 là bản đối chiếu gốc của nhóm. Bảng time_group_4horizons_fold3_seed42.csv gộp 24–72 giờ, chỉ dùng kiểm tra Q4.
