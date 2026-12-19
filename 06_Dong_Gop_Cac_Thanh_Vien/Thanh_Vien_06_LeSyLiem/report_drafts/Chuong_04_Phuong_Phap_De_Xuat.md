# CHƯƠNG 4. PHƯƠNG PHÁP ĐỀ XUẤT VÀ THIẾT KẾ THỰC NGHIỆM

Chương này trình bày giải pháp kỹ thuật xuyên suốt của đề tài *Dự báo thời điểm cập bến (ETA - Estimated Time of Arrival)* tại hệ thống cảng biển Mỹ thuộc nhóm *DS317.R11* (Nhóm 03): từ kiến trúc dữ liệu lớn 7 thành phần, thiết kế 7 mô hình dự báo, chuỗi cải tiến chống sai số *B0 -> M1..M8 -> C1..C3*, tối ưu siêu tham số *Optuna TPE*, cơ chế trộn đa checkpoint, cho tới kịch bản kiểm chứng chống rò rỉ dữ liệu và bảng ngưỡng nghiệm thu 2 tầng.

## 4.1. Kiến trúc dữ liệu lớn 7 thành phần và kho dữ liệu hình sao

Để xử lý *320,776,922* bản tin định vị tàu biển *AIS* (hệ thống tự động nhận dạng vị trí, tốc độ, hướng đi của tàu) kết hợp thời tiết biển *NOAA RTMA 2025* trên hạ tầng hạn chế bộ nhớ, nhóm thiết kế luồng *7 thành phần* nối tiếp theo định hướng *Delta Lakehouse* (kiến trúc hợp nhất xử lý theo lô và theo luồng trên tệp cột *Apache Parquet*). Định hướng này được chọn thay cho *Lambda* (dễ lệch logic do phải nuôi hai luồng mã song song) và *Kappa* (khó gán nhãn ngược khi phải quét lại dữ liệu lịch sử để xác định thời điểm tàu cập bến thực tế *ATB*). Hai trục xuyên suốt gồm điều phối quy trình và giám sát chất lượng dữ liệu theo 6 chiều *DAMA*.

```mermaid
flowchart LR
    S["1. Nguon du lieu\nNOAA AIS 2025 + RTMA GRIB2"] --> I["2. Thu thap\nTai cuon chieu 1.5M dong/ngay"]
    I --> ST["3. Luu tru Medallion\nBronze / Silver / Gold Parquet"]
    ST --> P["4. Xu ly 2-Pass\nTach chuyen, loc Q1..Q4_PURE"]
    P --> E["5. Lam giau & AI\nEngine v2.1 (7 mo hinh, M1-M8, C1-C3)"]
    E --> SV["6. Phuc vu\nStar Schema + Streamlit 4 Tab"]
    SV --> BU["7. Nguoi dung\nDieu do ben, Hoa tieu, Quan ly cang"]
    G["Quan tri & DAMA DQ\n(But danh hoa MMSI, PSI, Zero Leakage)"] -.-> I
    G -.-> ST
    G -.-> P
    G -.-> E
    G -.-> SV
```

*Bảng 4.1. Kiến trúc dữ liệu lớn 7 thành phần (mô phỏng Delta Lakehouse).*

| Thành phần | Công nghệ triển khai | Tầng Medallion | Vai trò chính |
| :--- | :--- | :--- | :--- |
| 1. Nguồn dữ liệu | NOAA AIS 2025 (365 tệp .csv.zst), RTMA 2025 (12 biến) | Nguồn ngoài | Tọa độ, tốc độ tàu và thời tiết biển theo tọa độ-giờ |
| 2. Thu thập (Ingest) | Python streaming, zstandard, lô 1.5M dòng/ngày | Nạp Bronze | Tránh tràn RAM khi giải nén ~81.5 GB thô |
| 3. Lưu trữ (Store) | Apache Parquet (Snappy) 4 quý, JSON manifest | Bronze / Silver / Gold | Lưu dạng cột đọc nhanh; sẵn sàng bọc _delta_log |
| 4. Xử lý (Process) | Pandas, PyArrow, NumPy (2 lượt rolling stream) | Bronze -> Silver | Khử nhiễu, tách trip_id, loại chuyến vượt biên quý |
| 5. Làm giàu & AI | XGBoost, LightGBM, CatBoost, PyTorch, Optuna, SHAP | Silver -> Gold | 7 mô hình, M1-M8, hiệu chuẩn M7+, quy đổi USD |
| 6. Phục vụ (Serve) | Streamlit (app.py), Plotly, trọng số .cbm/.json/.txt | Gold / Semantic | Lịch cầu bến, biên 90%, giám sát DAMA/PSI |
| 7. Người dùng cuối | Điều độ bến, hoa tiêu, quản lý ca bốc xếp | Quyết định | Chốt bến (-48h), hoa tiêu (-3h), ca ILWU 12 người |

