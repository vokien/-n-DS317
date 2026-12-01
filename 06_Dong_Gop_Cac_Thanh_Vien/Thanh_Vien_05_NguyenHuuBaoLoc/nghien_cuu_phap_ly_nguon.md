# Ghi nhớ nghiên cứu pháp lý: nguồn căn cứ cho tài liệu tuân thủ và tuyên bố sử dụng AI

Đề tài: dự đoán ETA tàu biển từ dữ liệu AIS NOAA 2025 và RTMA (môn DS317, UIT)
Ngày lập: 30/11/2026
Phạm vi: chỉ ghi lại nguồn pháp lý và nguồn chính thức để nhóm viết tài liệu. Đây không phải ý kiến tư vấn pháp lý.

Cách đọc:
- **[Đã xác minh]**: đã đọc trực tiếp văn bản gốc (Công báo, Cổng TTĐT Chính phủ hoặc trang chính thức của cơ quan ban hành).
- **[Xác minh một phần]**: nguồn uy tín nhưng là bản đăng lại, bản dịch hoặc bài tóm tắt. Chưa đối chiếu được đầy đủ với bản gốc.
- **[Chưa xác minh]**: chưa tìm được nguồn đủ tin cậy.
- **[Phân tích]**: lập luận của người viết ghi nhớ, không phải nội dung trích từ văn bản.

---

## 1. Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15

Nguồn chính: bản Công báo số 971+972 ngày 24/7/2025 (PDF có chữ ký số của Cổng TTĐT Chính phủ):
https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf
Trang thuộc tính: https://vanban.chinhphu.vn/?pageid=27160&docid=214590&classid=1&typegroupid=3

### 1.1. Thông qua và hiệu lực [Đã xác minh]
- Quốc hội khóa XV thông qua tại kỳ họp thứ 9, ngày **26/6/2025** (dòng cuối văn bản).
- **Điều 38 khoản 1**: "Luật này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2026."
- Bố cục gồm 5 chương, 39 điều (đếm trực tiếp trên bản Công báo).

### 1.2. Phạm vi và đối tượng áp dụng (Điều 1) [Đã xác minh]
- Khoản 2 điểm a: Luật áp dụng với "Cơ quan, tổ chức, cá nhân Việt Nam". Vì vậy sinh viên Việt Nam xử lý dữ liệu cá nhân thuộc đối tượng áp dụng, dù dữ liệu có nguồn nước ngoài.
- [Phân tích] Định nghĩa dữ liệu cá nhân ở Điều 2 nói về "một con người cụ thể", không giới hạn ở công dân Việt Nam.

### 1.3. Định nghĩa (Điều 2) [Đã xác minh]
- **Khoản 1, dữ liệu cá nhân**: "dữ liệu số hoặc thông tin dưới dạng khác xác định hoặc giúp xác định một con người cụ thể, bao gồm: dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm. **Dữ liệu cá nhân sau khi khử nhận dạng không còn là dữ liệu cá nhân.**"
- **Khoản 2, dữ liệu cá nhân cơ bản**: dữ liệu "phản ánh các yếu tố nhân thân, lai lịch phổ biến…, thuộc danh mục do Chính phủ ban hành".
- **Khoản 3, dữ liệu cá nhân nhạy cảm**: dữ liệu "gắn liền với quyền riêng tư của cá nhân, khi bị xâm phạm sẽ gây ảnh hưởng trực tiếp…, thuộc danh mục do Chính phủ ban hành".
- **Khoản 5, chủ thể dữ liệu cá nhân**: "người được dữ liệu cá nhân phản ánh".
- **Khoản 6, xử lý dữ liệu cá nhân**: gồm "thu thập, phân tích, tổng hợp, mã hóa, giải mã, chỉnh sửa, xóa, hủy, khử nhận dạng, cung cấp, công khai, chuyển giao…". Bản thân việc khử nhận dạng cũng là một hoạt động xử lý.
- **Khoản 11, khử nhận dạng dữ liệu cá nhân**: "quá trình thay đổi hoặc xóa thông tin để tạo ra dữ liệu mới **không thể xác định hoặc không thể giúp xác định** được một con người cụ thể."

### 1.4. Khử nhận dạng và mã hóa [Đã xác minh]
- **Điều 12 khoản 1**: mã hóa là chuyển dữ liệu sang dạng không nhận biết được nếu không giải mã; "dữ liệu cá nhân sau khi được mã hóa **vẫn là dữ liệu cá nhân**."
- **Điều 14 khoản 6**, quy định về khử nhận dạng:
  - (a) bên khử nhận dạng phải "kiểm soát và giám sát chặt chẽ quá trình khử nhận dạng" và ngăn truy cập trái phép, làm lộ, làm mất dữ liệu trong quá trình này;
  - (b) "Không được tái nhận dạng dữ liệu cá nhân sau khi đã được khử nhận dạng, trừ trường hợp pháp luật có quy định khác";
  - (c) phải tuân thủ Luật này và pháp luật liên quan.
- Tài liệu giới thiệu Luật đăng trên trang của một trường đại học cũng phân biệt hai trường hợp: dữ liệu đã khử nhận dạng không còn là dữ liệu cá nhân, còn dữ liệu đã mã hóa vẫn là dữ liệu cá nhân vì "luôn có khả năng giải mã". Nguồn: https://www.tgu.edu.vn/upload/files/Tailieu-gioithieu-LuatBaovedulieucanhan.pdf. Ngân hàng Nhà nước cũng đăng một tài liệu cùng tên: https://sbv.gov.vn/documents/20117/1445080/ [Xác minh một phần, vì là tài liệu tuyên truyền, không phải văn bản luật].

