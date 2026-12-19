# Kịch Bản Trình Diễn Chương Trình Demo (`<= 3 Phút` - Engine v2.1 3 Seeds)

- **Phụ trách Demo:** Đỗ Văn Lộc (MSSV: `24520977` - TV02)
- **Thời lượng mục tiêu:** `2 phút 30 giây - 3 phút 00 giây` (chiếm **50% điểm A4**)
- **Nguồn chạy:** `python -m streamlit run DS317_R11_Nhom03_HoSoNopDoAn/03_SourceCode/demo_app/app.py`
- **Tổ hợp khóa cứng (Nguyên tắc số 5):** `C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p) + M7+ Safe Conformal` (1-checkpoint, `Thực nghiệm 27 - EXP27_SUMMARY.md`: trung bình 3-Seed Fold 3 `0-24h MAE = 3.295h`, `LE_168h MAE = 20.272h`; Seed 42 Fold 3 `H1_LE_24h MAE = 3.264h`, `Within_3h = 66.63%`, `LE_168h MAE = 20.209h`, `R2 = 0.2534`).

---

## Lộ Trình Trình Diễn 3 Phần (`<= 3 Phút` - Bám Sát 3 Tab & Sơ Đồ Use Case)

1. **0:00 - 0:55 | Khởi động & Tab 1 - `1. Điều độ & Lịch cầu bến` (`UC-1.1`, `UC-1.2`):**
   - Nạp mặc định `demo_sample_3000.parquet` (`3,000` dòng x `39` cột, `1,691` `Vessel_Hash_ID`, `2,476` `Trip_Hash_ID`, cân bằng `600` dòng mỗi khoảng trong **5 khoảng rời đóng bên phải**: `[0, 24]h`, `(24, 48]h`, `(48, 72]h`, `(72, 168]h`, `> 168h`; `0` cột `mmsi`/`trip_id` thô).
   - Chọn 1 tàu và cấu hình khu bến (`2` bến hoặc `4` bến) ở thanh bên -> kiểm tra phần **Tình trạng tàu đang chọn & Quyết định điều độ**: giờ dự kiến cập bến (`Pred_Hours` từ mô hình thật `CatBoost Quantile:alpha=0.5` trên `C3_Full_Log1p`), biên an toàn, cảnh báo lệch lịch (`XANH`/`VÀNG`/`ĐỎ`) kèm banner ghi rõ `Self_Reported_Offset_h` (`rng(42)`) là tham số mô phỏng minh họa.
   - Cuộn xuống xem **Hồ sơ thông số & Hành trình tàu đang chọn** và **Bản đồ vị trí tàu hướng về cảng đích**.
2. **0:55 - 1:50 | Tab 2 - `2. Hiệu quả điều phối & Rủi ro` (`UC-1.3`, `UC-1.4`):**
   - Lọc hàng đợi theo **5 khoảng rời**, điều chỉnh nhanh đơn giá lưu tàu (`15,800 - 90,500 USD/ngày`) và nhân công ILWU (`56.85 USD/giờ/người`, tổ `12` người = `682.20 USD/giờ`), chỉ ra cụm **Cảnh báo trùng cầu bến (`< 4.0h`)**, tổng rủi ro `Est_Idle_Cost_USD` và nút tải danh sách khuyến nghị điều độ `.csv`.
   - Ở cột phải (**Đánh giá hiệu quả điều phối thực tế**): đối chiếu giờ dự báo với giờ cập bến thực tế `Target_Hours` qua 4 chỉ số vận hành cảng (*Cảng chờ tàu*, *Cập bến đúng lịch %*, *Đúng giờ đón hoa tiêu %*, *Tàu neo chờ bến*) ở phạm vi `[0, 24]h` và `0 - 7 ngày` (nhấn mạnh lý do sai số `[0, 24]h` rất thấp ~`3.3h` còn các ngày xa cảng cao hơn do tính tỷ lệ của MAE, biến cố ngoài AIS tích lũy và hiệu ứng `log1p - expm1`, nên chọn `CatBoost Quantile` tối ưu trực tiếp khung gọi ca/hoa tiêu `0-24h`).
3. **1:50 - 2:55 | Tab 3 - `3. Thống kê Đội tàu & Lưu lượng` (`UC-2.1`) & Chế Độ Kỹ Thuật (Đối Soát 3-Seed):**
   - Chuyển sang Tab **3. Thống kê Đội tàu & Lưu lượng**: giới thiệu thống kê theo tàu duy nhất (`Vessel_Hash_ID`), bấm chuyển đổi qua lại giữa 2 nút **`Dự báo cập bến`** và **`Thực tế hành trình`** để xem số tàu ở đủ **5 khoảng rời** và cơ cấu Hàng/Dầu.
   - Cuộn xuống **Bản đồ phân bố đội tàu & Cụm cảng đích**: cho thấy bản đồ kích thước lớn tự động zoom vào khu vực cảng đích (phân biệt Tàu hàng `70-79` và Tàu dầu `80-89`), kèm biểu đồ yếu tố ảnh hưởng mạnh nhất đến ETA.
   - Bật công tắc **`Chế độ Kỹ thuật / Đối soát Báo cáo`** ở cuối thanh bên để xác nhận tổ hợp khóa cứng `C3_Full_Log1p + CatBoostRegressor (Quantile:alpha=0.5, target=log1p)`, chọn so sánh `E0 M7 Adaptive` vs `M7+ E4 Asym Norm` khi tắt biên tác nghiệp (`Cov <= 168h = 95.83%` trên `demo_sample_3000`), và hiển thị bảng đối chứng `3-Seed` (`experiment_log.csv`, `benchmark_5horizons`, `wilcoxon_summary`, `shap_3m`, `m7_plus`, `AccTEMPO`, `WAPE/MASE`).

---

> **Ghi chú video dự phòng (`07_Demo/`):** Quay màn hình trọn vẹn 3 phần trên ở độ phân giải `1080p` (`<= 3 phút`, rõ nét) cùng ảnh chụp các màn hình theo `Demo_User_Flow.drawio` để lưu vào `07_Demo/` và gửi TV07 chèn Slide Phần 8/9.