*Kho dữ liệu hình sao (Star Schema):* Theo quy trình Kimball & Ross (2013), tầng *Gold* phục vụ báo cáo quản trị (*BI*) gồm *1 bảng Fact* (*Fact_Voyage_ETA_Dispatch*, hạt: 1 bản tin của 1 chuyến ứng với 1 cấu hình mô hình) nối với *5 bảng Dim*: *Dim_Time* (mốc giờ, quý, cờ mùa đông Q4), *Dim_Vessel* (mã *bút danh hóa* SHA-256 *Vessel_Hash_ID*, loại tàu, kích thước), *Dim_Berth_Voyage* (chuyến, tọa độ bến, khoảng thời gian), *Dim_Weather_RTMA* (12 biến *RTMA*, cờ thiếu) và *Dim_Model_Experiment* (biến thể, mô hình, Fold). Các chỉ số tỷ lệ như *Within_3h (%)* hay *PICP_90 (%)* tính từ tổng cờ nhị phân (*SUM(flag)/SUM(obs_count)*) để tránh sai số trung bình cộng của tỷ lệ.

*(Ghi chú bố cục: hai sơ đồ 300 DPI tách rời gồm Kiến trúc 7 thành phần và Star Schema sẽ được chèn bổ sung ngay sau Hình 4.1 nếu TV04 xuất thêm.)*

![Sơ đồ tổng thể pipeline Engine v2.1 chuẩn 3 Seeds](../Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/fig1_engine_v2_architecture.png)

*Hình 4.1. Sơ đồ tổng thể kiến trúc pipeline Engine v2.1 (3 Seeds: 42, 100, 999). Ghi chú minh bạch: ảnh gốc được xuất ở mốc pre-RTMA 2026-12-10 nên một số nhãn số minh họa trên ảnh (ví dụ 106.12h, 20.89h, R2=0.2237) và cách gọi cũ đã được cập nhật trong các bảng số liệu chính thức sau bản vá RTMA q1..q4 tại Mục 4.2-4.5 (C2 CatBoost All = 106.6108h, C3 XGBoost LE_168h = 20.9445h, bút danh hóa MMSI, hệ 5 khoảng rời).*

## 4.2. Thiết kế 7 mô hình dự báo và cấu hình siêu tham số chuẩn 3-Seed

Bài toán dự báo *ETA* vừa chịu ảnh hưởng bởi các đặc trưng dạng bảng (khoảng cách tới bến, thông số tàu, thời tiết) vừa mang tính chuỗi thời gian (quỹ đạo tốc độ giảm dần khi vào cảng). Do đó, nhóm triển khai song song *2 họ thuật toán gồm 7 mô hình*, đối chiếu với đường cơ sở tuyến tính *Ridge Regression* (nền tảng Lab 3) và *Dummy Median* (trung vị ngây thơ).

