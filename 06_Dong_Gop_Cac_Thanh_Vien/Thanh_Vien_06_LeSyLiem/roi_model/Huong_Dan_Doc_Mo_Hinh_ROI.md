# Hướng Dẫn Đọc Nhanh Mô Hình Tài Chính & ROI Cảng Biển (5 Khoảng Rời & `M7+`, 3 Seeds)

> **Tệp dữ liệu Excel:** [Maritime_Logistics_ROI_Model_3Seeds.xlsx](Maritime_Logistics_ROI_Model_3Seeds.xlsx) *(và bản sao đồng bộ trong [11_Phan_Tich_Bo_Sung_3Seeds](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx) & [06_Results](../../../DS317_R11_Nhom03_HoSoNopDoAn/06_Results/Engine_v2_1_3Seeds/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx))* | **Mã nguồn tạo:** [build_roi_model.py](build_roi_model.py)

Tài liệu này giúp điều độ viên cảng biển và người đọc phi kỹ thuật nắm ngay cấu trúc 5 trang tính (5 sheets) của mô hình quy đổi giá trị kinh tế: *mô hình AI giúp tiết kiệm ở chặng hành trình nào theo đúng 5 khoảng rời (`H1`, `H2a`, `H2b`, `H3`, `H4`) và hiệu quả giảm chi phí kỳ vọng từ `M7+ Safe Conformal` ra sao.*

---

## 1. Luồng Đọc 5 Sheets Trong 30 Giây

```mermaid
flowchart LR
    S1["1. Assumptions_Inputs\n(Chọn kịch bản tại ô B4)"] --> S2["2. Model_Comparison_3Seeds\n(5 khoảng rời + M7+ ExpCost)"]
    S1 --> S3["3. ROI_Business_Value\n(Quy đổi 8 đòn bẩy + M7+ theo 5 khoảng)"]
    S2 --> S3
    S3 --> S4["4. Sensitivity_Analysis\n(Độ nhạy 1,200 - 4,000 lượt/năm)"]
    S5["5. Data_Provenance_Notes\n(Truy xuất nguồn CSV gốc 3-Seed)"]
```

- **Quy ước màu chữ trong Excel:**
  - Chữ **xanh dương**: Tham số đầu vào (lương công nhân ILWU, giá thuê tàu, tỷ trọng 5 khoảng rời, đơn giá sự cố).
  - Chữ **đen**: Công thức tự tính trong cùng một sheet.
  - Chữ **xanh lá**: Công thức liên kết sang sheet khác.
- **Cách thử kịch bản nhanh:** Đổi ô **`Assumptions_Inputs!B4`** giữa `Conservative` *(Thận trọng)*, `Base` *(Trung tâm)* hoặc `Optimistic` *(Lạc quan)* -> toàn bộ 5 sheet tự động cập nhật 100%.

---

## 2. Từng Sheet Trả Lời Câu Hỏi Gì? (Kịch Bản Trung Tâm `Base`, `2,400` Lượt/Năm)

| Tên Sheet | Câu hỏi giải đáp | Kết quả chính (Engine v2.1 - 3 Seeds `[42, 100, 999]`) |
| :--- | :--- | :--- |
| **`Assumptions_Inputs`** | Giả định chi phí cảng và tỷ trọng 5 khoảng rời là bao nhiêu? | Công nhân ILWU `56.85 USD/giờ/người` (tổ `12` người = `682.20 USD/giờ`, ca tối thiểu `4` giờ = `227.40 USD/người/lượt` = `2,728.80 USD/tổ/ca`); lưu tàu Cargo `22,500 USD/ngày` (`15,800-35,000`), Tanker `55,000 USD/ngày` (`35,000-90,500`), tỷ trọng Tanker `32.41%`. Tỷ trọng 5 khoảng rời: `H1 = 33.56%`, `H2a = 17.36%`, `H2b = 10.64%`, `H3 = 17.49%` (tổng `LE_168h = 79.05%`), `H4 = 20.95%` (tổng = `100.00%`). |
| **`Model_Comparison_3Seeds`** | Đối chuẩn kỹ thuật theo 5 khoảng rời và `M7+` đạt mức nào? | 1. `XGBoost C3` giảm MAE ở `H1 (-2.3508h)`, `H2a (-3.0663h)`, `H2b (-3.8374h)`, `H3 (-5.4443h)`; `C2 XGBoost` giảm `H4 (-9.6008h)`.<br>2. **`M7+ E4_Asym_Norm` (TB 7 mô hình)** giảm `Exp_Berth_Cost_USD` từ `127,905.82 USD` xuống **`43,619.82 USD`** trên `LE_168h` (`-65.90%`), cụ thể: `H1 = 18,587.27 USD`, `H2a = 37,296.07 USD`, `H2b = 55,004.99 USD`, `H3 = 90,943.70 USD`. |
| **`ROI_Business_Value`** | Tổng giá trị kinh tế quy đổi và ROI hàng năm đạt bao nhiêu? | **Tổng giá trị gộp (`Gross`): `2,437,308.91 USD/năm`** (từ 8 đòn bẩy `1a..1f` `1,322,884.88 USD` + `M6` `198,344.88 USD` + `M7_Adaptive` `916,079.15 USD`). Sau chi phí MLOps `150,000 USD`, **Lợi ích ròng (`Net`): `2,287,308.91 USD/năm`**, **`ROI = 1,524.87%`**, hoàn vốn trong **`0.74 tháng`**. |
| **`Sensitivity_Analysis`** | Nếu quy mô cảng thay đổi (`1,200 - 4,000` lượt/năm) thì sao? | Ở mọi quy mô thử nghiệm (`1,200` đến `4,000` lượt/năm) và kể cả kịch bản giảm `35%` lợi ích gộp (`Net Conservative`), dự án đều dương ròng mạnh mẽ (`642,125 USD` đến `3,912,182 USD/năm`). |
| **`Data_Provenance_Notes`** | Số liệu lấy từ đâu để bảo đảm đối chứng? | 100% trích từ `09_/10_`, `benchmark_5horizons_mean_std.csv` và `m7_plus_summary_12strata.csv`. |

