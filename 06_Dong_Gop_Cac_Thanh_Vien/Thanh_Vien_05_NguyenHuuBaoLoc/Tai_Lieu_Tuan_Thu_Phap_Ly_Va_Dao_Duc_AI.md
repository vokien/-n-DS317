# Tài liệu tuân thủ pháp lý và đạo đức AI

**Đề tài:** Dự báo thời điểm cập cảng của tàu biển thay thế ETA tự khai báo (NOAA AIS 2025)
**Nhóm:** Nhóm 03, lớp DS317.R11 - Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
**Người soạn:** Nguyễn Hữu Bảo Lộc (24520983) | **Ngày lập:** 30/11/2026 | **Phiên bản:** 1.0 (bản thảo chờ nhóm trưởng duyệt)

> Tài liệu này là tự đánh giá của nhóm sinh viên dựa trên văn bản pháp luật đã công bố, **không phải ý kiến tư vấn pháp lý**. Căn cứ và đường dẫn nguồn của từng khẳng định nằm trong `nghien_cuu_phap_ly_nguon.md`. Các nội dung chưa đối chiếu được với bản gốc được ghi rõ "chưa xác minh".

## 1. Mục đích và phạm vi

Tài liệu trả lời ba câu hỏi:
1. Việc thu thập, xử lý và công bố dữ liệu trong đề tài có phù hợp pháp luật Việt Nam về dữ liệu và dữ liệu cá nhân không?
2. Nhóm có tuân thủ điều kiện sử dụng của bên cung cấp dữ liệu (Hoa Kỳ) không?
3. Mô hình và ứng dụng demo của đề tài đáp ứng các nguyên tắc đạo đức AI ở mức nào?

Phạm vi bao gồm toàn bộ sản phẩm của đề tài: dữ liệu và mã nguồn trên Kaggle, kho GitHub của nhóm, ứng dụng web demo Streamlit, báo cáo và slide.

## 2. Mô tả hoạt động xử lý dữ liệu của đề tài

**Bảng 1.** Các nguồn dữ liệu và hoạt động xử lý.

| Nguồn | Nội dung | Hoạt động của nhóm | Nơi lưu / công bố |
|---|---|---|---|
| NOAA MarineCadastre AIS 2025 [noaa2025ais] | Bản tin AIS của tàu hàng (mã 70-79) và tàu dầu (80-89) trong vùng biển Hoa Kỳ: MMSI, thời gian, vị trí, tốc độ, hướng, kích thước, mớn nước, trạng thái hành trình | Tải về, làm sạch, điền khuyết, tạo nhãn ATA và đặc trưng, huấn luyện mô hình | Kaggle (dataset của nhóm), máy cá nhân |
| NOAA RTMA 2025 [noaa2026rtma] | Phân tích khí tượng bề mặt dạng lưới (gió, áp suất, tầm nhìn…) | Ghép theo thời gian và vị trí tàu (Module M4) | Kaggle |
| Dữ liệu mẫu demo | 3,000 dòng trích từ dữ liệu đã xử lý (`04_Data/demo_sample_3000.*`) | Hiển thị trên web demo | Hồ sơ nộp, GitHub |
| Sản phẩm phái sinh | Mô hình đã huấn luyện, bảng kết quả, biểu đồ | Công bố trong báo cáo, slide, GitHub | GitHub, hồ sơ nộp |

Dữ liệu **không** chứa họ tên, số giấy tờ hay thông tin liên lạc của thuyền viên hoặc chủ tàu. Định danh duy nhất là **MMSI**, mã nhận dạng 9 chữ số của đài tàu. Mã này còn xuất hiện **lồng trong `trip_id`** (ví dụ `316009090_20250101_01`).

## 3. Khung pháp lý áp dụng

**Bảng 2.** Văn bản áp dụng (tình trạng hiệu lực tại ngày 30/11/2026).