- *Nhóm cây quyết định tăng cường gradient (GBDT - 3 mô hình):* *XGBoost*, *LightGBM* và *CatBoost*. Các mô hình này ghép nhiều cây quyết định nông liên tiếp để học sai số còn sót lại, xử lý tốt giá trị khuyết thiếu, chịu nhiễu cảm biến tốt và suy luận nhanh trên dữ liệu bảng lớn.
- *Nhóm học sâu chuỗi thời gian và đồ thị (Deep Learning - 4 mô hình):* *Bi-LSTM* (mạng hồi quy hai chiều đọc chuỗi 12 bước quá khứ), *PatchTST* (mạng *Transformer* gom chuỗi thành từng đoạn ngắn *patch* để giảm nhiễu điểm), *TFT* (*Temporal Fusion Transformer* có bộ chọn biến tự động *VSN* và cơ chế chú ý *Attention*), và *ST-GNN* (mạng đồ thị không gian-thời gian nhân quả tự xây ma trận liên hệ giữa 12 bước trong cùng một chuyến, không trộn chéo tương lai).

*Bảng 4.2. Tóm tắt kiến trúc, siêu tham số cố định và thời gian huấn luyện chuẩn 3-Seed (nguồn: parameters_summary_3seeds.csv, pre-RTMA 2026-12-10; riêng MAE sau vá RTMA xem Bảng 4.5).*

| Mô hình | Họ / Năm gốc | Kiến trúc & siêu tham số chính (chuẩn 3-Seed) | Số vòng / Device | Train TB B0 (s) | Train TB C3 (s) |
| :--- | :--- | :--- | :--- | ---: | ---: |
| XGBoost | GBDT (2016) | tree_method=hist, max_depth=6, lr=0.05, subsample=0.8 | TB 187.6 (B0) / 259.4 (C3) - CPU | 94.29 | 253.45 |
| LightGBM | GBDT (2017) | Leaf-wise, num_leaves=63, lr=0.05, n_estimators<=1500 | TB 313.3 (B0) / 355.1 (C3) - CPU | 86.61 | 175.23 |
| CatBoost | GBDT (2018) | Cây đối xứng, depth=6, lr=0.05, early_stopping=100 | TB 396.6 (B0) / 414.2 (C3) - CPU | 193.83 | 249.76 |
| Bi-LSTM | DL chuỗi (1997) | 2 tầng hidden=64, MLP 128->32->1, seq_len=12, FP32 | batch=512, AdamW lr=1e-3 - GPU | 47.07 | 38.35 |
| PatchTST | DL Transformer (2023) | seq_len=12, patch_len=4, Linear+LayerNorm+Encoder, FP32 | batch=512, AdamW lr=1e-3 - GPU | 50.58 | 31.19 |
| TFT | DL chú ý (2021) | VSN + LSTM + MultiheadAttention + cổng GRN, FP32 | batch=512, AdamW lr=1e-3 - GPU | 57.63 | 38.08 |
| ST-GNN | DL đồ thị (2019) | Đồ thị nhân quả nội chuỗi [B, 12, 12], FP32 | batch=512, AdamW lr=1e-3 - GPU | 25.82 | 22.07 |

*Ghi chú kỹ thuật:* Cả 4 mô hình học sâu đều huấn luyện ở độ chính xác *FP32* thuần (tắt *FP16* để tránh sai số số học ở đuôi dự báo dài), dùng bộ đệm vòng *250,000* mẫu mỗi *epoch*, hàm giảm tốc *ReduceLROnPlateau* và dừng sớm với *patience = 5*.

## 4.3. Chuỗi nâng cấp pipeline, Optuna TPE, trộn đa checkpoint và nhánh triển khai Quantile

Thay vì ghép toàn bộ kỹ thuật cùng lúc mà không rõ phần nào thực sự có ích, nhóm áp dụng thực nghiệm *bóc tách từng mô-đun (ablation study)* đi từ cơ sở *B0* qua 8 mô-đun *M1..M8* tới 3 tổ hợp *C1..C3*, rồi tiếp tục nâng cấp bằng tối ưu siêu tham số và trộn đa điểm lưu mô hình (*checkpoint*).

