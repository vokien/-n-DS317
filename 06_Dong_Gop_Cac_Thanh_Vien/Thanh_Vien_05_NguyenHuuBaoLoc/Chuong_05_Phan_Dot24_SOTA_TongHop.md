# Chương 5 - Mục tinh chỉnh siêu tham số, trộn checkpoint và đối chiếu mô hình bài báo

> Người biên soạn: Nguyễn Hữu Bảo Lộc (TV05), theo `Hướng dẫn cập nhật phân công theo các thực nghiệm mới từ M7+.md` (mục 1: chỉ giữ Đợt 24, đối chứng ngắn SOTA Đợt 15-16 và tóm lược Đợt 25-27 trong nội dung chính; bảng đầy đủ ở Phụ lục). Số liệu Đợt 16, 24, 25, 26 và 27 là bản sau khi chạy lại RTMA `q1..q4` (PR #40 và PR #42, đối chiếu tại `03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/So_Sanh_Truoc_Sau_RTMA_q1_q4.md`); Đợt 15 không dùng RTMA nên giữ nguyên. Nguồn bảng: `16_C3_Paper_Models/results/tong_hop_C3_va_cac_mo_hinh_bai_bao.md`, `24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md`, `25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md`, `26_C3_Remaining_6Models/results/tong_hop_mae_exp26.md`. Mọi ô MAE là trung bình 3 seed (42, 100, 999), đơn vị giờ.

## Tinh chỉnh siêu tham số và trộn checkpoint (Đợt 24)

Sau khi C3 được xác lập là tổ hợp module tốt nhất, nhóm thử hai hướng cải tiến trên cả 7 mô hình. Thứ nhất, tinh chỉnh siêu tham số bằng Optuna với bộ lấy mẫu TPE, 30 lượt cho mỗi mô hình, chọn trên tập `Val_ES` của từng fold. Thứ hai, thay đổi cách chọn mô hình cuối: ngoài một checkpoint dừng sớm theo MAE trên thang log (`mae_log`) hoặc MAE trung bình theo khoảng (`macro_hours`), nhóm lưu hai hoặc ba checkpoint ở các số cây khác nhau và trộn dự báo theo tập hiệu chuẩn `Val_Cal`. Biến thể `disagreement_grouped_mix` chọn trọng số trộn theo nhóm mức bất đồng giữa các checkpoint. Tổng cộng 78 cấu hình được đánh giá trên cùng tập `Eval` (mã băm khớp ở cả 9 cặp fold và seed).

**Bảng 5.a.** Cấu hình tốt nhất của Đợt 24 so với C3 mặc định và cấu hình dùng cho Web Demo (MAE theo giờ).

| Fold | Cấu hình | 0-24h | 24-48h | 48-72h | 72-168h | Gộp ≤ 168h |
|---|---|---:|---:|---:|---:|---:|
| 1 | `cat_tpe_disagreement_grouped_mix` | 5.183 | 13.194 | 21.195 | 53.537 | **19.840** |
| 1 | CatBoost `quantile_log` (Demo, Đợt 27) | **4.139** | 14.093 | 25.654 | 56.506 | 20.869 |
| 2 | `cat_tpe_disagreement_grouped_mix` | 4.408 | 11.967 | 21.072 | 52.883 | **18.788** |
| 2 | CatBoost `quantile_log` (Demo, Đợt 27) | 3.383 | 12.597 | 23.833 | 56.759 | 19.696 |
| 3 | `xgb_tpe_two_checkpoint` | 4.152 | 13.261 | 22.237 | 53.533 | **19.679** |
| 3 | `cat_tpe_disagreement_grouped_mix` | 4.155 | 13.224 | 22.033 | 53.782 | 19.702 |
| 3 | CatBoost `quantile_log` (Demo, Đợt 27) | **3.295** | 13.309 | 25.210 | 55.955 | 20.272 |

Bảng 5.a cho thấy hai kết quả. Trộn checkpoint giảm MAE gộp `≤ 168h` thêm 1.1 đến 1.7 giờ so với C3 XGBoost một checkpoint (21.573, 20.465 và 20.796 giờ ở ba fold), chủ yếu nhờ các khoảng 48-72 giờ và 72-168 giờ. Ngược lại, ở khoảng H1 [0, 24] giờ, các cấu hình trộn checkpoint không tốt hơn; cấu hình hồi quy trung vị trên thang log (`quantile_log`, Đợt 27) có MAE thấp nhất ở Fold 1 và Fold 3 trong toàn bộ 79 cấu hình, và ở Fold 2 chỉ kém cấu hình TFT tốt nhất 0.13 giờ. Vì khoảng H1 quyết định điều động hoa tiêu, tàu lai và nhân công, nhóm chọn CatBoost `quantile_log` cho Web Demo; các cấu hình trộn checkpoint được giữ làm phương án nâng cấp khi hạ tầng cho phép nạp nhiều mốc cây (Chương 6).

## Đối chiếu với các mô hình tái lập từ công trình liên quan (Đợt 15-16)

Để so sánh với các công trình ở Chương 2 trên cùng dữ liệu và giao thức, nhóm tái lập chín mô hình theo mô tả trong các bài báo (LightGBM, XGBoost, CatBoost, Random Forest, stacking GBDT theo Chu và cs., VATP theo Abdi và Amrit, GRU, TCN, BiLSTM có attention). Siêu tham số được chọn bằng Optuna 25 lượt trên Q1 (Đợt 07), sau đó chạy đủ 3 fold và 3 seed trên 20 đặc trưng nền với mục tiêu gốc (Đợt 15).

**Bảng 5.b.** Mô hình tái lập tốt nhất so với cấu hình của đề tài (MAE theo giờ).

| Fold | Mô hình tái lập tốt nhất (gộp ≤ 168h) | Gộp ≤ 168h tái lập | 0-24h tái lập tốt nhất | Đợt 24 tốt nhất (gộp ≤ 168h) | Demo 0-24h |
|---|---|---:|---:|---:|---:|
| 1 | VATP (CNN, Attention, LSTM) | 23.656 | 5.257 | 19.840 | 4.139 |
| 2 | TCN | 22.249 | 4.737 | 18.788 | 3.383 |
| 3 | VATP (CNN, Attention, LSTM) | 21.484 | 3.989 | 19.679 | 3.295 |

Trên cả ba fold, cấu hình tốt nhất của đề tài có MAE gộp `≤ 168h` thấp hơn mô hình tái lập tốt nhất từ 1.8 đến 3.8 giờ, và cấu hình Demo có MAE khoảng H1 thấp hơn từ 0.7 đến 1.4 giờ. Mô hình stacking GBDT tái lập theo Chu và cs. cho sai số bất thường (MAE gộp trên 100 giờ ở cả ba fold) với bộ siêu tham số chọn trên Q1, nên không được dùng để kết luận về phương pháp gốc. Khi đưa các mô hình bài báo lên tiền xử lý C3 với mục tiêu log (Đợt 16), nhóm GBDT cải thiện rõ (ví dụ XGBoost Fold 1 từ 24.392 xuống 21.413 giờ), cho thấy phần lớn lợi ích đến từ tiền xử lý và đặc trưng của đề tài chứ không chỉ từ lựa chọn thuật toán.

## Tóm lược các thực nghiệm mở rộng Đợt 25-27

- **Đợt 25** mở rộng ba nhóm biến thể (phần dư vật lý, lịch sử AIS theo cửa sổ 3-12 giờ, phân tầng thứ bậc) cho 6 mô hình còn lại. Cửa sổ lịch sử 3 giờ chỉ cải thiện nhẹ cho LightGBM và CatBoost ở cả ba fold (LightGBM 21.641, 20.568, 20.771 giờ; giảm dưới 0.25 giờ so với C3 `mae_log`); hai biến thể phần dư vật lý (25.078 đến 29.739 giờ) và phân tầng thứ bậc (20.704 đến 24.631 giờ) đều kém hơn C3.
- **Đợt 26** hoàn tất các nhánh còn lại trên đủ 7 mô hình. Hồi quy trung vị trên thang log (`quantile_log`) tốt hơn `mae_log` ở 18 trên 21 cặp mô hình và fold (ngoại lệ: TFT Fold 1 và Fold 3, Bi-LSTM Fold 2; CatBoost Fold 2 còn 19.696 giờ), nhưng không cấu hình nào của Đợt 26 vượt cấu hình trộn checkpoint tốt nhất của Đợt 24 ở MAE gộp `≤ 168h`. Hồi quy tuyến tính tự do trên tập hiệu chuẩn để kết hợp nhiều nguồn dự báo làm sai số bùng nổ (100.851 đến 152.607 giờ) do đuôi dài của `Target_Hours`; cả 126 lượt hiệu chỉnh trung vị (6 biến thể, 7 mô hình, 3 fold) đều làm tăng MAE khoảng H1.
- **Đợt 27** huấn luyện lại CatBoost `quantile_log` đủ 3 seed và 3 fold kèm bộ hiệu chuẩn M7+ riêng để xuất trọng số cho Web Demo (Bảng 5.a).

Một nhánh thực nghiệm (Đợt 20, kết hợp tuyến tính học trên chính dự báo trong mẫu huấn luyện) bị dừng và loại khỏi mọi bảng xếp hạng do rò rỉ dữ liệu. Bảng đầy đủ của Đợt 07 đến Đợt 26 (3 fold, 7 mô hình) được trình bày ở Phụ lục.