### 1.5. Xử lý dữ liệu cho nghiên cứu khoa học và thống kê
- **Luật 91/2025 không có điều khoản miễn trừ riêng cho nghiên cứu khoa học hoặc thống kê** [Đã xác minh: đã tìm các cụm "nghiên cứu", "khoa học", "thống kê" trong toàn văn Công báo]. Cụm "nghiên cứu khoa học" chỉ xuất hiện ở Điều 6 (hợp tác quốc tế về đào tạo và nghiên cứu khoa học trong bảo vệ dữ liệu cá nhân). Điều 18 khoản 3 ưu tiên khai thác dữ liệu cá nhân cho quản lý nhà nước và cho đơn vị sự nghiệp công lập thí điểm chính sách phát triển khoa học, công nghệ.
- **Điều 19 khoản 1** liệt kê các trường hợp xử lý không cần sự đồng ý: (a) cấp bách, bảo vệ tính mạng và quyền lợi; (b) tình trạng khẩn cấp, an ninh quốc gia, phòng chống tội phạm; (c) hoạt động của cơ quan nhà nước; (d) thực hiện thỏa thuận với chủ thể; (đ) "Trường hợp khác theo quy định của pháp luật". Nghiên cứu của sinh viên không thuộc trường hợp nào được nêu đích danh.
- **Điều 9**: sự đồng ý là nền tảng chung. Theo **Điều 11 khoản 1**, dữ liệu thu thập "phải được sự đồng ý của chủ thể dữ liệu cá nhân trước khi thu thập, trừ trường hợp pháp luật có quy định khác".
- **Nghị định 356/2025/NĐ-CP, Điều 10 khoản 1**: "Các tổ chức, cá nhân được quyền sử dụng dữ liệu cá nhân để nghiên cứu, phát triển các thuật toán tự học, hệ thống trí tuệ nhân tạo… nhưng cần bảo đảm tuân thủ các quy định về bảo vệ dữ liệu cá nhân." [Đã xác minh trên bản Công báo số 18 ngày 18/01/2026.] Điều 32 khoản 7 của Nghị định này chỉ liệt kê "Xử lý dữ liệu cá nhân phục vụ công tác thống kê, khoa học" như một hướng nghiên cứu giải pháp bảo vệ dữ liệu. Đây không phải căn cứ miễn trừ.
- **Điều 30** Luật 91 (dữ liệu lớn, AI, điện toán đám mây): dữ liệu cá nhân phải được xử lý đúng mục đích, "giới hạn trong phạm vi cần thiết". Theo khoản 4, việc xử lý bằng AI phải "phân loại theo mức độ rủi ro".

### 1.6. Dữ liệu lấy từ nguồn công khai
- **Luật 91 không có điều khoản riêng** về thu thập lại dữ liệu cá nhân đã được công khai ở nguồn khác [Đã xác minh qua tìm kiếm toàn văn].
- **Điều 11 khoản 3**: tổ chức, cá nhân (không phải cơ quan Đảng, Nhà nước) "được phân tích, tổng hợp dữ liệu cá nhân từ nguồn dữ liệu cá nhân **được phép xử lý** theo quy định của pháp luật".
- **Điều 16** quy định việc chính mình công khai dữ liệu cá nhân, ví dụ khi đăng lên web demo hoặc GitHub. Khoản 1: chỉ công khai "với mục đích cụ thể", phạm vi và loại dữ liệu phải phù hợp mục đích. Khoản 2: chỉ được công khai khi (a) có sự đồng ý, (b) theo quy định pháp luật, (c) trường hợp ở điểm b khoản 1 Điều 19, hoặc (d) để thực hiện nghĩa vụ hợp đồng. Khoản 5: bên công khai phải kiểm soát, giám sát và ngăn chặn hành vi xử lý trái phép trong khả năng của mình.
- [Phân tích] Dữ liệu "đã công khai" không tự động được xử lý tự do. Nếu một trường dữ liệu là dữ liệu cá nhân, việc đăng lại công khai phải có một căn cứ theo Điều 16 khoản 2.

### 1.7. Hành vi bị cấm và chế tài
- **Điều 7** [Đã xác minh] cấm, trong đó có: khoản 4 "Xử lý dữ liệu cá nhân trái quy định của pháp luật"; khoản 6 "Mua, bán dữ liệu cá nhân"; khoản 7 "Chiếm đoạt, cố ý làm lộ, làm mất dữ liệu cá nhân".
- **Điều 8** [Đã xác minh]:
  - khoản 1: tùy tính chất, người vi phạm bị xử phạt hành chính hoặc truy cứu trách nhiệm hình sự, và phải bồi thường nếu gây thiệt hại;
  - khoản 3: mua bán dữ liệu bị phạt tối đa 10 lần khoản thu trái phép;
  - khoản 4: vi phạm về chuyển dữ liệu xuyên biên giới bị phạt tối đa 5% doanh thu năm liền trước;
  - khoản 5: vi phạm khác bị phạt tối đa 03 tỷ đồng;
  - khoản 6: các mức trên áp dụng cho tổ chức, mức tối đa với cá nhân bằng một nửa.
- **Nghị định xử phạt** [Đã xác minh số hiệu và ngày]: **Nghị định 330/2026/NĐ-CP** quy định xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng và bảo vệ dữ liệu cá nhân. Ban hành và có hiệu lực ngày **19/8/2026**. Nguồn: https://chinhphu.vn/?pageid=27160&docid=219266&classid=1&typegroupid=4
  - Báo Chính phủ nêu các khung phạt 20–40 triệu, 30–50 triệu, 40–60 triệu và 50–70 triệu đồng cho các nhóm hành vi như xử lý ngoài mục đích hoặc không có đồng ý. Nguồn: https://baochinhphu.vn/muc-xu-phat-vi-pham-hanh-chinh-doi-voi-hanh-vi-vi-pham-ve-bao-ve-du-lieu-ca-nhan-102260822154959691.htm. **Số điều, khoản cụ thể và mức phạt áp dụng cho cá nhân hay tổ chức: chưa xác minh trên văn bản gốc.**

---

## 2. Luật Dữ liệu số 60/2024/QH15

Nguồn chính: bản Công báo số 1523+1524 ngày 29/12/2024: https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/01/luat60.pdf
Trang thuộc tính: https://congbao.chinhphu.vn/van-ban/luat-so-60-2024-qh15-43563.htm

### 2.1. Thông qua và hiệu lực [Đã xác minh]
- Quốc hội khóa XV thông qua tại kỳ họp thứ 8, ngày **30/11/2024**.
- **Điều 45**: "Luật này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2025."
- Sửa đổi sau đó [Xác minh một phần]: Văn bản hợp nhất 42/VBHN-VPQH ngày 16/3/2026 ghi Luật An ninh mạng số 116/2025/QH15 (hiệu lực 01/7/2026) đã sửa một số cụm từ ở Điều 25, 33, 39 và 43. Điều 1, 2, 3 và 23 không thay đổi. Nguồn: https://luatvietnam.vn/khoa-hoc/van-ban-hop-nhat-42-vbhn-vpqh-2026-hop-nhat-luat-du-lieu-430724-d5.html