*1) Lộ trình B0 -> M1..M8 -> C1..C3:*
- *B0 (20 đặc trưng gốc):* Đường cơ sở sạch từ bảng *PREP_27* để đo đóng góp thuần của mọi cải tiến phía sau.
- *M1 (Ngoại lai) & M2 (Điền khuyết):* M1 cắt bước nhảy GPS phi vật lý theo luật nhân quả; M2 lấp thiếu 3 cấp (*ffill* tối đa 6h, nội suy, hình học cảng) chỉ khớp trên tập *Train*.
- *M3 (Đặc trưng 22 -> 40 biến):* Thêm khoảng cách/góc hướng tới bến (G1), thủy động lực (G2), *ETA* phi tuyến (G3), vi phân tốc độ-quãng đường (G4) và thống kê trượt (G5).
- *M4 (Thời tiết RTMA, +12 -> 32 biến):* Ghép nhiệt độ, áp suất, tầm nhìn, gió giật và gió ngược/ngang theo tọa độ-giờ.
- *M5 (Chọn lọc & log1p):* Kết hợp *Mutual Information* với *log1p(y) = ln(1+y)* để giảm sai số tương đối ở tàu gần cảng (*<=168h*). Do *bất đẳng thức Jensen* (nghịch đảo *exp* lệch ở đuôi dài), *C3* mạnh ở *<=168h* còn *C2* (không *log1p*) tốt hơn ở *>168h*.
- *M6 (Mất mát bất đối xứng):* Phạt nặng dự báo sớm (*y_hat < y*, gây chờ việc không tải). Biến thể *V3_a2.5* huấn luyện với *w_early = 1 + alpha = 3.5* (khác độ đo đánh giá *AsymCost w = 2.5* ở Mục 4.5).
- *M7 & M7+ Safe Conformal (Khoảng tin cậy 90%):* *M7* chia 8 cụm phần dư cấp khoảng *[L, U]*. *M7+* tách tàu chạy/neo (*p_dwell*), chuẩn hóa *Mondrian* và hiệu chỉnh bất đối xứng (*E4_Asym_Norm_0.030_0.070*) để thu hẹp đệm *MPIW* mà vẫn giữ *PICP_90 >= 90%*.
- *M8 (Gom cụm hành trình):* Gắn nhãn *K-Means* chuỗi thời gian (BT5) giúp nhận diện chuyến tương đồng.
- *C1 -> C2 -> C3 (40 -> 57 biến):* *C1* = *M1+M2+M3+M7* (40 biến); *C2_Plus_M4_M8* thêm *M4, M8* (57 biến, dẫn đầu *All* và *>168h*); *C3_Full_Log1p* thêm *log1p* (57 biến, dẫn đầu *LE_168h*).

*2) Optuna TPE (Đợt 21-24):* Thuật toán tìm kiếm xác suất *Optuna TPE* chạy *30 lượt thử/Fold* cho 6 mô hình (18 *study* đạt *30/30* ở seed 42; *XGBoost* kế thừa Đợt 22-23), tối ưu *Val_ES macro_hours* (sai số đều trên *<=168h*) để tránh bị tàu *>168h* chi phối.

*3) Trộn đa checkpoint (Đợt 18 & 24):* Mỗi lần huấn luyện lưu ảnh chụp trọng số (*checkpoint*) tối ưu cho từng mục tiêu con (*mae_log*, *macro_hours*, *short_hours*). *two_checkpoint* trộn 2 điểm lưu; *three_checkpoint* trộn 3 điểm theo dải *ETA*; *disagreement_grouped_mix* học trọng số pha *a* trong [0, 1] trên *Val_Cal* theo dải *ETA* và mức đồng thuận/bất đồng hai dự báo. Trên trung bình 3 Fold Đợt 24, *LE_168h* của *CatBoost* giảm từ *21.038h* (*cat_c3_mae_log*) xuống *19.443h* (*cat_tpe_disagreement_grouped_mix*, giảm *1.595h*), *LightGBM* còn *19.564h* và *XGBoost* còn *19.599h*.