| Văn bản | Hiệu lực | Liên quan đến đề tài |
|---|---|---|
| Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (thông qua 26/6/2025) | 01/01/2026 | Định nghĩa dữ liệu cá nhân, khử nhận dạng, điều kiện công khai dữ liệu |
| Nghị định 356/2025/NĐ-CP hướng dẫn Luật 91 | 01/01/2026 | Danh mục dữ liệu cá nhân cơ bản/nhạy cảm; dùng dữ liệu cá nhân để nghiên cứu AI |
| Nghị định 13/2023/NĐ-CP | **Hết hiệu lực từ 01/01/2026** | Không còn được trích làm căn cứ |
| Nghị định 330/2026/NĐ-CP xử phạt về an ninh mạng và dữ liệu cá nhân | 19/8/2026 | Chế tài (khung phạt cụ thể: chưa xác minh trên bản gốc) |
| Luật Dữ liệu số 60/2024/QH15 (thông qua 30/11/2024) | 01/7/2025 | Dữ liệu số, dữ liệu mở, chất lượng và quản trị dữ liệu, dữ liệu từ nước ngoài |
| Nghị định 165/2025/NĐ-CP hướng dẫn Luật Dữ liệu | 01/7/2025 | Tiêu chí dữ liệu cốt lõi, quan trọng |
| Luật Trí tuệ nhân tạo số 134/2025/QH15 (thông qua 10/12/2025) | 01/3/2026 | Nguyên tắc AI; liêm chính khi dùng AI trong nghiên cứu; minh bạch |
| Thông tư 05/2026/TT-BKHCN ban hành Khung đạo đức AI quốc gia | 10/3/2026 | Khuyến khích áp dụng với tổ chức, cá nhân ngoài khu vực công |
| Thông tư 49/2026/TT-BGDĐT về ứng dụng công nghệ trong giáo dục đại học | 15/8/2026 | Người học phải công bố việc sử dụng AI và chịu trách nhiệm về sản phẩm |
| Quyết định 851/QĐ-ĐHCNTT ngày 14/8/2024 của UIT về liêm chính học thuật | 01/9/2024 | Đạo văn, gian lận; áp dụng cho người học của Trường |

Phía Hoa Kỳ áp dụng điều kiện sử dụng của NOAA cho dữ liệu AIS MarineCadastre và RTMA (mục 6).

## 4. Đánh giá theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15

**4.1. Luật có áp dụng với nhóm không?** Có. Luật áp dụng với "cơ quan, tổ chức, cá nhân Việt Nam" (Điều 1 khoản 2 điểm a), không phụ thuộc dữ liệu có nguồn trong hay ngoài nước. Luật không có điều khoản miễn trừ riêng cho nghiên cứu khoa học hay thống kê. Nghị định 356/2025 (Điều 10 khoản 1) cho phép dùng dữ liệu cá nhân để nghiên cứu, phát triển hệ thống AI, nhưng phải tuân thủ quy định bảo vệ dữ liệu cá nhân.

**4.2. MMSI có phải dữ liệu cá nhân không?** Theo Điều 2 khoản 1, dữ liệu cá nhân là thông tin "xác định hoặc giúp xác định một con người cụ thể". Đánh giá của nhóm (là **phân tích**, Việt Nam chưa có hướng dẫn chính thức về MMSI):
- Đề tài chỉ dùng tàu hàng và tàu dầu, đa số do doanh nghiệp sở hữu và khai thác. MMSI của các tàu này định danh một đài tàu, tức một pháp nhân, nên **thông thường không phải dữ liệu cá nhân** theo Luật 91. Theo Luật 60, đây vẫn là "dữ liệu" có chủ thể là tổ chức (Điều 3 khoản 12).
- Rủi ro còn lại là MMSI có thể được ghép với cơ sở dữ liệu hàng hải khác để tra ra chủ sở hữu hoặc người vận hành. Thông lệ châu Âu coi định danh tàu là dữ liệu cá nhân khi chủ tàu hoặc người vận hành là thể nhân. Ngoài ra, vị trí kết hợp định danh có thể chạm tới nhóm "vị trí của cá nhân" (dữ liệu nhạy cảm, Nghị định 356 Điều 4 khoản 1 điểm h) nếu lần ra được một người cụ thể.
- **Kết luận:** rủi ro thấp nhưng không bằng 0. Nhóm áp dụng biện pháp giảm thiểu như thể MMSI có thể là dữ liệu cá nhân.

