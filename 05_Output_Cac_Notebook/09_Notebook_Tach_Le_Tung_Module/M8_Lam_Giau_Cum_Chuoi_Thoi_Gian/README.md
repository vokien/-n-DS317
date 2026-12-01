# Kết Quả Thực Nghiệm Module M8: Làm Giàu Cụm & Chuỗi Thời Gian (`M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/`)

Thư mục lưu trữ toàn bộ kết quả chạy chính thức trên Kaggle GPU T4 từ notebook [`DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian.ipynb`](../../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/DS317_Thuc_Nghiem_M8_Lam_Giau_Cum_Chuoi_Thoi_Gian.ipynb) (Engine v2, bộ dữ liệu `03_ban_tien_xu_ly_27_thuoc_tinh`, `5` biến thể × `7` mô hình × `3` Fold Expanding Window = `105` lượt chạy).

## Cấu Trúc Tệp Đầu Ra

- `results/`: **17 tệp CSV** số liệu thực nghiệm:
  - `m8_v2_master_summary.csv` (`35` dòng trung bình 3 Fold: `5` biến thể × `7` mô hình)
  - `m8_v2_master_horizons.csv` (`315` dòng phân tầng `All / LE_168h / GT_168h` theo từng Fold)
  - `15` tệp chi tiết (`*_folds.csv`, `*_summary.csv`, `*_horizons.csv`) cho `EXP0_BASELINE`, `EXP1_TH2a_C8_Cluster`, `EXP2_TH2b_C10_Series`, `EXP3_TH2_Full`, `EXP4_TH2_CleanTrain`.
- `execution_flags/`: **5 tệp `.flag`** xác nhận hoàn tất từng biến thể.
- `m8_v2_results.zip`: Gói nén gốc tải từ Kaggle Output (được bỏ qua khi commit theo `.gitignore`).
