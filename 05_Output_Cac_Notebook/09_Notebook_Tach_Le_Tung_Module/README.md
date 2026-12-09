# Kết Quả Đầu Ra: Notebook Tách Lẻ Từng Module (`09_Notebook_Tach_Le_Tung_Module/`)

Thư mục này lưu trữ cấu trúc kết quả từ các notebook thực nghiệm tách lẻ trong phân hệ [`02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/`](../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/03_Notebook_Tach_Le_Tung_Module/).

---

## 1. Mục Đích và Vai Trò Kỹ Thuật

Thư mục được phân tách thành 9 thư mục con độc lập, tương ứng với từng module nghiên cứu thành phần (Ablation Study):
1. **Kiểm thử cục bộ độc lập:** Nơi lưu trữ tạm thời các kết quả chạy thử nghiệm đơn vị (Unit Testing) trên tập dữ liệu con (Sample) của từng thành viên phụ trách module.
2. **Đối chiếu vi mô:** Cho phép phân tích chi tiết hành vi của từng mô hình mà không cần nạp toàn bộ ma trận kết quả lớn từ các Runner song song.

---

## 2. Cấu Trúc 9 Thư Mục Con (`2,581` file, `443.61 MB`)

```text
09_Notebook_Tach_Le_Tung_Module/
├── 00_Baseline/                       <- 91 files (223.94 MB): results/ (13), parameters/ (64), saved_models/ (7), detailed_predictions/ (5), manifests/ (2)
├── M1_Loc_Ngoai_Lai/                  <- 175 files (2.25 MB): results/ (46), parameters/ (126), manifests/ (3)
├── M2_Dien_Khuyet/                    <- 386 files (4.09 MB): results/ (64), parameters/ (315), manifests/ (7)
├── M3_Tao_Dac_Trung/                  <- 462 files (5.18 MB): results/ (76), parameters/ (378), manifests/ (8)
├── M4_Thoi_Tiet_RTMA/                 <- 88 files (5.44 MB): results/ (16), parameters/ (64), saved_models/ (7), manifests/ (1)
├── M5_Chon_Loc_Dac_Trung/             <- 480 files (102.10 MB): results/ (76), parameters/ (380), saved_models/ (14), detailed_predictions/ (2), manifests/ (8)
├── M6_Mat_Mat_Bat_Doi_Xung/           <- 480 files (72.09 MB): results/ (76), parameters/ (380), saved_models/ (14), detailed_predictions/ (2), manifests/ (8)
├── M7_Gom_Cum_Khoang_Sai_So/          <- 93 files (8.58 MB): results/ (30), parameters/ (55), saved_models/ (7), manifests/ (1)
├── M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/   <- 326 files (19.95 MB): results/ (52), parameters/ (254), saved_models/ (14), manifests/ (6)
└── README.md
```

---

## 3. Lưu Ý về Số Liệu của Đồ Án

- Toàn bộ 9 phân hệ (`00_Baseline` và `M1`..`M8`) đã có đầy đủ bộ số liệu chạy **3 seeds (`42, 100, 999`)**, kèm `parameters/` (`*_meta.json`, `*_Fold_3_preprocessors.joblib`), trọng số `saved_models/` (Fold 3 Seed 42 cho các biến thể đại diện), `detailed_predictions/` (`.parquet`) và `manifests/` từ [`../keo_artifacts_kaggle_3seeds.py`](../keo_artifacts_kaggle_3seeds.py).
- Phần đối chứng làm giàu M8 (`EXP0..EXP4`) và kết hợp module (`C0..C3`) chạy 3 seed được lưu tại [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`](../10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md).