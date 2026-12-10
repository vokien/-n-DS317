# Hướng dẫn đọc nhanh Mô hình Kinh tế & ROI (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`)

> [!TIP]
> **Mục đích file Excel này:** Quy đổi các con số kỹ thuật của AI (`sai số MAE`, `độ rộng khoảng an toàn MPIW`, `tỷ lệ báo sớm nhầm`) thành **tiền tiết kiệm thực tế (USD/năm)** cho cảng biển, giúp cả nhóm và giảng viên nhìn thấy ngay: *mô hình AI giúp tiết kiệm ở khâu nào và có đáng để đầu tư triển khai hay không.*

---

## 1. Luồng đọc 5 Sheets chỉ trong 30 giây

```mermaid
flowchart LR
    S1["1. Assumptions & Params\n(Chọn kịch bản tại ô B4)"] --> S2["2. M6 AsymLoss ROI\n(Giảm rủi ro gọi ca hụt)"]
    S1 --> S3["3. M7 Conformal ROI\n(Giảm giờ đệm giữ cầu bến)"]
    S1 --> S4["4. Horizon 3 Groups ROI\n(Tiết kiệm ở 3 chặng <24h, 24-72h, 72-168h)"]
    S2 --> S5["5. Executive Summary\n(Tổng tiền tiết kiệm, ROI %, Thời gian hoàn vốn)"]
    S3 --> S5
    S4 --> S5
```

- **Quy ước màu sắc dễ nhận biết:**
  - Chữ **xanh dương**: Số giả định đầu vào (`giá lương công nhân cảng`, `giá thuê tàu`, `số chuyến tàu/năm`) - bạn có thể sửa để thử nghiệm.
  - Chữ **đen**: Công thức tự tính trong cùng một trang tính.
  - Chữ **xanh lá**: Công thức lấy dữ liệu liên kết từ trang tính khác.
- **Cách dùng nhanh:** Chỉ cần đổi giá trị tại ô **`B4`** trên trang `1_Assumptions_Params` thành `Conservative` *(Thận trọng)*, `Base` *(Trung tâm)* hoặc `Optimistic` *(Lạc quan)*, toàn bộ 5 trang sẽ tự động tính lại 100%.

---

## 2. Từng Sheet trả lời câu hỏi gì?

| Tên Sheet | Câu hỏi giải đáp | Kết quả chính (Kịch bản Trung tâm `Base`: 2,400 lượt tàu/năm, chuẩn Engine v2.1 3-Seed) |
|---|---|---|
| `Assumptions_Inputs` | Mô hình giả định chi phí cảng và giá thuê tàu bao nhiêu? | Công nhân cảng ILWU `56.85 USD/giờ` (tổ `12` người); thuê tàu hàng `22,500 USD/ngày`, tàu dầu Tanker `55,000 USD/ngày` (tàu dầu chiếm `32.41%` trong 3-seed, tầng `LE_168h` chiếm `80.27%` tại Fold 3). |
| `Model_Comparison_3Seeds` | Đối chuẩn 3-Seed cho thấy hiệu quả kỹ thuật ở đâu? | `C3_Full_Log1p XGBoost` giảm `LE_168h MAE` còn `20.89h` (`R^2 = 0.2237`, thắng `9/9`); `M6 V3_a2.5 CatBoost` giảm `Underpred All` `9.18 điểm %` (`49.91% -> 40.73%`); `M7_Adaptive CatBoost` thu hẹp `MPIW All` `80.47h`. |
| `ROI_Business_Value` | Quy đổi các đòn bẩy kinh tế theo từng chặng ra USD/năm thế nào? | **Tổng giá trị gộp `$2,053,612.32/năm`**: Tầng `H1..H3` (`C3 XGBoost` = `$925,112.05`), `M6 V3_a2.5 CatBoost` = `$198,344.88`, `M7_Adaptive CatBoost` = `$930,155.39`. |
| `Sensitivity_Analysis` | Tổng lợi ích ròng và độ nhạy theo quy mô cảng ra sao? | Ở quy mô `2,400` lượt/năm (`Base`): Gross **`$2,053,612.32`**, chi phí MLOps **`$150,000.00`**, Net **`$1,903,612.32/năm`**, **`ROI = 1,269.07%`**, hoàn vốn **`0.88 tháng`**. |
| `Data_Provenance_Notes` | Toàn bộ số liệu truy xuất từ tệp thực nghiệm nào? | 100% từ `Engine v2.1 (3 Seeds [42, 100, 999])` (`49` notebook, `2,268` kiểm định parity, `time_group_4horizons_fold3_seed42.csv`). |

---

## 3. Phân tích Độ nhạy (`Sensitivity_Analysis`, MLOps Cost = `$150,000/năm`)

| Quy mô lượt tàu / năm | Gross Benefit (`Base`) | Net Benefit (`Base`) | `ROI Base (%)` | Hoàn vốn (`Payback`) | Net Thận trọng (`-35% Gross`) | Net Lạc quan (`+35% Gross`) |
|---:|---:|---:|---:|---:|---:|---:|
| `1,200` | `$1,026,806.16` | `$876,806.16` | `584.5%` | `1.75 tháng` | `$517,424.00` | `$1,236,188.31` |
| `1,800` | `$1,540,209.24` | `$1,390,209.24` | `926.8%` | `1.17 tháng` | `$851,136.00` | `$1,929,282.47` |
| **`2,400` (`Base`)** | **`$2,053,612.32`** | **`$1,903,612.32`** | **`1,269.1%`** | **`0.88 tháng`** | **`$1,184,848.01`** | **`$2,622,376.63`** |
| `3,200` | `$2,738,149.75` | `$2,588,149.75` | `1,725.4%` | `0.66 tháng` | `$1,629,797.34` | `$3,546,502.17` |
| `4,000` | `$3,422,687.19` | `$3,272,687.19` | `2,181.8%` | `0.53 tháng` | `$2,074,746.68` | `$4,470,627.71` |

**2 điểm dễ nhớ nhất khi trình bày hoặc trả lời phản biện:**
1. **Ngay cả kịch bản Thận trọng (`-35% Gross` ở `2,400` lượt/năm) vẫn lãi ròng `$1,184,848.01/năm`:** Với quy mô nhỏ nhất `1,200` lượt/năm ở mức Thận trọng vẫn thu về `$517,424.00/năm` sau chi phí MLOps `$150,000`.
2. **Hai nguồn tạo giá trị lớn nhất đến từ `M7_Adaptive CatBoost` (`$930,155.39`, chiếm `45.3%` Gross) và `C3_Full_Log1p XGBoost` chặng `H1..H3` (`$925,112.05`, chiếm `45.0%` Gross):** Riêng hai nhóm này đóng góp hơn `90%` giá trị kinh tế quy đổi.

---

*File Excel tính toán 3-Seed:* [Maritime_Logistics_ROI_Model_3Seeds.xlsx](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx) | *Bản sao trong thư mục:* [Maritime_Logistics_ROI_Model.xlsx](Maritime_Logistics_ROI_Model.xlsx) | *Mã nguồn tạo:* [build_roi_model.py](build_roi_model.py)
