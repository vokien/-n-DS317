# Xác Nhận Đã Cập Nhật Trực Tiếp BT1 - Bước 2: Bối Cảnh Và Nhu Cầu Doanh Nghiệp (Đỗ Văn Lộc)

- **Người thực hiện:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Tệp đã cập nhật trực tiếp:** `01_Bai_Tap_Ve_Nha_Chinh_Thuc/BT1_Xac_Dinh_Bai_Toan/Bước 2 - Xác định bối cảnh và nhu cầu doanh nghiệp.docx`
- **Trạng thái:** Đã ghi trực tiếp toàn bộ 4 vị trí (`Table 0: R3, R5, R6` và `Table 1: R0`) vào tệp `.docx`, chuẩn dấu gạch ngang ASCII `-` (`0x2D`), không còn số liệu cũ.

---

## Tóm Tắt Bộ Số Liệu Chuẩn Đã Áp Dụng Vào `Bước 2 ... .docx`

1. **Hệ phân tầng 5 khoảng rời đóng bên phải (`Table 0 - R3` & `Table 1 - R0`):**
   - `H1_LE_24h`: `[0, 24]` giờ (gọi ca bốc xếp & hoa tiêu `-3h`).
   - `H2a_24_48h`: `(24, 48]` giờ (chốt lịch phân bổ cầu bến `-48h`).
   - `H2b_48_72h`: `(48, 72]` giờ (kế hoạch bãi container & sà lan).
   - `H3_72_168h`: `(72, 168]` giờ (hoạch định cửa sổ cầu bến 7 ngày `LE_168h`).
   - `H4_GT_168h`: `> 168` giờ (theo dõi tàu hành trình dài ngày ngoài khơi).
2. **Đơn giá kinh tế & KPI chuẩn (`Table 0 - R5, R6` & `Table 1 - R0`):**
   - Nhân công bốc xếp ILWU: `56.85 USD/giờ/người` (tổ `12` người = `682.20 USD/giờ`, ca tối thiểu `4` giờ = `227.40 USD/người/lượt` = `2,728.80 USD/tổ/ca`).
   - Phí thuê/lưu tàu Demurrage: `15,800 - 90,500 USD/ngày` (tham chiếu kịch bản chuẩn ROI: `22,500 USD/ngày` tàu hàng rời, `55,000 USD/ngày` tàu dầu Tanker).
   - Kết quả mô hình tài chính ROI 3-Seed mới nhất từ TV06 (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`, kịch bản Base `2,400` lượt/năm): **`Gross = 2,689,154.95 USD/năm`**, **`Net = 2,539,154.95 USD/năm`** (sau chi phí MLOps `150,000 USD/năm`), **`ROI = 1,692.77%`**, hoàn vốn **`0.67 tháng`**.