*4) Nhánh Demo CatBoost | quantile_log (Đợt 26-27):* Đợt 26 rà soát 7 mô hình (99/99 notebook, 1,899 dòng khớp *eval_sha256*). Đợt 27 đóng gói *C3_Full_Log1p + CatBoost (Quantile:alpha=0.5, target=log1p)* (57 biến) bền vững ngoại lai: 3-Seed *LE_168h* đạt *20.869h* (F1), *19.696h* (F2), *20.272h* (F3); tệp *.cbm* nặng ~*1.18 MB* kèm calibrator *M7+* riêng, suy luận 3,000 dòng mẫu trong *268.3 ms*.

## 4.4. Kịch bản thực nghiệm chống rò rỉ dữ liệu (Zero Leakage)

Mọi thiết kế đánh giá đều tuân thủ nguyên tắc *không để thông tin tương lai hoặc tập kiểm thử lọt vào bước huấn luyện*. Quy mô dữ liệu chuẩn đi từ *320,776,922* dòng thô *NOAA AIS 2025* (13.15 GB nén) qua *208,622,888* dòng *RAW_18* còn *96,998,859* dòng sạch *PREP_27* (*102,050* chuyến, *11,632* tàu thương mại lớn). Định danh tàu và chuyến đều được *bút danh hóa* (*Vessel_Hash_ID*, *Trip_Hash_ID*).

*Bảng 4.3. Giao thức kiểm chứng mở rộng theo thời gian (Expanding Window 3 Folds x 3 Seeds).*

| Fold kiểm chứng | Tập Train / Val_ES / Val_Cal (80/10/10 theo trip_id) | Tập Test độc lập (Eval) | Mục đích kiểm chứng mùa vụ |
| :--- | :--- | :--- | :--- |
| Fold 1 | Quý 1 (Q1/2025: 18,486,710 dòng sạch PREP_27) | Quý 2 (Q2/2025) | Tổng quát hóa từ mùa đông sang mùa xuân |
| Fold 2 | Quý 1 + Quý 2 (46,392,938 dòng PREP_27) | Quý 3 (Q3/2025) | Đánh giá sức bền trước mùa bão hè (ảnh hưởng mạnh của RTMA) |
| Fold 3 | Quý 1 + Quý 2 + Quý 3 (72,806,385 dòng PREP_27) | Quý 4 (Q4/2025: 24,192,474 dòng) | Kiểm thử cuối năm và nguồn xuất trọng số Demo, SHAP |

- *Bốn chốt chặn chống rò rỉ:* (1) Chia nội bộ *80% Train / 10% Val_ES (dừng sớm) / 10% Val_Cal (hiệu chuẩn M7+ và trộn checkpoint)* gom nhóm theo *trip_id* để một chuyến tàu không bao giờ xuất hiện đồng thời ở hai tập; (2) Bật cờ *RECOVER_Q1_RAW_NANS = True* để khôi phục nguyên trạng các ô thiếu gốc của Quý 1 trước khi đưa vào thử nghiệm điền khuyết *M2*, tránh dùng số liệu đã lấp đầy sẵn từ trước; (3) Cô lập *fit/transform*: bộ điền khuyết, bộ chuẩn hóa, ngưỡng lọc ngoại lai, *K-Means* (*M8*) và bộ hiệu chuẩn *Conformal* (*M7+*) chỉ học trên *Train* (hoặc *Val_Cal* riêng cho hiệu chuẩn) rồi áp dụng xuôi lên *Test*; (4) Cố định *3 hạt giống ngẫu nhiên [42, 100, 999]* tạo thành *9 lượt chạy* cho mỗi cấu hình và báo cáo *Mean, Std, CV%*.
- *Bản vá thời tiết RTMA q1..q4.parquet:* Nhóm đối soát và vá đồng bộ dữ liệu thời tiết biển trên cả 4 quý *q1..q4.parquet* (tỷ lệ khớp khóa *100.00%*), bảo đảm toàn bộ số liệu *M4*, *C2* và *C3* đều được tái chạy trên nguồn thời tiết thống nhất sau bản vá. Toàn bộ 49 notebook chính được kiểm toán chéo *CPU vs GPU parity* (2,268 lượt) và xác minh *eval_sha256* khớp *100%*.
- *Công cụ và môi trường thực thi:* Hạ tầng *Kaggle Cloud* (*GPU T4/P100* cho 4 mô hình DL, *CPU 4 vCPU / RAM 30 GB* cho 3 mô hình GBDT); phần mềm *Python 3.10+*, *Pandas*, *PyArrow*, *NumPy*, *SciPy*, *Scikit-Learn*, *XGBoost*, *LightGBM*, *CatBoost*, *PyTorch*, *Optuna*, *SHAP* và *Streamlit* cho ứng dụng demo.

