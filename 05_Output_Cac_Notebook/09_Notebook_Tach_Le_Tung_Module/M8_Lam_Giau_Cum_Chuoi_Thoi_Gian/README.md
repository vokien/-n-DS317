# Kết Quả Thực Nghiệm Module M8 (3 Seeds): Làm Giàu Cụm & Chuỗi Thời Gian (`M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/`)

Thư mục lưu trữ toàn bộ kết quả chạy **3 seed (`42, 100, 999`)** từ notebook [`DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian_3Seeds.ipynb`](../../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian_3Seeds.ipynb) (thay thế bộ 1-seed cũ).

## Cấu Trúc Tệp Đầu Ra

- `results/`: **52 tệp CSV** gồm 4 bảng tổng hợp 3-seed ở cấp gốc (`m8_v2_master_summary_3seeds.csv`, `m8_v2_master_summary_mean_std.csv`, `m8_v2_master_horizons_3seeds.csv`, `m8_v2_master_horizons_mean_std.csv`) và 48 CSV chi tiết theo từng seed (`seed_42/`, `seed_100/`, `seed_999/`) cho 4 biến thể (`EXP1_TH2a_C8_Cluster`, `EXP2_TH2b_C10_Series`, `EXP3_TH2_Full`, `EXP4_TH2_CleanTrain`).
- `execution_flags/`: **12 tệp `.flag`** (`4` biến thể × `3` seed) xác nhận hoàn tất từng biến thể (được `.gitignore` bỏ qua).
- `m8_v2_results_3seeds.zip`: Gói nén gốc tải từ Kaggle Output (được `.gitignore` bỏ qua).

*Ghi chú:* Bản đối chứng đầy đủ gồm cả `EXP0_BASELINE` của M8 qua 3 seed được lưu tại [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/Lam_Giau_3Seeds/`](../../10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md).
