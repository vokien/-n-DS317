# Bàn giao sản phẩm - Thành viên 05: Nguyễn Hữu Bảo Lộc

Thư mục này chứa 5 sản phẩm được giao trong README thành viên (repo nhóm `06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/`). Mỗi văn bản có bản `.md` (để xem thay đổi trên Git) và bản `.docx` (Times New Roman 13, để ghép báo cáo).

## 1. Danh mục sản phẩm

| # | Sản phẩm được giao | Tệp | Trạng thái |
|---|---|---|---|
| 1 | `references.bib` chuẩn IEEE | `references.bib` (48 mục), `references_verification_log.md` | Xong. 42 mục đúng nguyên trạng, 6 mục đã sửa; còn 1 trường chưa xác nhận (số điều khoản trong `ilwu2022contract`) |
| 2 | Chương 1, tiểu mục 1.4 | `Chuong1_Muc_1_4_Tong_Quan_Nghien_Cuu.md/.docx` | Bản thảo, khoảng 7 trang |
| 3 | Tài liệu pháp lý, đạo đức AI và khai báo AI | `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.md/.docx`, `Ban_Khai_Bao_Su_Dung_AI.md/.docx`, nguồn: `nghien_cuu_phap_ly_nguon.md` | Bản thảo; bản khai báo chờ 6 thành viên còn lại tự điền |
| 4 | Chương 5, phần M5 | `Chuong5_Module_M5.md/.docx`, `scripts/m5_tables.py` | Bản thảo, khoảng 7 trang, bảng sinh từ CSV Engine v2 |
| 5 | Nội dung Slide phần 2 và 10 (gửi Trần Hồng Lĩnh) | `Noi_Dung_Slide_Phan_2_va_10.md/.docx`, `hinh_anh/bieu_do_diem_do_sau_20_khia_canh.png` (300 DPI) | Xong nội dung, lời nói và biểu đồ |

Script hỗ trợ:
- `scripts/md_to_docx.py`: dựng lại `.docx` từ `.md`;
- `scripts/ve_bieu_do_do_sau.py`: vẽ lại biểu đồ;
- `scripts/m5_tables.py`: sinh lại bảng M5 (`python scripts/m5_tables.py <thư mục repo> <file .md ra>`).

## 2. Trích dẫn

Các bản thảo ghi trích dẫn theo khóa BibTeX, ví dụ `[chu2025vessel]`. Khi ghép báo cáo Word, người ghép đổi sang số IEEE `[n]` theo thứ tự xuất hiện trong toàn báo cáo. Mọi khóa đang dùng đều có trong `references.bib` (đã kiểm tra bằng script).

## 3. Những điểm phát hiện cần báo nhóm

1. **Báo cáo tổng hợp, mục M5:** bất đẳng thức Jensen đang viết ngược chiều. Đúng là E[exp(Z)] ≥ exp(E[Z]); kết luận định tính (dự báo bị kéo xuống) vẫn đúng. Xem ghi chú trong `Chuong5_Module_M5.md`, mục 5.5.5.
2. **Pháp lý** (chi tiết ở mục 8 của tài liệu pháp lý):
   - Băm SHA-256 không khóa chỉ là *bút danh hóa*, không phải "ẩn danh hóa";
   - `04_Data/demo_sample_3000.*` còn MMSI gốc, và `trip_id` chứa MMSI;
   - Nghị định 13/2023 đã hết hiệu lực từ 01/01/2026, thay bằng Nghị định 356/2025;
   - Việt Nam đã có Luật Trí tuệ nhân tạo 134/2025/QH15 và Thông tư 49/2026/TT-BGDĐT (người học phải công bố việc dùng AI).
3. **README `08_QuanLyNhom`** ghi nhóm dùng "trợ lý AI mã nguồn mở" chỉ để sửa cú pháp và chính tả. Câu này cần sửa theo bản khai báo thực tế.
4. **Phân công không thống nhất:** README thư mục `01_BaoCao` ghi Bảo Lộc chủ trì Chương 2 và Chương 7, còn README thành viên chỉ giao mục 1.4, Chương 5 phần M5 và pháp lý. Cần nhóm trưởng xác nhận. Tài liệu pháp lý đã viết sao cho dùng được làm nội dung Chương 7.
5. **Kết quả M6 chính thức** chưa có đối chứng "baseline + dịch hằng số"; CatBoost Expectile thoái hóa do khởi tạo từ 0 cộng dừng sớm theo MAE (đã tái hiện), không phải do "thuật toán khác bình phương có trọng số". Thuộc phần của Trần Hồng Lĩnh, nên chỉ báo để tham khảo.

## 4. Việc Bảo Lộc cần tự làm trước khi nộp

- [ ] Đọc lại toàn bộ bản thảo; sửa văn phong theo ý mình (bạn chịu trách nhiệm nội dung).
- [ ] Điền 2 dòng còn trống trong mục 3.1 của bản khai báo (notebook M5 Engine v1, kernel KB4: có dùng AI không).
- [ ] Mở PDF hợp đồng ILWU, kiểm tra "Sec. 3.22, Sec. 4.1" trong `ilwu2022contract`.
- [ ] Mở trang disclaimer của MarineCadastre (`hub.marinecadastre.gov/pages/disclaimer`) để đối chiếu mục 6 của tài liệu pháp lý.
- [ ] Gửi `Noi_Dung_Slide_Phan_2_va_10.docx` và ảnh biểu đồ cho Trần Hồng Lĩnh.
- [ ] Gửi mục 3 ở trên cho nhóm trưởng.

## 5. Đưa lên repo nhóm (theo quy trình Git trong README thành viên)

```bash
git checkout main
git pull origin main
git checkout -b feature/nguyenhuubaoloc
# Chép toàn bộ thư mục này vào:
#   06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/
git add 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc/
git commit -m "feat(loc-nhb): references.bib IEEE, muc 1.4, chuong 5 M5, phap ly - dao duc AI, noi dung slide 2 va 10"
git push origin feature/nguyenhuubaoloc
# Tạo Pull Request vào main; ghi tóm tắt mục 1 và 3 ở trên.
```

Hai tệp `Tai_Lieu_Tuan_Thu_Phap_Ly_Va_Dao_Duc_AI.docx` và `Ban_Khai_Bao_Su_Dung_AI.docx` có tên đúng như danh mục trong `DS317_R11_Nhom03_HoSoNopDoAn/08_QuanLyNhom/README.md`. Theo quy tắc nhóm, chỉ chép sang `08_QuanLyNhom/` sau khi nhóm trưởng duyệt.