## 4.5. Hệ thống độ đo 4 lớp, phân tầng 5 khoảng rời và ngưỡng chấp nhận 2 tầng

Một con số sai số duy nhất trên toàn tập dễ bị chi phối bởi nhóm tàu neo đậu dài ngày (*>168h*). Vì vậy, hệ thống đánh giá tách rời thành *5 khoảng rời* không chồng lấn gồm *H1_LE_24h [0, 24]h* (33.56%, cửa sổ hoa tiêu và tàu lai), *H2a_24_48h (24, 48]h* (17.36%, chốt ca bốc xếp), *H2b_48_72h (48, 72]h* (10.64%, kế hoạch cầu bến trung hạn), *H3_72_168h (72, 168]h* (17.49%, điều tốc ngoài khơi), *H4_GT_168h (>168h)* (20.95%, tàu chờ dài ngày), cùng *3 tầng tổng* (*All*, *LE_168h* chiếm 79.05% và *GT_168h*).

*Bảng 4.4. Hệ thống 4 lớp độ đo đánh giá lựa chọn (tổng hợp từ danh mục 21 độ đo BT4).*

| Lớp đánh giá | Độ đo chính | Ý nghĩa dễ hiểu cho người đọc ngoài ngành |
| :--- | :--- | :--- |
| Lớp 1. Sai số dự báo điểm | MAE, RMSE, WAPE, MASE, Within_3h | Đo sai lệch trung bình theo giờ (MAE), độ nhạy sai số lớn (RMSE), tỷ lệ sai số so với tổng giờ (WAPE), so với dự đoán ngây thơ (MASE) và tỷ lệ đoán trúng biên +-3h |
| Lớp 2. Rủi ro bất đối xứng | AsymCost (w=2.5), Underprediction_pct | Phạt nặng việc đoán sớm khiến tổ công nhân ILWU (682.20 USD/giờ, ca tối thiểu 4h = 2,728.80 USD/tổ/ca) phải chờ việc không tải; tách biệt w=2.5 (đo lường) với w_early=3.5 (huấn luyện M6) |
| Lớp 3. Khoảng an toàn & chi phí | PICP_90, MPIW, Winkler_90, Exp_Berth_Cost_USD | Kiểm tra khoảng dự báo 90% có thực sự chứa 90% chuyến tàu không (PICP_90), độ rộng đệm giữ bến hẹp tới đâu (MPIW) và quy đổi chi phí cầu bến kỳ vọng bằng USD |
| Lớp 4. Kiểm chứng thống kê | Wilcoxon-Holm (p < 0.05), CV% (9 lượt) | Đảm bảo mức cải thiện không do may mắn ngẫu nhiên (kiểm định ghép cặp theo trip_id, hiệu chỉnh Holm-Bonferroni) và độ ổn định qua 9 lượt chạy |

*Khung ngưỡng chấp nhận 2 tầng:* *Tầng 1 (Bắt buộc)* yêu cầu vượt đường cơ sở *B0* ở *LE_168h* và *H1*, giữ *PICP_90 >= 90%* đồng thời thu hẹp *MPIW/ExpCost* và đạt thời gian suy luận *< 2.0s* trên 1 chuyến hoặc 1 lô mẫu demo App. *Tầng 2 (Nghiệm thu)* áp dụng cho nhóm triển khai chính (*3 GBDT* đạt trọn 5 mốc; *4 DL* vượt ngưỡng 58.0h ở *H3*).