### 2.2. Phạm vi và đối tượng áp dụng [Đã xác minh]
- **Điều 1**: Luật quy định "về dữ liệu số; xây dựng, phát triển, bảo vệ, quản trị, xử lý, sử dụng dữ liệu số…".
- **Điều 2**: áp dụng với (1) cơ quan, tổ chức, cá nhân Việt Nam; (2) cơ quan, tổ chức, cá nhân nước ngoài tại Việt Nam; (3) bên nước ngoài tham gia hoạt động dữ liệu số tại Việt Nam.
- **Điều 23 khoản 1**: "Cơ quan, tổ chức, cá nhân được **tự do chuyển dữ liệu từ nước ngoài về Việt Nam, xử lý dữ liệu của nước ngoài tại Việt Nam**, được Nhà nước bảo vệ các quyền và lợi ích hợp pháp…"
- [Phân tích] Sinh viên Việt Nam xử lý dữ liệu mở của Hoa Kỳ vẫn thuộc đối tượng của Luật (Điều 2 khoản 1). Phần lớn nghĩa vụ cụ thể lại dành cho cơ quan nhà nước hoặc cho dữ liệu cốt lõi, dữ liệu quan trọng. Với cá nhân, các quy định liên quan trực tiếp gồm:
  - nguyên tắc chung (Điều 5) và hành vi bị cấm (Điều 10);
  - Điều 11 khoản 3: được thu thập dữ liệu phục vụ hoạt động của mình "phù hợp với quy định của pháp luật" và "Chịu trách nhiệm đối với dữ liệu do mình thu thập, tạo lập";
  - Điều 15 khoản 4: chủ sở hữu, chủ quản dữ liệu ngoài khu vực nhà nước quản trị dữ liệu "căn cứ vào điều kiện thực tế";
  - Điều 19 khoản 2: được phân tích, tổng hợp dữ liệu "từ nguồn dữ liệu được phép truy cập, sử dụng";
  - Điều 25 khoản 3: chủ quản dữ liệu ngoài khu vực nhà nước "tự đánh giá, xác định rủi ro".
- Danh mục dữ liệu cốt lõi, dữ liệu quan trọng ban hành theo **Quyết định 20/2025/QĐ-TTg**, áp dụng theo tiêu chí tại Nghị định 165/2025/NĐ-CP. Nguồn: https://baochinhphu.vn/ban-hanh-danh-muc-du-lieu-cot-loi-du-lieu-quan-trong-102250702162908953.htm. Ngày ký Quyết định 20/2025/QĐ-TTg: chưa xác minh. [Phân tích] Dữ liệu AIS vùng biển Hoa Kỳ khó có khả năng thuộc danh mục này.

### 2.3. Định nghĩa liên quan (Điều 3) [Đã xác minh]
- **Khoản 1, dữ liệu số**: "dữ liệu về sự vật, hiện tượng, sự kiện, bao gồm một hoặc kết hợp các dạng âm thanh, hình ảnh, chữ số, chữ viết, ký hiệu được thể hiện dưới dạng kỹ thuật số".
- **Khoản 4, dữ liệu mở**: "dữ liệu mà mọi cơ quan, tổ chức, cá nhân có nhu cầu đều được tiếp cận, chia sẻ, khai thác, sử dụng."
- **Khoản 5, dữ liệu gốc**; **khoản 8, xử lý dữ liệu**.
- **Khoản 12, chủ thể dữ liệu**: "cơ quan, tổ chức, cá nhân được dữ liệu phản ánh". Khác với Luật 91, khái niệm này bao gồm cả tổ chức.
- **Khoản 13, 14**: chủ quản dữ liệu, chủ sở hữu dữ liệu. **Khoản 16**: mã hóa dữ liệu.

### 2.4. Chất lượng và quản trị dữ liệu [Đã xác minh]
- **Điều 12 khoản 1**: "Bảo đảm chất lượng dữ liệu là bảo đảm tính chính xác, hợp lệ, toàn vẹn, đầy đủ, cập nhật kịp thời, thống nhất của dữ liệu." Khoản 2 là nghĩa vụ của cơ quan nhà nước.
- **Điều 15 khoản 1**: quản trị dữ liệu gồm chính sách, quy trình và tiêu chuẩn bảo đảm dữ liệu "đầy đủ, chính xác, toàn vẹn, nhất quán, thống nhất, được chuẩn hóa, an toàn, bảo mật, kịp thời".
- **Điều 25 khoản 1**: rủi ro trong xử lý dữ liệu gồm "rủi ro quyền riêng tư, rủi ro an ninh mạng, rủi ro nhận dạng và quản lý truy cập…".
- **Điều 5 khoản 3**: thu thập, cập nhật dữ liệu "chính xác, có tính kế thừa; bảo đảm tính toàn vẹn, tin cậy".
- **Điều 24**: hoạt động khoa học, công nghệ và đổi mới sáng tạo với dữ liệu, gồm AI và dữ liệu lớn, phải tuân thủ các nguyên tắc của Luật.

### 2.5. Dữ liệu xuyên biên giới [Đã xác minh]
- **Điều 23 khoản 1**: được tự do chuyển dữ liệu từ nước ngoài về Việt Nam.
- **Điều 23 khoản 2**: chiều chuyển ra nước ngoài chỉ được quy định riêng cho dữ liệu cốt lõi, dữ liệu quan trọng.
- [Phân tích] Việc đẩy mã nguồn hoặc dữ liệu lên GitHub, Streamlit Cloud (máy chủ ở nước ngoài) không chạm tới Điều 23 khoản 2 nếu dữ liệu không thuộc nhóm cốt lõi hoặc quan trọng.
- Với dữ liệu cá nhân, Luật 91 Điều 20 khoản 1 coi các trường hợp sau là chuyển xuyên biên giới: (b) chuyển cho tổ chức, cá nhân ở nước ngoài; (c) dùng nền tảng ở nước ngoài để xử lý dữ liệu cá nhân **được thu thập tại Việt Nam**. Theo khoản 2, phải lập hồ sơ đánh giá tác động. [Phân tích] Dữ liệu AIS thu tại Hoa Kỳ không phải dữ liệu "được thu thập tại Việt Nam".

---

## 3. Nghị định hướng dẫn

| Văn bản | Nội dung | Ngày ban hành | Hiệu lực | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| **Nghị định 13/2023/NĐ-CP** | Bảo vệ dữ liệu cá nhân (cũ) | 17/4/2023 | **Hết hiệu lực từ 01/01/2026** theo Điều 42 khoản 2 Nghị định 356/2025 | Công báo NĐ 356 (dưới) | Đã xác minh |
| **Nghị định 356/2025/NĐ-CP** | Quy định chi tiết và biện pháp thi hành Luật BVDLCN | 31/12/2025 | 01/01/2026 (Điều 42 khoản 1) | https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-356-2025-nd-cp-468371.htm ; PDF: https://congbaocdn.chinhphu.vn/180507251028987904/2026/1/17/356signed-1768638052103952849513.pdf | Đã xác minh |
| **Nghị định 330/2026/NĐ-CP** | Xử phạt VPHC về an ninh mạng và bảo vệ dữ liệu cá nhân | 19/8/2026 | 19/8/2026 | https://chinhphu.vn/?pageid=27160&docid=219266&classid=1&typegroupid=4 | Đã xác minh (metadata) |
| **Nghị định 165/2025/NĐ-CP** | Quy định chi tiết và biện pháp thi hành Luật Dữ liệu | 30/6/2025 | 01/7/2025 | https://chinhphu.vn/?pageid=27160&docid=214331 | Đã xác minh (metadata); nội dung điều khoản chưa đọc |
| **Quyết định 20/2025/QĐ-TTg** | Danh mục dữ liệu cốt lõi, dữ liệu quan trọng | chưa xác minh (tin đăng 02/7/2025) | chưa xác minh | baochinhphu.vn (link ở mục 2.2) | Xác minh một phần |

