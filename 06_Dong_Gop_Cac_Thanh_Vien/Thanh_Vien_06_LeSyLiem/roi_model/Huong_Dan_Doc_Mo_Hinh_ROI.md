# Hướng dẫn đọc nhanh Mô hình Kinh tế & ROI (`Maritime_Logistics_ROI_Model.xlsx`)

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

| Tên Sheet | Câu hỏi giải đáp | Kết quả chính (Kịch bản Trung tâm `Base`: 2,400 lượt tàu/năm) |
|---|---|---|
| `1_Assumptions_Params` | Mô hình giả định chi phí cảng và giá thuê tàu bao nhiêu? | Công nhân cảng ILWU `56.85 USD/giờ`; thuê tàu hàng `22,500 USD/ngày`, tàu dầu Tanker `55,000 USD/ngày` (tàu dầu chiếm `31.87%` dữ liệu). |
| `2_M6_AsymLoss_ROI` | Phạt nặng lỗi báo tàu đến sớm (M6) có thực sự có lời không? | Với `LightGBM M6_V3`, tỷ lệ báo sớm nhầm giảm `9.19 điểm %` (`36.90% -> 27.71%`), lãi ròng sau khi trừ chi phí tàu chờ là **`$198,569/năm`**. |
| `3_M7_Conformal_ROI` | Chia cụm khoảng tin cậy 90% (`M7_Adaptive`) tiết kiệm gì cho cầu bến? | Rút ngắn được **`62.28 giờ`** đệm lịch bến (`MPIW`) trên mỗi dự báo (`7/7` mô hình đạt `p < 0.001`), quy đổi giá trị **`$896,777/năm`**. |
| `4_Horizon_3Groups_ROI` | Chặng thời gian nào mang lại nhiều tiền tiết kiệm nhất? | `<24h`: **`$465,842`** (hoa tiêu/tàu lai); `24-72h`: **`$360,299`** (chia ca nhân công ILWU); `72-168h`: **`$590,901`** (giảm phí thuê tàu nhờ thời tiết RTMA). |
| `5_Executive_Summary` | Tổng lợi ích ròng thu về và bao lâu hoàn vốn? | Tổng lợi ích **`$2,512,388/năm`**, trừ chi phí vận hành AI `$150,000/năm` còn lãi ròng **`$2,362,388/năm`**, hoàn vốn sau **`0.72 tháng`**. |

---

## 3. So sánh 3 Kịch bản & 2 Con số Quan trọng nhất

| Chỉ tiêu tài chính | Thận trọng (`Conservative`) | Trung tâm (`Base`) | Lạc quan (`Optimistic`) |
|---|---:|---:|---:|
| Tổng tiền tiết kiệm vận hành (`USD/năm`) | `$891,420` | `$2,512,388` | `$6,476,723` |
| Chi phí triển khai & vận hành hệ thống AI (`USD/năm`) | `$180,000` | `$150,000` | `$120,000` |
| **Tiền lãi ròng hàng năm (`Net Benefit`)** | **`$711,420`** | **`$2,362,388`** | **`$6,356,723`** |
| Tỷ suất hoàn vốn (`ROI %`) | `395.2%` | `1,574.9%` | `5,297.3%` |
| Thời gian hoàn vốn (`Payback`) | **`2.42 tháng`** | **`0.72 tháng`** | **`0.22 tháng`** |

**2 điểm dễ nhớ nhất khi trình bày hoặc trả lời phản biện:**
1. **Con số an toàn nhất là kịch bản Thận trọng (`$711,420/năm`, hoàn vốn `2.42 tháng`):** Dù áp dụng mức lương/giá thuê tàu thấp nhất và chỉ thu hồi được `6% - 15%` lượng thời gian sai số cắt giảm, hệ thống vẫn hoàn vốn chưa tới 1 quý.
2. **Hai nguồn tạo giá trị lớn nhất đến từ `M7_Adaptive` (`35.7%`) và dữ liệu thời tiết `RTMA` ở chặng `72-168h` (`23.5%`):** Tổng cộng chiếm gần `60%` tổng lợi ích nhờ thu hẹp khoảng đệm giữ cầu bến (`-62.28h`) và giảm sai số ở chặng ngoài khơi (`-8.07h`) nơi chi phí thuê tàu rất đắt đỏ.

---

*File Excel tính toán:* [Maritime_Logistics_ROI_Model.xlsx](Maritime_Logistics_ROI_Model.xlsx) | *Mã nguồn tạo tự động:* [build_roi_model.py](build_roi_model.py)