**4.3. Băm MMSI có phải "khử nhận dạng" hay "ẩn danh hóa" không?** **Không.**
- Luật 91 yêu cầu dữ liệu sau khử nhận dạng "không thể xác định hoặc không thể giúp xác định" một con người cụ thể (Điều 2 khoản 11). Dữ liệu đã mã hóa vẫn là dữ liệu cá nhân (Điều 12 khoản 1). Nghị định 356 (Điều 11 khoản 2 điểm b) cũng tách "giá trị băm" khỏi "dữ liệu đã được khử nhận dạng".
- Ứng dụng demo hiện tạo `Vessel_Hash_ID = "VSL-" + 8 ký tự đầu của SHA-256(MMSI)`, không khóa, không salt. MMSI chỉ có tối đa 10⁹ giá trị, nên chỉ cần băm toàn bộ không gian này, hoặc đơn giản hơn là băm danh sách MMSI có sẵn trong chính dữ liệu công khai MarineCadastre, là dò ngược được. Đây là **bút danh hóa yếu**, đúng như thông lệ quốc tế xếp hàm băm không khóa vào nhóm bút danh hóa.
- Vì vậy tài liệu của nhóm **không được mô tả** cơ chế này là "ẩn danh hóa một chiều" hay "khử nhận dạng".

**4.4. Công khai dữ liệu (Điều 16).** Nếu một trường là dữ liệu cá nhân thì việc đăng lại công khai phải có căn cứ theo Điều 16 khoản 2, và phạm vi phải phù hợp mục đích (khoản 1). Mục đích demo chỉ cần phân biệt các tàu, **không cần MMSI thật**. Vì vậy cách an toàn nhất là không đưa MMSI gốc vào bất kỳ sản phẩm công khai nào.

**4.5. Chuyển dữ liệu xuyên biên giới.** Dữ liệu AIS được thu tại Hoa Kỳ, không phải "dữ liệu cá nhân được thu thập tại Việt Nam". Việc đưa mã nguồn và dữ liệu lên Kaggle, GitHub, Streamlit Cloud vì vậy không thuộc trường hợp phải lập hồ sơ đánh giá tác động chuyển dữ liệu ra nước ngoài theo Điều 20 (phân tích của nhóm).

## 5. Đánh giá theo Luật Dữ liệu 60/2024/QH15

- **Phạm vi:** Luật áp dụng với cá nhân Việt Nam (Điều 2). Điều 23 khoản 1 cho phép "tự do chuyển dữ liệu từ nước ngoài về Việt Nam, xử lý dữ liệu của nước ngoài tại Việt Nam". Dữ liệu AIS và RTMA của Hoa Kỳ là dữ liệu công khai, đúng tinh thần "dữ liệu mở" (Điều 3 khoản 4) và "nguồn dữ liệu được phép truy cập, sử dụng" (Điều 19 khoản 2). Dữ liệu vùng biển Hoa Kỳ khó có khả năng thuộc danh mục dữ liệu cốt lõi, quan trọng của Việt Nam.
- **Chất lượng dữ liệu (Điều 12 khoản 1):** Luật định nghĩa bảo đảm chất lượng là bảo đảm tính "chính xác, hợp lệ, toàn vẹn, đầy đủ, cập nhật kịp thời, thống nhất". Các yêu cầu này trùng với 6 chiều chất lượng DAMA mà nhóm đã kiểm toán (Chương 3) [dama2017dmbok], [iso2022data]:

| Điều 12 Luật 60 | Chiều DAMA trong đề tài | Bằng chứng |
|---|---|---|
| Chính xác | Accuracy | Kiểm tra miền giá trị vị trí, tốc độ, mớn nước; bảng mã lỗi AIS |
| Hợp lệ | Validity | Lọc giá trị ngoài miền (M1) |
| Toàn vẹn, thống nhất | Consistency | Kiểm tra nhất quán thuộc tính tàu theo MMSI, tốc độ suy ra |
| Đầy đủ | Completeness | Đo tỉ lệ khuyết; điền khuyết 3 cấp (M2), có cờ `imputation_flag` |
| Cập nhật kịp thời | Timeliness | Giám sát trôi phân phối qua 4 quý (PSI) |
| (bổ sung) | Uniqueness | Khử trùng lặp bản tin |

- **Quản trị và rủi ro:** Với chủ thể ngoài khu vực nhà nước, Luật cho phép quản trị dữ liệu "căn cứ vào điều kiện thực tế" (Điều 15 khoản 4) và tự đánh giá rủi ro (Điều 25 khoản 3). Rủi ro nhóm nhận diện được là rủi ro quyền riêng tư liên quan MMSI (mục 4) và rủi ro rò rỉ thông tin tương lai vào mô hình. Rủi ro thứ hai đã được kiểm soát bằng chia dữ liệu theo thời gian và tách tập đánh giá.

## 6. Điều kiện sử dụng dữ liệu của Hoa Kỳ