*Bảng 4.5. Ngưỡng chấp nhận 2 tầng và kết quả đạt được (sau vá RTMA q1..q4; chi tiết 5 khoảng rời và M7+ ghi nhận mốc pre-RTMA 2026-12-10).*

| Tầng / Hạng mục | Ngưỡng chấp nhận chính | Kết quả đạt được (C3 / C2 / M7+) | Trạng thái |
| :--- | :--- | :--- | :--- |
| H1_LE_24h [0,24]h | Vượt B0 (5.97h); MAE <= 5.0h; WAPE <= 45%; Within_3h >= 55%; PICP >= 90%, MPIW <= 150h | TFT C3: 4.0604h (Within_3h 59.16%); XGB C3: 4.2937h; M7+ E4: PICP 95.62%, MPIW 134.52h (18,587 USD) *(pre-RTMA)* | Đạt vượt ngưỡng |
| H2a_24_48h (24,48]h | Vượt B0 (16.90h); MAE <= 15.0h; WAPE <= 42%; PICP >= 90%, MPIW <= 300h | XGB C3: 14.2145h (WAPE 40.59%); M7+ E4: PICP 96.28%, MPIW 270.22h (37,296 USD) *(pre-RTMA)* | Đạt vượt ngưỡng |
| H2b_48_72h (48,72]h | Vượt B0 (29.61h); MAE <= 27.0h; WAPE <= 45%; PICP >= 90%, MPIW <= 420h | XGB C3: 25.8693h (WAPE 43.88%); M7+ E4: PICP 94.76%, MPIW 394.95h (55,005 USD) *(pre-RTMA)* | Đạt vượt ngưỡng |
| H3_72_168h (72,168]h | Vượt B0 (61.48h); MAE <= 58.0h; WAPE <= 53%; giảm có ý nghĩa trước B0 | CatBoost C3: 56.5078h (WAPE 51.58%); XGB C3: 56.5203h; M7+ E4 ExpCost 90,944 USD (-38.29%) *(pre-RTMA)* | Đạt ngưỡng |
| **LE_168h (Tổng <=168h)** | Vượt B0 (24.23h); MAE <= 22.0h; WAPE <= 50%; PICP >= 90%, giảm >= 50% ExpCost | Sau RTMA q1..q4: XGB C3 20.9445h (CV 3.22%), CatBoost 21.0378h (3.72%), LightGBM 21.1129h (3.16%); M7+ E4 PICP 93.75%, MPIW 309.10h, -65.90% ExpCost *(pre-RTMA)* | **Đạt vượt ngưỡng** |
| H4_GT_168h (>168h) | Vượt B0 (429.66h) bằng C2; không bật E4_Asym_Norm ở H4 | ST-GNN C2: 419.1441h (WAPE 77.61%); giữ E0_Adaptive (190,290 USD) *(pre-RTMA)* | Đạt có điều kiện |
| **Tổng hợp: Kiểm định, Ổn định & SLA** | >=5/7 mô hình thắng 9/9 Holm trên LE_168h; CV% < 5% (GBDT); SLA < 2.0s / chuyến hoặc batch | C3 vs B0 giảm 7/7 (9/9 Holm) ở All/LE_168h/H1; sau RTMA có 5/7 mô hình CV% < 5% ở LE_168h (LGBM 3.16%, XGB 3.22%, ST-GNN 3.63%, Cat 3.72%, PatchTST 4.32%; Bi-LSTM 6.14%, TFT 7.05%; All 7/7 > 5% do mùa vụ); M7+ 663/735 khác biệt 9/9 *(pre-RTMA 2026-12-10)*; Demo 268.3 ms | **Đạt (nhóm chính GBDT)** |

Như vậy, thiết kế phương pháp đáp ứng đồng thời tính chặt chẽ học thuật (*Zero Leakage*, 3 Seeds x 3 Folds, kiểm định *Wilcoxon-Holm*) và khả năng triển khai thực tế tại cảng biển (cảnh báo bất đối xứng *M6*, khoảng an toàn *M7+*, và nhánh *CatBoost | quantile_log* suy luận dưới 0.3 giây trên dữ liệu mẫu Demo).
