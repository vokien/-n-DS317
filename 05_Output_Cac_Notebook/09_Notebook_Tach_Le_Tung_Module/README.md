# Kết Quả Đầu Ra: Notebook Tách Lẻ Từng Module (`09_Notebook_Tach_Le_Tung_Module/`)

Thư mục này lưu trữ cấu trúc kết quả từ các notebook thực nghiệm tách lẻ trong phân hệ [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/).

---

## 1. Mục Đích và Vai Trò Kỹ Thuật

Thư mục được phân tách thành 9 thư mục con độc lập, tương ứng với từng module nghiên cứu thành phần (Ablation Study):
1. **Kiểm thử cục bộ độc lập:** Nơi lưu trữ tạm thời các kết quả chạy thử nghiệm đơn vị (Unit Testing) trên tập dữ liệu con (Sample) của từng thành viên phụ trách module.
2. **Đối chiếu vi mô:** Cho phép phân tích chi tiết hành vi của từng mô hình mà không cần nạp toàn bộ ma trận kết quả lớn từ các Runner song song.

---

## 2. Cấu Trúc 9 Thư Mục Con

```text
09_Notebook_Tach_Le_Tung_Module/
├── 00_Baseline/                       <- Khung thư mục cho Baseline B0 3-seed
├── M1_Loc_Ngoai_Lai/                  <- Kết quả 3-seed M1 (results/, execution_flags/, m1_v2_results_3seeds.zip)
├── M2_Dien_Khuyet/                    <- Kết quả 3-seed M2 (results/, execution_flags/, m2_v2_results_3seeds.zip)
├── M3_Tao_Dac_Trung/                  <- Kết quả 3-seed M3 (results/, execution_flags/, m3_v2_results_3seeds.zip)
├── M4_Thoi_Tiet_RTMA/                 <- Kết quả 3-seed M4 (results/, execution_flags/, m4_v2_results_3seeds.zip)
├── M5_Chon_Loc_Dac_Trung/             <- Kết quả 3-seed M5 (results/, execution_flags/, m5_v2_results_3seeds.zip)
├── M6_Mat_Mat_Bat_Doi_Xung/           <- Kết quả 3-seed M6 (results/, execution_flags/, m6_v2_results_3seeds.zip)
├── M7_Gom_Cum_Khoang_Sai_So/          <- Kết quả 3-seed M7 (results/, execution_flags/, m7_v2_results_3seeds.zip)
├── M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/   <- Kết quả 3-seed M8 (results/, execution_flags/, m8_v2_results_3seeds.zip)
└── README.md
```

---

## 3. Lưu Ý về Số Liệu của Đồ Án

- Các thư mục `M1`..`M8` đã lưu trữ đầy đủ bộ kết quả chạy **3 seed (`42, 100, 999`)** mới nhất (tổng hợp `Mean +/- Std` và chi tiết `seed_42`, `seed_100`, `seed_999`).
- Bộ số liệu 1-seed lịch sử của Engine v2 vẫn được lưu giữ tách biệt tại [`07_Runner_Song_Song_1_Baseline_M1_M2_M3/`](../07_Runner_Song_Song_1_Baseline_M1_M2_M3/README.md) và [`08_Runner_Song_Song_2_M4_M5_M6_M7/`](../08_Runner_Song_Song_2_M4_M5_M6_M7/README.md).
- Phần đối chứng làm giàu M8 (`EXP0..EXP4`) và kết hợp module (`C0..C3`) chạy 3 seed được lưu tại [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md).