---

## 3. Phân Rã Chi Tiết 8 Đòn Bẩy Kinh Tế & `M7+ Exp_Berth_Cost_USD`

### 3.1. Mô hình ROI chính theo 5 khoảng rời (`Base`: `2,400` lượt/năm, MLOps = `150,000 USD/năm`)

| Đòn bẩy giá trị | Phạm vi 5 khoảng rời | Giá trị gộp (`USD/năm`) | Tỷ trọng đóng góp |
| :--- | :--- | ---: | :---: |
| `1a.` Giảm chờ nhân công ILWU (`C3 XGBoost`) | `H1_LE_24h [0,24]h` | `322,895.52` | `13.25%` |
| `1b.` Giảm chờ hoa tiêu / tàu lai (`C3 XGBoost`) | `H1_LE_24h [0,24]h` | `184,592.87` | `7.57%` |
| `1c.` Tối ưu khóa ca trực STS (`C3 XGBoost`) | `H2a_24_48h (24,48]h` | `217,947.15` | `8.94%` |
| `1d.` Điều phối cầu bến & bãi (`C3 XGBoost`) | `H2b_48_72h (48,72]h` | `83,547.72` | `3.43%` |
| `1e.` Slow-steaming giảm demurrage (`C3 XGBoost`) | `H3_72_168h (72,168]h` | `314,624.17` | `12.91%` |
| `1f.` Lập lịch viễn dương (`C2_Plus_M4_M8 XGBoost`) | `H4_GT_168h >168h` | `199,277.45` | `8.18%` |
| `2.` Giảm sự cố trễ cầu (`M6 V3_a2.5 CatBoost`) | Toàn tập (`All`) | `198,344.88` | `8.14%` |
| `3.` Thu hẹp đệm tin cậy PI90 (`M7_Adaptive CatBoost`) | Cửa sổ `LE_168h` | `916,079.15` | `37.59%` |
| **Tổng Gross / MLOps Cost / Net Benefit** | **Đủ 5 khoảng + M6/M7** | **`2,437,308.91` / `150,000.00` / `2,287,308.91`** | **`ROI = 1,524.87%`** |

### 3.2. Độ nhạy theo quy mô cảng (`Sensitivity_Analysis`)

| Quy mô lượt tàu / năm | Gross Benefit (`Base`, USD) | Net Benefit (`Base`, USD) | `ROI Base (%)` | Hoàn vốn (Tháng) | Net Thận trọng (`-35%`, USD) | Net Lạc quan (`+35%`, USD) |
| ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `1,200` | `1,218,654` | `1,068,654` | `712.44%` | `1.48` | `642,125` | `1,495,184` |
| `1,800` | `1,827,982` | `1,677,982` | `1,118.65%` | `0.98` | `1,038,188` | `2,317,775` |
| **`2,400` (`Base`)** | **`2,437,309`** | **`2,287,309`** | **`1,524.87%`** | **`0.74`** | **`1,434,251`** | **`3,140,367`** |
| `3,200` | `3,249,745` | `3,099,745` | `2,066.50%` | `0.55` | `1,962,334` | `4,237,156` |
| `4,000` | `4,062,182` | `3,912,182` | `2,608.12%` | `0.44` | `2,490,418` | `5,333,945` |

### 3.3. Quy tắc vận hành an toàn `M7+ Exp_Berth_Cost_USD`

- **Trong cửa sổ tác nghiệp `<= 168h` (`H1`, `H2a`, `H2b`, `H3`):** Bật **`M7+ E4_Asym_Norm_0.030_0.070`** giúp giảm chi phí cầu bến kỳ vọng từ `127,905.82 USD` xuống **`43,619.82 USD`** (`-65.90%`), đồng thời tăng độ phủ thực tế lên `93.75%`.
- **Với tầng viễn dương / neo dài ngày `H4 > 168h`:** Giữ nguyên **`E0_M7_Adaptive`** (`190,289.59 USD`, `PICP = 83.48%`), **không** bật `E4_Asym_Norm` vì tại `H4` cấu hình này làm `Exp_Berth_Cost_USD` tăng lên `276,640.18 USD`.