| Dữ liệu | Điều kiện chính (nguồn chính thức của NOAA) | Việc nhóm cần làm |
|---|---|---|
| AIS MarineCadastre | FAQ của NOAA: dữ liệu lịch sử "generally considered public domain"; được phép công bố sản phẩm phái sinh, đề nghị trích nguồn; dữ liệu dành cho "coastal and ocean planning purposes"; không thu phí và không phân phối lại thông tin AIS ngoài mục đích công bố (theo USCG). Metadata InPort: Access Constraints "None". | Ghi nguồn đầy đủ; không bán, không thu phí; chỉ phát hành dữ liệu đã xử lý hoặc mẫu nhỏ phục vụ học thuật; ghi rõ "không dùng cho hàng hải" |
| RTMA | Trang NOAA Open Data trên AWS: dữ liệu "open to the public and can be used as desired"; NOAA đề nghị ghi công; không ngụ ý NOAA bảo trợ; dữ liệu đã chỉnh sửa không được trình bày là dữ liệu gốc của NOAA. | Ghi công; nói rõ dữ liệu đã được nội suy, ghép theo vị trí tàu |

Nguyên văn trang miễn trừ trách nhiệm của MarineCadastre chưa đọc được (trang hiển thị bằng JavaScript), nhóm cần mở trực tiếp để đối chiếu.

**Mẫu ghi nguồn đề xuất** (đặt trong README, chân trang demo và mục tài liệu tham khảo):
> Dữ liệu AIS: NOAA Office for Coastal Management và Bureau of Ocean Energy Management, *AIS Vessel Traffic Data 2025*, MarineCadastre.gov. Dữ liệu thời tiết: NOAA NCEP, *Real-Time Mesoscale Analysis (RTMA)*, NOAA Open Data Dissemination. Dữ liệu đã được nhóm xử lý; NOAA không bảo trợ và không chịu trách nhiệm về sản phẩm này. **Không sử dụng cho mục đích hàng hải.**

## 7. Đạo đức AI của mô hình và ứng dụng demo

Ứng dụng của đề tài là sản phẩm học tập phi thương mại. Theo Luật AI, việc sử dụng hệ thống AI "cho mục đích cá nhân, phi thương mại" không thuộc khái niệm "bên triển khai" (Điều 3 khoản 5). Khung đạo đức AI quốc gia (Thông tư 05/2026/TT-BKHCN) chỉ khuyến khích, không bắt buộc với nhóm. Dù vậy, nhóm tự đối chiếu với các nguyên tắc của Luật AI (Điều 4) và Khung đạo đức:

| Nguyên tắc | Cách đề tài đáp ứng | Còn thiếu |
|---|---|---|
| Con người làm trung tâm; AI không thay thế trách nhiệm con người (Luật AI Điều 4 khoản 1, 2) | Demo chỉ đưa ra *gợi ý* thời điểm đến kèm khoảng tin cậy; quyết định điều độ thuộc về người vận hành cảng | Ghi rõ câu này trên giao diện demo |
| Minh bạch về năng lực và giới hạn (Thông tư 05/2026, Điều 3 khoản 2 điểm c) | Báo cáo đầy đủ sai số theo tầng: MAE khoảng 21.6-24.9 h ở tầng ≤ 168 h, nhưng khoảng 113 h trên toàn tập do đuôi dài; khoảng 90% chỉ đạt độ bao phủ thực tế khoảng 86-87% | Hiển thị cảnh báo giới hạn trên demo, đặc biệt với dự báo > 168 h |
| Công bằng, giảm thiên lệch dữ liệu (Thông tư 05/2026, Điều 3 khoản 2 điểm b) | Báo cáo kết quả theo tầng chân trời và theo nhóm tàu (Tanker / không Tanker ở M7); chia dữ liệu theo thời gian | Dữ liệu chỉ gồm vùng biển Hoa Kỳ, tàu hàng và tàu dầu; không suy rộng cho cảng Việt Nam khi chưa kiểm chứng |
| Trách nhiệm giải trình, có bằng chứng thiết kế và kiểm thử (Thông tư 05/2026, Điều 3 khoản 2 điểm d) | Mã nguồn, cấu hình, kết quả từng fold, nhật ký thực nghiệm công khai trong repo; Q4 dùng làm tập kiểm thử độc lập | Hoàn thiện `Nhat_Ky_Thuc_Nghiem_Experiment_Log.md` |
| Quyền riêng tư (Luật AI Điều 4 khoản 1) | Không dùng dữ liệu thuyền viên; bút danh hóa MMSI trên demo | Thay cơ chế băm và gỡ MMSI khỏi dữ liệu công bố (mục 8) |
| An toàn | Mô hình không điều khiển phương tiện; chỉ phục vụ lập kế hoạch | Ghi "không dùng cho hàng hải" theo khuyến nghị của NOAA |