Một số nội dung Nghị định 356/2025 có ích cho đề tài [Đã xác minh trên bản Công báo]:
- **Điều 3, danh mục dữ liệu cá nhân cơ bản**. Khoản 7: "Số điện thoại, số định danh cá nhân, số hộ chiếu, số giấy phép lái xe, **số biển số xe**". Khoản 11: "Các thông tin khác gắn liền với một con người cụ thể hoặc giúp xác định một con người cụ thể…".
- **Điều 4 khoản 1 điểm h, dữ liệu nhạy cảm**: "Vị trí của cá nhân được xác định qua dịch vụ định vị". Luật 91 Điều 31 khoản 1 định nghĩa dữ liệu vị trí cá nhân là dữ liệu xác định qua công nghệ định vị "để biết vị trí và giúp xác định con người cụ thể".
- **Điều 7 khoản 5**: "Dữ liệu cá nhân phải được khử nhận dạng trước khi giao dịch trên sàn dữ liệu."
- **Điều 11 khoản 2 điểm b** (chuỗi khối): "chỉ lưu trữ khi dữ liệu cá nhân đã được khử nhận dạng **hoặc** lưu trữ giá trị băm của dữ liệu cá nhân". [Phân tích] Câu này đặt "giá trị băm" cạnh, chứ không đồng nhất với, "đã được khử nhận dạng". Đây là dấu hiệu văn bản không coi băm là khử nhận dạng.
- **Điều 34 khoản 4** và **Điều 36 khoản 1**: Bộ Công an chủ trì, phối hợp Bộ KH&CN xây dựng "quy chuẩn kỹ thuật khử nhận dạng dữ liệu cá nhân, ẩn danh dữ liệu cá nhân". **Đến nay chưa tìm thấy quy chuẩn kỹ thuật này đã được ban hành** [Chưa xác minh].

---

## 4. Trí tuệ nhân tạo: luật, khung đạo đức và nguyên tắc

### 4.1. Luật Trí tuệ nhân tạo số 134/2025/QH15 [Đã xác minh metadata; nội dung điều: Xác minh một phần]
- Thông qua ngày **10/12/2025**, hiệu lực **01/3/2026** (Điều 34), đăng Công báo số 40 ngày 22/01/2026.
  - Trang thuộc tính: https://congbao.chinhphu.vn/van-ban/luat-so-134-2025-qh15-468694.htm
  - Bản PDF gốc (dạng ảnh scan): https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/01/luat134.signed.pdf
