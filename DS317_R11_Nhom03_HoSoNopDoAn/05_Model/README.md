# 05 - Mô Hình Huấn Luyện, Tham Số & Trọng Số (`05_Model/`)

Thư mục này lưu trữ hệ thống tham số cấu hình mô hình (Parameters), siêu tham số (Hyperparameters), tệp chuẩn hóa (Scalers) và các tệp nhị phân trọng số mô hình đã huấn luyện (Saved Models) của **Nhóm 03 (Lớp DS317.R11)**.

---

## 1. Cấu Trúc Tổ Chức Chuẩn Hóa

Dữ liệu mô hình được tổ chức phân tầng rõ ràng giữa "Tham số cấu hình" (`parameters/`), "Manifest" (`manifests/`) và "Trọng số mô hình" (`saved_models/`):

```text
05_Model/
├── 04_Baseline_Ridge/                         <- Phân hệ mô hình cơ sở (4 tệp)
│   ├── parameters/                            <- raw_baseline_metadata.json, scaler_readable.csv
│   └── saved_models/                          <- ridge_raw_cc_model.joblib, scaler_raw_cc.joblib
├── Engine_v2_1_3Seeds/                        <- Phân hệ chính thức Engine v2.1 3-seed (2,418 tệp, 92.08 MB)
│   ├── parameters_summary_3seeds.csv          <- Bảng tổng hợp tham số 2,268 lượt (đầy đủ 49/49 notebook)
│   ├── 09_Modules/                            <- 00_Baseline, M1..M8 (parameters/, saved_models/, manifests/)
│   └── 10_Combined_Enrichment/                <- Ket_Hop_Module_3Seeds (parameters/, saved_models/, manifests/)
└── README.md
```

---

## 2. Bảng Thống Kê Tham Số và Trọng Số Đã Huấn Luyện

| Phân hệ thực nghiệm | Tham số (`parameters/`) | Trọng số (`saved_models/`) | Manifest (`manifests/`) | Định dạng lưu trữ | Mô hình đại diện |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Baseline Ridge** | 2 tệp | 2 tệp | - | `.joblib`, `.json`, `.csv` | Scikit-learn Ridge Regression & StandardScaler |
| **Engine v2.1 (3 Seeds - `09_Modules` & `10_Combined`)** | 2,281 tệp (12.66 MB) | 88 tệp (76.60 MB, Fold 3 Seed 42) | 49 tệp (2.04 MB) | `.cbm`, `.txt`, `.json`, `.pt`, `.joblib`, `.csv` | LightGBM, XGBoost, CatBoost, Bi-LSTM, PatchTST, TFT, ST-GNN |
| **TỔNG CỘNG (`05_Model/`, gồm `parameters_summary_3seeds.csv`)** | **2,283 tệp** | **90 tệp** | **49 tệp** | **2,422 tệp (92.08 MB)** | **Chuẩn 3 seeds `42, 100, 999` (đầy đủ `49/49` notebook, dưới ngưỡng 100 MB/file GitHub)** |

---

## 3. Quản Trị Trọng Số và Hướng Dẫn Tải Đầy Đủ Toàn Bộ Fold/Seed

- **Tham số & Trọng số đại diện trên GitHub:** Toàn bộ `2,280` tệp tham số (`*_meta.json`, `*_Fold_3_preprocessors.joblib`), `49` `export_manifest.json` và `84` trọng số đại diện (`Seed 42, Fold 3` cho `00_Baseline`, `M4`, `M5`, `M6`, `M7`, `M8`, `C1`..`C3`) đều `< 95 MB` mỗi tệp và được đồng bộ đầy đủ tại chỗ.
- **Trọng số đầy đủ mọi Fold × Seed (`detailed_predictions/*.parquet` & full ZIP):** Được lưu trên Kaggle Output của nhóm (tra cứu danh sách link trong `06_Results/Engine_v2_1_3Seeds/pull_inventory_49_notebooks.md`) và liên kết Google Drive:
  - **Liên kết Google Drive chính thức:** [`Nhom_03.txt`](../../00_Quan_Ly_Va_Tai_Lieu_Chung/Nhom_03.txt)

---

## 4. Hướng Dẫn Nạp Mô Hình để Dự Báo (Inference Code)

Ví dụ mã Python nạp mô hình CatBoost Baseline B0 (`Seed 42, Fold 3`) đã huấn luyện để dự báo ETA:

```python
import catboost as cb
import json

# 1. Đọc tham số cấu hình
meta_path = (
    "05_Model/Engine_v2_1_3Seeds/09_Modules/00_Baseline/"
    "parameters/seed_42/00_baseline_b0_Fold_3_CatBoost_meta.json"
)
with open(meta_path, "r", encoding="utf-8") as f:
    metadata = json.load(f)
feature_cols = metadata["feature_cols"]

# 2. Nạp trọng số mô hình CatBoost
model = cb.CatBoostRegressor()
model.load_model(
    "05_Model/Engine_v2_1_3Seeds/09_Modules/00_Baseline/"
    "saved_models/seed_42/00_baseline_b0_Fold_3_CatBoost.cbm"
)

# 3. Dự báo ETA
# y_pred = model.predict(df[feature_cols])
```