## 8. Hiện trạng chưa phù hợp và việc cần làm

**Bảng 3.** Các điểm cần sửa trước khi nộp hoặc công khai repo.

| # | Hiện trạng | Vì sao cần sửa | Đề xuất | Người phụ trách gợi ý |
|---|---|---|---|---|
| 1 | README `08_QuanLyNhom` và Kế hoạch ghi MMSI "được ẩn danh hóa một chiều" theo Luật 91 | Băm không khóa chỉ là bút danh hóa (mục 4.3); mô tả hiện tại không chính xác | Đổi thành "bút danh hóa"; trích đúng căn cứ | Bảo Lộc (soạn), Kiên (duyệt) |
| 2 | `anonymize_mmsi()` dùng SHA-256 không khóa, cắt 8 ký tự | Dò ngược được | Thay bằng HMAC-SHA256 với khóa bí mật **không** đưa lên repo (đọc từ biến môi trường), hoặc bảng ánh xạ sang mã ngẫu nhiên lưu riêng | Đỗ Văn Lộc |
| 3 | `04_Data/demo_sample_3000.csv` và `.parquet` còn cột `mmsi` gốc (485 tàu), `trip_id` chứa MMSI | Mâu thuẫn với tuyên bố bảo vệ dữ liệu; vượt nhu cầu của mục đích demo (Luật 91 Điều 16 khoản 1) | Thay `mmsi` bằng mã bút danh; tạo lại `trip_id` từ mã bút danh; kiểm tra lại lịch sử Git nếu repo sẽ công khai | Đỗ Văn Lộc, Quách Tuấn Kiệt |
| 4 | Một số tài liệu có thể còn dẫn Nghị định 13/2023 | Nghị định đã hết hiệu lực từ 01/01/2026 | Thay bằng Nghị định 356/2025/NĐ-CP | Bảo Lộc |
| 5 | Demo và README chưa có ghi nguồn NOAA, chưa có cảnh báo "không dùng cho hàng hải" | Điều kiện của NOAA (mục 6) | Thêm mẫu ghi nguồn ở mục 6 | Đỗ Văn Lộc |
| 6 | README `08_QuanLyNhom` ghi nhóm dùng "trợ lý AI mã nguồn mở" cho "tối ưu cú pháp và kiểm tra chính tả" | Phải khớp với khai báo thực tế của từng thành viên (Thông tư 49/2026, Điều 10 khoản 3 điểm b) | Viết lại theo `Ban_Khai_Bao_Su_Dung_AI` sau khi 7 thành viên khai | Cả nhóm |
| 7 | Chưa xác định UIT có quy định riêng về dùng AI hay không | Thông tư 49/2026 yêu cầu cơ sở giáo dục ban hành quy định nội bộ | Hỏi giảng viên DS317 hoặc Phòng Đào tạo; áp dụng quy định nếu có | Kiên (liên hệ) |

## 9. Kết luận

Dữ liệu của đề tài là dữ liệu công khai của Chính phủ Hoa Kỳ về tàu thương mại, không chứa thông tin nhân thân. Việc khai thác cho mục đích học tập phù hợp với Luật Dữ liệu 60/2024/QH15 (Điều 23) và điều kiện sử dụng của NOAA, với điều kiện ghi nguồn đầy đủ và không thương mại hóa.

Theo Luật 91/2025/QH15, rủi ro dữ liệu cá nhân của đề tài thấp, nhưng tồn tại ở MMSI. Cơ chế băm hiện tại **chưa đạt** chuẩn khử nhận dạng và không được gọi là "ẩn danh hóa". Ba việc ở Bảng 3 (#2, #3, #5) cần hoàn thành trước khi công khai repo hay nộp hồ sơ.

Về đạo đức AI, đề tài đáp ứng tốt yêu cầu minh bạch và trách nhiệm giải trình nhờ báo cáo sai số theo tầng và công bố mã nguồn. Việc sử dụng công cụ AI trong quá trình làm đồ án được khai báo riêng tại `Ban_Khai_Bao_Su_Dung_AI`.