- Nội dung điều khoản dưới đây đọc từ bản DOCX do LuatVietnam đăng (https://static3.luatvietnam.vn/uploaded/others/2025/12/25/luat-134-2025-qh15_2512152052.docx). Đã đối chiếu số điều và tiêu đề với bản dịch tiếng Anh (https://english.luatvietnam.vn/law-no-134-2025-qh15-dated-december-10-2025-of-the-national-assembly-on-artificial-intelligence-422299-doc1.html). Bản PDF Công báo là ảnh scan nên chưa đối chiếu từng chữ được.
- **Điều 3 khoản 5, bên triển khai**: tổ chức, cá nhân sử dụng hệ thống AI "trong hoạt động nghề nghiệp, thương mại hoặc cung cấp dịch vụ; **không bao gồm trường hợp sử dụng cho mục đích cá nhân, phi thương mại**."
- **Điều 3 khoản 6, người sử dụng**: tổ chức, cá nhân "trực tiếp tương tác với hệ thống trí tuệ nhân tạo hoặc sử dụng kết quả đầu ra của hệ thống đó." [Phân tích] Nhóm sinh viên dùng Claude hoặc các công cụ khác để soạn thảo, viết mã là "người sử dụng". Ở hoạt động học tập phi thương mại, nhóm không phải "bên triển khai".
- **Điều 4, nguyên tắc cơ bản**: khoản 1 "Lấy con người làm trung tâm; bảo đảm quyền con người, quyền riêng tư…"; khoản 2 "Trí tuệ nhân tạo phục vụ con người, không thay thế thẩm quyền và trách nhiệm của con người"; khoản 3 "Bảo đảm công bằng, minh bạch, không thiên lệch… thực hiện trách nhiệm giải trình".
- **Điều 6 khoản 3** (rất liên quan): "Việc ứng dụng trí tuệ nhân tạo trong hoạt động nghiên cứu khoa học phải bảo đảm tuân thủ **đạo đức nghiên cứu, liêm chính khoa học và phòng ngừa hành vi gian lận, đạo văn** trong quá trình nghiên cứu và công bố kết quả."
- **Điều 11, trách nhiệm minh bạch**:
  - khoản 1: nhà cung cấp phải để người dùng biết khi đang tương tác với AI;
  - khoản 2: nội dung âm thanh, hình ảnh, video do AI tạo ra phải được đánh dấu dạng máy đọc;
  - khoản 3: bên triển khai phải "thông báo rõ ràng" khi công bố nội dung do AI tạo hoặc chỉnh sửa "nếu nội dung đó có khả năng gây nhầm lẫn về tính xác thực";
  - khoản 4: phải gắn nhãn nội dung mô phỏng người thật hoặc sự kiện thực.
- **Điều 26, Khung đạo đức AI quốc gia**: có 4 nhóm nguyên tắc (an toàn; tôn trọng quyền, công bằng, minh bạch; hạnh phúc và phát triển bền vững; đổi mới có trách nhiệm). Khoản 4: Nhà nước **khuyến khích** tổ chức, cá nhân áp dụng. Khoản 5: Bộ trưởng Bộ KH&CN ban hành Khung.
- **Điều 33**: bãi bỏ một số chương, điều của Luật Công nghiệp công nghệ số 71/2025/QH15 có liên quan đến AI.
- **Nghị định 142/2026/NĐ-CP** quy định chi tiết Luật AI: ban hành 30/4/2026, hiệu lực 01/5/2026, Công báo số 278. Nguồn: https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-142-2026-nd-cp-469480.htm. [Đã xác minh metadata; nội dung chưa đọc.]

### 4.2. Thông tư 05/2026/TT-BKHCN ban hành Khung đạo đức AI quốc gia [Đã xác minh, bản sao y của UBND tỉnh Thái Nguyên]
- Ban hành và có hiệu lực ngày **10/3/2026** (Điều 4).
  - Bản sao: https://storage-vnportal.vnpt.vn/gov-tnn/10092/FileQuanTriTinTuc/TT%2005-2026%20TT-BKHCN%20ban%20h%C3%A0nh%20Khung%20%C4%91%E1%BA%A1o%20%C4%91%E1%BB%A9c%20tr%C3%AD%20tu%E1%BB%87%20nh%C3%A2n%20t%E1%BA%A1o%20qu%E1%BB%91c%20gia.pdf
  - Tóm tắt: https://luatvietnam.vn/khoa-hoc/thong-tu-05-2026-tt-bkhcn-khung-dao-duc-tri-tue-nhan-tao-quoc-gia-428282-d1.html
- **Điều 1, phạm vi**: khoản 2 áp dụng **bắt buộc** cho hệ thống AI phục vụ quản lý nhà nước và dịch vụ công. Khoản 3: các tổ chức, cá nhân khác "**được khuyến khích** áp dụng". Với đồ án sinh viên, Thông tư có tính khuyến nghị.
- **Điều 3 khoản 2 điểm c, minh bạch**: "xây dựng thông báo phù hợp về việc có sử dụng trí tuệ nhân tạo; bảo đảm cung cấp thông tin ở mức hợp lý về mục tiêu, phạm vi, dữ liệu, cách thức hoạt động tổng quát và giới hạn của hệ thống; bảo đảm không gây hiểu nhầm về năng lực của hệ thống."
- **Điều 3 khoản 2 điểm d**: chuẩn bị tài liệu giải thích và bằng chứng về quá trình thiết kế, huấn luyện, kiểm thử. Phải phân định rõ ai chịu trách nhiệm giải trình.
- **Điều 3 khoản 1 điểm b**: thiết lập tiêu chí chất lượng dữ liệu, mô hình và đầu ra; kiểm thử trước khi triển khai.
- **Điều 3 khoản 2 điểm a, b**: không xâm phạm quyền riêng tư, dữ liệu cá nhân; nhận diện và giảm thiểu thiên lệch dữ liệu, thiên lệch mô hình.

### 4.3. Quyết định 1290/QĐ-BKHCN ngày 11/6/2024 [Xác minh một phần]
- Ban hành "Hướng dẫn một số nguyên tắc về nghiên cứu, phát triển các hệ thống trí tuệ nhân tạo có trách nhiệm" (phiên bản 1.0). Văn bản mang tính **tự nguyện**, gồm 9 nguyên tắc: hợp tác và đổi mới; minh bạch; khả năng kiểm soát; an toàn; bảo mật; quyền riêng tư; tôn trọng quyền và phẩm giá con người; hỗ trợ người dùng; trách nhiệm giải trình.
- Nguồn: https://nhandan.vn/nghien-cuu-phat-trien-cac-he-thong-tri-tue-nhan-tao-co-trach-nhiem-post814609.html ; https://insightplus.bakermckenzie.com/bm/data-technology/vietnam-balancing-ai-benefits-and-risks-vietnams-approach-to-responsible-ai-development-through-voluntary-principles
- Chưa đọc bản gốc. **Chưa xác minh** Quyết định này có bị Thông tư 05/2026 thay thế hay không. Nên trích Thông tư 05/2026 làm căn cứ chính.

---

## 5. MMSI có phải dữ liệu cá nhân? Băm SHA-256 cắt ngắn là khử nhận dạng hay bút danh hóa?

### 5.1. MMSI của tàu thương mại thuộc sở hữu doanh nghiệp
- **Không tìm thấy** hướng dẫn chính thức nào của cơ quan Việt Nam về MMSI hoặc định danh tàu [Chưa xác minh / không có nguồn].
- Căn cứ để lập luận [Đã xác minh văn bản]:
  - Luật 91 Điều 2 khoản 1 chỉ coi là dữ liệu cá nhân khi thông tin "xác định hoặc giúp xác định **một con người cụ thể**". Khoản 5: chủ thể là "người" được dữ liệu phản ánh.
  - Ngược lại, Luật 60 Điều 3 khoản 12 định nghĩa "chủ thể dữ liệu" gồm cả tổ chức. Như vậy dữ liệu về tàu của doanh nghiệp là "dữ liệu" theo Luật 60, nhưng tự nó không phải "dữ liệu cá nhân" theo Luật 91.
  - Nghị định 356 Điều 3 khoản 7 xếp "số biển số xe" vào dữ liệu cá nhân cơ bản. Khoản 11 có mục mở "thông tin khác gắn liền với… hoặc giúp xác định một con người cụ thể". [Phân tích] Định danh của phương tiện có thể là dữ liệu cá nhân khi phương tiện gắn với một cá nhân (chủ sở hữu hoặc người vận hành là cá nhân). Với tàu hàng và tàu dầu do doanh nghiệp sở hữu, MMSI chủ yếu định danh một đài tàu hoặc pháp nhân, nên **thông thường không phải dữ liệu cá nhân**. Rủi ro còn lại là MMSI có thể kết hợp với cơ sở dữ liệu khác để lần ra thuyền trưởng hoặc thuyền viên. FAQ của NOAA cũng nêu MMSI "can be used to combine this data with other public or licensed maritime databases to retrieve ownership information".
- Thông lệ quốc tế (EU/GDPR, **không phải luật Việt Nam**) [Đã xác minh]:
  - CESNI/CCNR, *RIS-GDPR Guidelines* (23/4/2025), https://www.cesni.eu/wp-content/uploads/2025/05/ligne_dir_sif_rgpd_2025_04_EN.pdf. Văn bản viết: "Where the owner, the operator or the shipper is a natural person, the identification data … is considered to be personal data". Với cơ quan quản lý đường thủy, số ENI là dữ liệu cá nhân vì cơ quan này tra chéo được ra chủ tàu. Văn bản cũng viết: "dynamic data does not constitute personal data" (vị trí, tốc độ), nhưng thành dữ liệu cá nhân khi gắn với định danh tra chéo được.
  - Kết luận chung của thông lệ: định danh tàu là dữ liệu cá nhân khi chủ tàu hoặc người vận hành là thể nhân, hoặc khi bên xử lý có phương tiện hợp lý để liên kết tới một cá nhân.

### 5.2. SHA-256(MMSI) cắt còn 8 ký tự hex, không khóa, không salt
- **Luật Việt Nam** [Đã xác minh văn bản; áp dụng vào trường hợp này là phân tích]:
  - Khử nhận dạng đòi hỏi dữ liệu mới "không thể xác định hoặc không thể giúp xác định" con người cụ thể (Luật 91 Điều 2 khoản 11).
  - Mã hóa thì vẫn là dữ liệu cá nhân (Điều 12 khoản 1).
  - Nghị định 356 Điều 11 khoản 2 điểm b đặt "giá trị băm" tách biệt với "đã được khử nhận dạng".
  - [Phân tích] Hàm băm không khóa trên một không gian định danh nhỏ có thể dò ngược, nên kết quả **không đạt** chuẩn "không thể xác định" của khử nhận dạng. Trong trường hợp MMSI là dữ liệu cá nhân, giá trị băm vẫn nên được coi là dữ liệu cá nhân (bút danh hóa).
- **Thông lệ quốc tế** (không phải luật Việt Nam) [Đã xác minh]:
  - GDPR, Recital 26 (https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679 ; nội dung đã đối chiếu tại https://gdpr-info.eu/recitals/no-26/): "Personal data which have undergone pseudonymisation, which could be attributed to a natural person by the use of additional information should be considered to be information on an identifiable natural person."
  - AEPD (Tây Ban Nha) và EDPS, *Introduction to the Hash Function as a Personal Data Pseudonymisation Technique*, bản 10/2019 (https://www.aepd.es/documento/estudio-hash-anonimidad-en.pdf). Tài liệu viết: "Application of such techniques may sometimes entail a high risk of identifying the message generating the hash". Ví dụ trong đó: băm số điện thoại có thể bị lập bảng tra toàn bộ "in less than 20 seconds". Tài liệu cũng liệt kê salt và khóa bí mật là biện pháp giảm rủi ro.
  - Article 29 Working Party, *Opinion 05/2014 on Anonymisation Techniques* (WP216, 10/4/2014), https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf. Ý kiến này xếp hàm băm vào kỹ thuật **bút danh hóa (pseudonymisation)**, không phải ẩn danh hóa. Phần này dựa trên các bài tóm tắt; chưa trích nguyên văn đoạn liên quan.
  - EDPB, *Guidelines 01/2025 on Pseudonymisation* (bản v1 lấy ý kiến 17/1–14/3/2025), https://www.edpb.europa.eu/public-consultations/guidelines-012025-on-pseudonymisation_en. Chưa đọc nội dung, chỉ dẫn để tham khảo.
- **[Phân tích kỹ thuật]**:
  - MMSI có 9 chữ số, tức tối đa 10⁹ giá trị (khoảng 2³⁰). Tám ký tự hex tương ứng 32 bit (khoảng 4,3×10⁹ giá trị).
  - Kẻ tấn công chỉ cần băm toàn bộ 10⁹ MMSI có thể có. Việc này khả thi trên máy tính cá nhân. Đơn giản hơn nữa, họ chỉ cần băm danh sách MMSI có sẵn trong chính bộ dữ liệu công khai MarineCadastre, rồi so khớp gần như tức thì.
  - Vì không gian băm (2³²) lớn hơn không gian MMSI, phần lớn giá trị băm ánh xạ ngược về đúng một MMSI.
  - Kết luận: đây là **bút danh hóa yếu**, không phải ẩn danh hóa hay khử nhận dạng. Nếu muốn mạnh hơn, nên dùng HMAC với khóa bí mật không công bố, hoặc thay bằng mã ngẫu nhiên.
  - Với tàu doanh nghiệp, vì MMSI thông thường không phải dữ liệu cá nhân (mục 5.1), việc băm chủ yếu là **biện pháp giảm thiểu tự nguyện**. Tài liệu tuân thủ không nên mô tả đó là "ẩn danh hóa".
  - File CSV mẫu còn MMSI gốc: nên ghi rõ đây là dữ liệu công khai từ nguồn gốc, hoặc thay bằng giá trị đã băm cho nhất quán.

---

## 6. Phía Hoa Kỳ: điều kiện sử dụng dữ liệu

### 6.1. MarineCadastre.gov, AIS (Nationwide Automatic Identification System 2025) [Đã xác minh]
- Hồ sơ metadata NOAA InPort (https://www.fisheries.noaa.gov/inport/item/77594):
  - Access Constraints: "None";
  - Use Constraints: "For coastal and ocean planning";
  - Đơn vị ghi công: "U.S. Coast Guard Navigation Center, Bureau of Ocean Energy Management, NOAA Office for Coastal Management";
  - Liên kết miễn trừ trách nhiệm (disclaimer): https://www.marinecadastre.gov/about/disclaimer.html, nay chuyển hướng sang https://hub.marinecadastre.gov/pages/disclaimer. Trang này hiển thị bằng JavaScript nên **chưa đọc được nguyên văn** [Chưa xác minh nội dung].
- *AIS FAQ* của NOAA Office for Coastal Management, bản 5/2026 (https://coast.noaa.gov/data/marinecadastre/ais/faq.pdf):
  - Mục đích: "These data are intended for coastal and ocean planning purposes only."
  - Phân phối lại: "Yes, you may release derived products built from these data. Please cite your data source to promote transparency."
  - Bản quyền (theo USCG NAVCEN): "The historical data are generally considered public domain". FAQ cũng nêu ràng buộc của USCG: không dùng ngoài mục đích công bố, không "retransmit or redistribute AIS information … in any form other than those intended for the disclosure", và "shall not charge a fee".
  - Theo 17 U.S.C. § 403, nếu tác phẩm có bản quyền chủ yếu gồm tài liệu của Chính phủ Hoa Kỳ thì phải ghi chú phần tài liệu đó.
  - Mẫu trích dẫn: "NOAA Office for Coastal Management. ([Year]). [Title of Dataset]. Marine Cadastre. https://marinecadastre.gov."
- Các hồ sơ InPort cũ cũng ghi NOAA không bảo đảm về độ chính xác và đầy đủ của dữ liệu, kèm cảnh báo "not for navigation" [Xác minh một phần qua kết quả tìm kiếm].

### 6.2. NOAA RTMA (Real-Time Mesoscale Analysis) [Đã xác minh]
- Trang NOAA Open Data Dissemination trên AWS (https://registry.opendata.aws/noaa-rtma/) ghi:
  - "NOAA data disseminated through NODD are open to the public and can be used as desired."
  - "NOAA requests attribution for the use or dissemination of unaltered NOAA data."
  - Không được ngụ ý NOAA bảo trợ hoặc liên kết.
  - "If you modify NOAA data, you may not state or imply that it is original, unaltered NOAA data."
- Tài liệu sản phẩm: https://www.nco.ncep.noaa.gov/pmb/products/rtma/ ; mô tả hệ thống: https://emc.ncep.noaa.gov/emc/pages/numerical_forecast_systems/rtma.php
- Trang miễn trừ của NWS (https://www.weather.gov/disclaimer): thông tin trên trang NWS "are in the public domain, unless specifically noted otherwise". Không được sửa nội dung rồi trình bày như tài liệu chính thức. NWS từ chối mọi bảo đảm.
- Nếu nhóm tải RTMA qua kênh khác (NOMADS, Google Earth Engine…), điều kiện về cơ bản tương tự nhưng **chưa kiểm tra riêng từng kênh**.

---

## 7. Liêm chính học thuật và sử dụng AI trong trường đại học

### 7.1. Cấp quốc gia: Thông tư 49/2026/TT-BGDĐT [Xác minh một phần]
- "Quy định ứng dụng công nghệ trong giáo dục đại học, giáo dục nghề nghiệp", ban hành **30/6/2026**, hiệu lực **15/8/2026** (Điều 22 khoản 1).
  - Nguồn: https://luatvietnam.vn/giao-duc/thong-tu-49-2026-tt-bgddt-ung-dung-cong-nghe-trong-giao-duc-dai-hoc-va-nghe-nghiep-439350-d1.html
  - Tin Bộ KH&CN: https://mst.gov.vn/tu-15-8-su-dung-ai-trong-giao-duc-phai-bao-dam-liem-chinh-hoc-thuat-197260812165744069.htm
  - Chưa đọc bản Công báo.
- **Điều 10 khoản 1**: "công nghệ số và trí tuệ nhân tạo chỉ là công cụ hỗ trợ, không thay thế trách nhiệm học thuật của người học".
- **Điều 10 khoản 2**, các hành vi vi phạm: điểm a "Sử dụng công nghệ, bao gồm trí tuệ nhân tạo, để gian lận trong học tập, kiểm tra, đánh giá hoặc nghiên cứu khoa học"; điểm đ "Không công bố hoặc công bố không đầy đủ việc sử dụng công nghệ, trí tuệ nhân tạo khi có yêu cầu theo quy định nội bộ".
- **Điều 10 khoản 3 điểm b**: người học phải "công bố việc sử dụng công nghệ, trí tuệ nhân tạo theo quy định và chịu trách nhiệm về sản phẩm học tập". **Điều 21 khoản 2** có yêu cầu tương tự.
- **Điều 10 khoản 3 điểm a** và **Điều 18 khoản 3 điểm e**: cơ sở giáo dục phải ban hành quy định nội bộ về liêm chính học thuật và có quy định hoặc bộ quy tắc ứng xử về sử dụng AI.

### 7.2. ĐHQG-HCM
- **Không tìm thấy** văn bản cấp ĐHQG-HCM hướng dẫn sinh viên sử dụng AI tạo sinh, tính đến 30/11/2026 [Chưa xác minh / không tìm thấy].
- Một số trường thành viên đã có quy định riêng. Ví dụ, ĐH KHXH&NV yêu cầu khai báo tỷ lệ nội dung có AI hỗ trợ và trích dẫn nội dung do AI viết, hiệu lực 15/1/2025 (báo Thanh Niên: https://thanhnien.vn/truong-thanh-vien-dh-quoc-gia-tphcm-quy-dinh-liem-chinh-hoc-thuat-khi-dung-ai-18525011917005522.htm) [Xác minh một phần, nguồn báo chí]. Quy định này không áp dụng cho UIT.

### 7.3. UIT
- **Quyết định 851/QĐ-ĐHCNTT ngày 14/8/2024** ban hành "Quy định về Liêm chính học thuật tại Trường Đại học Công nghệ Thông tin", hiệu lực **01/9/2024**, do Hiệu trưởng Nguyễn Hoàng Tú Anh ký [Đã xác minh: đã đọc bản scan trang 1–5]. Nguồn: https://khcn.uit.edu.vn/sites/default/files/documents/851-qd-dhcntt-14-08-2024-scan.pdf
  - Điều 1 khoản 3: áp dụng cho "viên chức, người lao động và người học của Trường".
  - Điều 2 khoản 8 định nghĩa đạo văn, gồm việc "sử dụng có chủ ý hoặc không có chủ ý" câu văn, ý tưởng… của người khác mà không ghi nhận. Khoản 10 định nghĩa gian lận.
  - Điều 3: nguyên tắc liêm chính trong học tập; hành vi vi phạm có thể bị phát hiện qua phần mềm phát hiện trùng lặp.
  - Trong 5 trang đầu đã đọc (Chương 1, Chương 2, đầu Chương 3) **không có điều khoản nào nhắc trực tiếp tới AI hay công cụ tạo sinh**. Các trang 6–13 chưa đọc kỹ.
- **Chưa tìm thấy** quy định hoặc bộ quy tắc ứng xử riêng của UIT về sử dụng AI theo yêu cầu của Thông tư 49/2026 [Chưa xác minh]. Nhóm nên hỏi giảng viên phụ trách DS317 hoặc Phòng Đào tạo, Phòng KHCN để xác nhận.

---

## Bảng tổng hợp khẳng định

| Khẳng định | Trạng thái | Nguồn |
|---|---|---|
| Luật 91/2025/QH15 thông qua 26/6/2025, hiệu lực 01/01/2026 (Điều 38) | Đã xác minh | Công báo 971+972: congbaocdn.chinhphu.vn/.../57730-1-2025971-97291-2025-qh15.pdf |
| Luật 91 áp dụng với cá nhân Việt Nam (Điều 1 khoản 2 điểm a) | Đã xác minh | như trên |
| Định nghĩa dữ liệu cá nhân, cơ bản, nhạy cảm, chủ thể, khử nhận dạng (Điều 2 khoản 1, 2, 3, 5, 11) | Đã xác minh | như trên |
| "Dữ liệu cá nhân sau khi khử nhận dạng không còn là dữ liệu cá nhân" (Điều 2 khoản 1) | Đã xác minh | như trên |
| Dữ liệu đã mã hóa vẫn là dữ liệu cá nhân (Điều 12 khoản 1) | Đã xác minh | như trên |
| Nghĩa vụ khi khử nhận dạng, cấm tái nhận dạng (Điều 14 khoản 6) | Đã xác minh | như trên |
| Luật 91 không có điều khoản miễn trừ riêng cho nghiên cứu khoa học hoặc thống kê | Đã xác minh (tìm kiếm toàn văn) | như trên |
| Các trường hợp không cần đồng ý (Điều 19 khoản 1) | Đã xác minh | như trên |
| Điều kiện công khai dữ liệu cá nhân (Điều 16) | Đã xác minh | như trên |
| Mức phạt tối đa 3 tỷ, 5% doanh thu, 10 lần khoản thu; cá nhân bằng 1/2 (Điều 8) | Đã xác minh | như trên |
| Nghị định 330/2026/NĐ-CP xử phạt, ban hành và hiệu lực 19/8/2026 | Đã xác minh (metadata) | chinhphu.vn docid=219266 |
| Khung phạt cụ thể của Nghị định 330/2026 (số điều, mức với cá nhân) | Chưa xác minh | baochinhphu.vn (tóm tắt) |
| Nghị định 356/2025/NĐ-CP ban hành 31/12/2025, hiệu lực 01/01/2026 | Đã xác minh | congbao.chinhphu.vn/van-ban/nghi-dinh-so-356-2025-nd-cp-468371.htm |
| Nghị định 13/2023/NĐ-CP hết hiệu lực từ 01/01/2026 (Điều 42 khoản 2 NĐ 356) | Đã xác minh | Công báo số 18/2026 |
| Nghị định 356 Điều 3 khoản 7 có "số biển số xe"; Điều 4 khoản 1 điểm h vị trí qua dịch vụ định vị | Đã xác minh | như trên |
| Nghị định 356 Điều 10 khoản 1: được dùng dữ liệu cá nhân để nghiên cứu AI nhưng phải tuân thủ | Đã xác minh | như trên |
| Nghị định 356 Điều 11 khoản 2 điểm b: tách "khử nhận dạng" với "giá trị băm" | Đã xác minh (văn bản); cách hiểu là phân tích | như trên |
| Quy chuẩn kỹ thuật khử nhận dạng đã được ban hành | Chưa xác minh (chưa tìm thấy) | n/a |
| Luật 60/2024/QH15 thông qua 30/11/2024, hiệu lực 01/7/2025 (Điều 45) | Đã xác minh | datafiles.chinhphu.vn/cpp/files/vbpq/2025/01/luat60.pdf |
| Luật 60 áp dụng với cá nhân Việt Nam (Điều 2); định nghĩa dữ liệu số, dữ liệu mở, chủ thể dữ liệu (Điều 3) | Đã xác minh | như trên |
| Tự do chuyển dữ liệu từ nước ngoài về và xử lý dữ liệu nước ngoài tại Việt Nam (Điều 23 khoản 1) | Đã xác minh | như trên |
| Chất lượng dữ liệu (Điều 12), quản trị (Điều 15), rủi ro (Điều 25) | Đã xác minh | như trên |
| Luật 60 được sửa bởi Luật An ninh mạng 116/2025/QH15 (VBHN 42/VBHN-VPQH) | Xác minh một phần | luatvietnam.vn |
| Nghị định 165/2025/NĐ-CP hướng dẫn Luật Dữ liệu (30/6/2025; hiệu lực 01/7/2025) | Đã xác minh (metadata) | chinhphu.vn docid=214331 |
| Quyết định 20/2025/QĐ-TTg, danh mục dữ liệu cốt lõi, quan trọng (ngày ký) | Xác minh một phần | baochinhphu.vn |
| Luật Trí tuệ nhân tạo 134/2025/QH15: thông qua 10/12/2025, hiệu lực 01/3/2026 | Đã xác minh | congbao.chinhphu.vn/van-ban/luat-so-134-2025-qh15-468694.htm |
| Luật AI Điều 3 khoản 5 (loại trừ mục đích cá nhân, phi thương mại), Điều 6 khoản 3 (liêm chính khoa học), Điều 11, Điều 26 | Xác minh một phần (bản LuatVietnam và bản dịch; PDF Công báo dạng scan) | static3.luatvietnam.vn/...luat-134-2025-qh15...docx |
| Nghị định 142/2026/NĐ-CP hướng dẫn Luật AI (30/4/2026; hiệu lực 01/5/2026) | Đã xác minh (metadata) | congbao.chinhphu.vn/van-ban/nghi-dinh-so-142-2026-nd-cp-469480.htm |
| Thông tư 05/2026/TT-BKHCN Khung đạo đức AI, hiệu lực 10/3/2026; khuyến khích với tổ chức, cá nhân ngoài khu vực công | Đã xác minh (bản sao y của UBND tỉnh) | storage-vnportal.vnpt.vn/gov-tnn/... |
| Quyết định 1290/QĐ-BKHCN ngày 11/6/2024, 9 nguyên tắc AI có trách nhiệm, tự nguyện | Xác minh một phần | nhandan.vn; Baker McKenzie |
| Quyết định 1290 còn hiệu lực hay đã bị thay thế | Chưa xác minh | n/a |
| MMSI của tàu doanh nghiệp thông thường không phải dữ liệu cá nhân theo Luật 91 | Phân tích (dựa trên Điều 2 khoản 1 Luật 91, Điều 3 khoản 12 Luật 60) | không có hướng dẫn chính thức của Việt Nam |
| Định danh tàu là dữ liệu cá nhân khi chủ hoặc người vận hành là thể nhân (thông lệ EU) | Đã xác minh (thông lệ quốc tế) | CESNI RIS-GDPR Guidelines 2025 |
| Băm không khóa là bút danh hóa, có rủi ro dò ngược khi không gian đầu vào nhỏ | Đã xác minh (thông lệ quốc tế) | AEPD-EDPS 2019; GDPR Recital 26; WP29 WP216 (qua tóm tắt) |
| SHA-256(MMSI) 8 hex không salt có thể dò ngược bằng vét cạn hoặc tra danh sách MMSI công khai | Phân tích kỹ thuật | tính toán: 10⁹ MMSI so với 2³² giá trị băm |
| AIS MarineCadastre: "generally considered public domain"; được phát hành sản phẩm phái sinh; đề nghị trích nguồn; chỉ dùng cho quy hoạch biển và ven biển | Đã xác minh | coast.noaa.gov/data/marinecadastre/ais/faq.pdf; fisheries.noaa.gov/inport/item/77594 |
| Nguyên văn trang disclaimer của MarineCadastre | Chưa xác minh (trang hiển thị bằng JS) | hub.marinecadastre.gov/pages/disclaimer |
| RTMA: dùng tự do; NOAA đề nghị ghi công; không ngụ ý dữ liệu đã sửa là dữ liệu gốc | Đã xác minh | registry.opendata.aws/noaa-rtma/ ; weather.gov/disclaimer |
| Thông tư 49/2026/TT-BGDĐT (30/6/2026; hiệu lực 15/8/2026) yêu cầu người học công bố việc dùng AI (Điều 10 khoản 3 điểm b; Điều 21 khoản 2) | Xác minh một phần | luatvietnam.vn; mst.gov.vn |
| ĐHQG-HCM có văn bản riêng về sử dụng AI tạo sinh | Chưa xác minh (không tìm thấy) | n/a |
| UIT có Quyết định 851/QĐ-ĐHCNTT (14/8/2024) về liêm chính học thuật, hiệu lực 01/9/2024 | Đã xác minh | khcn.uit.edu.vn/.../851-qd-dhcntt-14-08-2024-scan.pdf |
| UIT có quy định hoặc quy tắc riêng về sử dụng AI | Chưa xác minh (không tìm thấy) | n/a |
