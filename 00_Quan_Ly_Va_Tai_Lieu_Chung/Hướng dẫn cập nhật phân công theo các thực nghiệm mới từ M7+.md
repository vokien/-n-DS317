# HƯỚNG DẪN CẬP NHẬT PHÂN CÔNG THEO CÁC THỰC NGHIỆM MỚI TỪ M7+

- **Tài liệu gốc đối chiếu:** [Phân công hoàn thiện BTVN và Đồ án cuối kỳ.md](Ph%C3%A2n%20c%C3%B4ng%20ho%C3%A0n%20thi%E1%BB%87n%20BTVN%20v%C3%A0%20%C4%90%E1%BB%93%20%C3%A1n%20cu%E1%BB%91i%20k%E1%BB%B3.md)
- **Nguồn số liệu thực nghiệm đối chiếu:** [Nhật ký toàn bộ thực nghiệm dự báo ETA.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Nh%E1%BA%ADt%20k%C3%BD%20to%C3%A0n%20b%E1%BB%99%20th%E1%BB%B1c%20nghi%E1%BB%87m%20d%E1%BB%B1%20b%C3%A1o%20ETA.md), [tong_hop_mae_full.md (Đợt 24)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md), [tong_hop_mae_exp25.md (Đợt 25)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md)
- **Nguyên tắc trình bày theo hướng dẫn của giảng viên:** Do chuỗi thực nghiệm mở rộng tính từ mốc `M7+` đến `Đợt 25` có số lượng rất lớn, **phần nội dung chính của Báo cáo (`30-50` trang, Chương 1-7) chỉ trình bày các thực nghiệm chính phục vụ trả lời mục tiêu đề tài và lựa chọn mô hình triển khai; toàn bộ các thực nghiệm thăm dò, ablation phụ, nhánh thất bại hoặc trung gian còn lại đưa vào Phụ lục báo cáo (Phần cuối)**.

---

## 1. Phân loại các thực nghiệm từ mốc M7+ đến Đợt 25: Báo cáo chính vs Phụ lục

| Mốc / Đợt | Nội dung thực nghiệm | Kết quả chính (từ nguồn đã kiểm chứng) | Vị trí đưa vào | Lý do phân loại |
| :--- | :--- | :--- | :--- | :--- |
| **`M7+` (`M7_Plus_Conformal_3Seeds`)** | `7` biến thể Conformal (`E0..E5`) trên `7` mô hình Baseline, `3` seeds | XGBoost `<=168h`: `E3 CQR Mondrian` (`PICP 95,33%`, `MPIW 321,90h`), `E4 Asym Norm (0,030/0,070)` (`PICP 94,02%`, `MPIW 308,35h`, giảm Winkler `64,72%` so với `E0`) | **Báo cáo chính (Ch.4, Ch.5, Ch.6, Slide)** + bảng đầy đủ ở Phụ lục / `06_Results/` | Trụ cột hiệu chuẩn khoảng bất định & quy đổi ROI `Exp_Berth_Cost_USD` |
| **Đợt 24 (`24_C3_Baseline7_Upgrades`) + TPE Đợt 22-23** | C3 mặc định (`macro_hours`, `two/three_checkpoint`, `disagreement_grouped_mix`) + `Optuna TPE 30/30` cho cả `7` mô hình Baseline (`81/81` NB) | 1-checkpoint dẫn đầu: `xgb_tpe_macro_hours` (`20,022 / 19,382 / 19,989h`). Trộn đa checkpoint dẫn đầu: `cat_tpe_disagreement_grouped_mix` (`19,840 / 18,671 / 19,690h`), `xgb_tpe_two_checkpoint` (`20,100 / - / 19,646h`) | **Báo cáo chính (Ch.4, Ch.5, Ch.6, Ch.7, Slide, Demo App)** | Xác lập trực tiếp cấu hình mô hình & pipeline tốt nhất trên toàn bộ `7` Baseline |
| **Đợt 15-16 (`15_SOTA_Expanding`, `16_C3_Paper_Models`)** | Tái lập mô hình bài báo trên 20 đặc trưng nền & trên pipeline C3 (3 folds) | Cung cấp bảng đối chiếu `7` Baseline C3 với các mô hình SOTA tái lập | **Tóm lược đối chiếu ở Ch.5**; bảng đầy đủ chuyển **Phụ lục** | Phục vụ so sánh SOTA trong Ch.5 mà không làm loãng mạch C3 |
| **Đợt 25 (`25_C3_Exp10_12_13_6Models`)** | Mở rộng `9` biến thể (`10`, `12`, `13`) cho `6` mô hình còn lại (`87/87` NB, `594` dòng Eval) | `pooled_hours` tiệm cận `macro_hours`; `hist3h` cải thiện nhẹ `mae_log` GBDT (`LightGBM` `21,649 / 20,498 / 20,771h`, `CatBoost` `21,663 / 20,137 / 20,749h`); `physical` (`25,108-30,286h`) & `ordinal` (`20,655-24,747h`) đều kém đi | **1 đoạn tóm lược trong Ch.5** + **Phụ lục** (bảng chi tiết 3 fold x 7 mô hình + fallback/CDF/Brier) | Khẳng định tính nhất quán kết luận trên cả `7` mô hình; số liệu quá dày cho phần chính |
| **Đợt 07 (`07_Tai_Lap_Bai_Bao_Nen_Tang_Optuna_Q1`)** | Optuna 25 trial trên Q1 (seed `42`, `70/15/15`) cho 9 mô hình bài báo | Chọn lọc trên `Val_Optuna` Q1 để cấp siêu tham số đầu vào cho Đợt 15-16 | **Phụ lục báo cáo** | Chạy thăm dò Q1 trước khi chạy `Engine v2.1` 3 folds |
| **Đợt 08 (`08_Ensemble_C3`)** | Ensemble trọng số sẵn có (`CatBoost`, `LightGBM`, `XGBoost`, `Mean_3`, `Median_3`) trên Fold 3 seed `42` | Phạm vi `1` fold x `1` seed để kiểm tra ý tưởng ensemble ban đầu | **Phụ lục báo cáo** | Thử nghiệm thăm dò cục bộ, chưa đủ 3 folds x 3 seeds |
| **Đợt 09 (`09_C3_XGBoost_Experiments`)** | Hiệu chỉnh trung vị `Val_Cal`, M3 ablation trên C3 (`G1`, `G1+G4`, `without-g2`), `quantile` objective (XGBoost) | Định lượng giá trị từng nhóm M3 trên nền C3 và loại nhánh quantile | **Phụ lục báo cáo** (có thể trích 1-2 câu kết luận ở Ch.5) | Ablation nội bộ riêng XGBoost trên C3 |
| **Đợt 10 (`10_C3_Parallel`)** | Ablation `M8` (`off`, `c10`, `full`) và mốc dừng `pooled_hours` trên `XGBoost` | Mở đường cho việc giữ `macro_hours` và đơn giản hóa `M8` | **Phụ lục báo cáo** (gộp cùng phần `10` của Đợt 25) | Đã có bản tổng hợp chung `7` mô hình ở Đợt 25 |
| **Đợt 11 (`11_C3_Structural`)** | Đặc trưng tiếp cận bến 5 bản tin & `soft-gate 24h` (`XGBoost`, `CatBoost`) | Làm cơ sở thiết kế các biến thể cửa sổ thời gian Đợt 12-13 | **Phụ lục báo cáo** | Nhánh cấu trúc trung gian |
| **Đợt 12-13 (`12_C3_ETA`, `13_C3_History`)** | Phần dư vật lý (`physical`), lịch sử AIS `60m`, `3h/6h/12h` và `ordinal` (`XGBoost`) | `physical` và `ordinal` tăng MAE; `hist3h`/`hist6h` chỉ cải thiện nhỏ ở mức `mae_log` | **Phụ lục báo cáo** (gộp cùng Đợt 25) | Phần dư & phân tầng không thắng baseline, cửa sổ chỉ là kết quả phụ |
| **Đợt 14 & 17 (`14_C3_Four_Horizons`, `17_C3_ETA_Refinement`)** | GPS 60p, trộn checkpoint, chờ gần bến, `short_hours` và `Random Forest` 350 cây (`XGBoost`) | Xác nhận cơ chế `two/three_checkpoint`; chờ gần bến thay đổi nhỏ | **Phụ lục báo cáo** | Bước đệm kỹ thuật trước khi tổng quát hóa sang Đợt 18 & Đợt 24 |
| **Đợt 18 (`18_C3_Pipeline_Upgrade`)** | Trọng số nghịch căn theo ETA, độ tin cậy AIS, trộn bất đồng checkpoint (`XGBoost`) | Trọng số ETA tăng MAE gộp; `disagreement_grouped_mix` đạt `19,903 / 18,856 / 19,715h` | **Nhắc cơ chế ở Ch.4/Ch.5** (cơ sở cho Đợt 24); bảng chi tiết Đợt 18 ở **Phụ lục** | Bản `XGBoost` mặc định đã được thay bằng bản `7` mô hình + TPE ở Đợt 24 |
| **Đợt 19 (`19_C3_Linear_Ensemble`)** | OLS trên `Val_Cal` và 25 tổ hợp trung bình đều 5 nguồn (`Eval`) | OLS tự do bị bùng nổ sai số (`113,947h`, `151,047h`, `129,967h`); trung bình đều giảm nhẹ (`19,930 / 19,042 / 19,661h`) | **Phụ lục báo cáo** (nhắc 1 câu cảnh báo về OLS bình phương ở Ch.5) | Bài học định lượng vì sao không dùng OLS tự do trên đuôi `>168h` |
| **Đợt 20 (`20_C3_OLS_Fit`)** | OLS học từ dự báo trong mẫu `Fit` (`35/51` submitted, `16` suspended) | **Bị dừng (`BATCH_SUSPENDED`) và loại khỏi xếp hạng hiệu năng** do rò rỉ dữ liệu | **Phụ lục báo cáo** (mục Nhật ký thất bại / kiểm soát rò rỉ) | Không sử dụng làm kết quả đánh giá |
| **Đợt 21-23 (`21_Optuna_Transfer`, `22_TPE`, `23_TPE_Folds23`)** | `RandomSampler` 30 trial (`20,035 / 19,435 / 20,293h`), TPE Fold 1-3 cho XGBoost & `RF TPE` dừng ở `2/30` | Bước tìm kiếm trung gian trước khi chạy Eval 3-seed tại Đợt 24 | **Nhắc quy trình ở Ch.4**; log chi tiết trial & việc dừng `RF TPE` ở **Phụ lục** | Kết quả Eval cuối đã hội tụ về Đợt 24 |

---

## 2. Những phần trong `Phân công hoàn thiện BTVN và Đồ án cuối kỳ.md` cần cập nhật

### 2.1. Phần KHÔNG cần thay đổi (giữ nguyên hiện trạng)

- **Mục 2.1 (Ma trận rà soát & đồng bộ ngược BTVN `BT1-BT5` & Lab 3):** Giữ nguyên phạm vi đồng bộ `Engine v2.1 (3 Seeds)` đã chốt từ 11-13/12. Không yêu cầu đồng bộ ngược các đợt mở rộng Đợt 07-25 vào các bài tập `BT1-BT5` cũ (tránh xáo trộn hồ sơ BTVN đã chốt).
- **Nhiệm vụ dữ liệu nền & bút danh hóa của TV03 (`TV03-D1-01`, `TV03-D1-02`, `TV03-D1-03`, `TV03-D1-04`, `TV03-D1-06`):** Giữ nguyên.

### 2.2. Phần cần cập nhật ở cấp Nguyên tắc, Sơ đồ và Ma trận tổng quan

1. **Nguyên tắc điều phối #3 và #5 (dòng 15 và 19):**
   - **Nguyên tắc #3:** Bổ sung quy định phân tách rõ `30-50` trang nội dung chính (`M7+`, `Đợt 24` kết nối TPE `Đợt 22-23`, đối chứng SOTA & tóm lược `Đợt 25`) với **Phụ lục báo cáo** (nơi lưu toàn bộ bảng chi tiết `Đợt 07-23` và `Đợt 25`).
   - **Nguyên tắc #5 (Phạm vi Web Demo):** Cập nhật căn cứ lựa chọn tổ hợp **pipeline + mô hình** cho Web Demo theo kết quả mới nhất của **Đợt 24** (thay vì chỉ dừng ở mô hình trước Đợt 24):
     - Nếu triển khai **1 checkpoint duy nhất** (đơn giản, 1 file model, khớp mốc dừng trực tiếp): dùng `xgb_tpe_macro_hours` (`C3_Full_Log1p + XGBoost Optuna TPE`).
     - Nếu cho phép **trộn đa checkpoint nội bộ trên cùng 1 mô hình** (`Val_Cal` lookup): cân nhắc `cat_tpe_disagreement_grouped_mix` (tốt nhất Fold 1-2) hoặc `xgb_tpe_two_checkpoint` (tốt nhất Fold 3). Cần TV01 + TV02 chốt phương án cuối trước khi cập nhật `demo_app/`.
2. **Mục 1 (Sơ đồ phụ thuộc bàn giao, dòng 24-51):**
   - Bổ sung nhánh cập nhật dữ liệu kết quả từ **Đợt 24** (`tong_hop_mae_full.md`) và **Đợt 25** (`tong_hop_mae_exp25.md`) trước khi TV05 tổng biên tập Chương 5 + Phụ lục và trước khi TV02 chốt cấu hình Web Demo (`Mục 1`).
   - Cập nhật lưu ý các mốc ngày trong sơ đồ (hiện file gốc ghi 11/12 - 15/12/2026) tương ứng với đợt rà soát/cập nhật bổ sung thực nghiệm mới sau ngày 15/12/2026.
3. **Mục 2.2 (Ma trận hoàn thiện Báo cáo 7 Chương, dòng 75-88):**
   - **Chương 4 (Phương pháp đề xuất):** Bổ sung mô tả phương án tối ưu hóa siêu tham số `Optuna TPE` (30 trials/fold, `Val_ES macro_hours`, `Đợt 22-24`) và cơ chế trộn đa checkpoint (`two_checkpoint`, `three_checkpoint`, `disagreement_grouped_mix`).
   - **Chương 5 (Kết quả thực nghiệm và bàn luận):**
     - Chỉ rõ kết quả mới cần đưa vào **nội dung chính**: bảng/nhận xét Đợt 24 cho cả `7` mô hình Baseline (mặc định vs TPE vs trộn checkpoint), tóm lược ngắn kết quả đối chứng SOTA (`Đợt 15-16`) và tóm lược 1 đoạn phát hiện từ Đợt 25 (`pooled_hours`, `hist3h`, thất bại của `physical`/`ordinal` trên cả `7` Baseline).
     - Ghi chú đẩy toàn bộ bảng chi tiết `Đợt 07-23` và bảng `99` dòng/fold của Đợt 25 sang **Phần cuối (Phụ lục)** để không vượt trần `30-50` trang.
   - **Chương 6 (Ứng dụng và triển khai):** Đồng bộ tên tổ hợp mô hình triển khai trong `app.py` theo quyết định chốt sau Đợt 24.
   - **Chương 7 (Kết luận và hướng phát triển):** Cập nhật phần hạn chế/bài học từ các hướng không hiệu quả (`physical residual`, `ordinal soft-gate`, OLS bình phương trên `Val_Cal`) và lợi ích thực tế của `TPE + macro_hours / disagreement_grouped_mix + M7+`.
   - **Phần cuối (Phụ lục):** Bổ sung mục riêng **"Phụ lục Thực nghiệm mở rộng sau M7+ (`Đợt 07-25`)"** kèm giải thích phân loại (kể cả ghi chú loại `Đợt 20` do rò rỉ trong mẫu và dừng `RF TPE` ở `2/30`).
4. **Mục 2.3 (Ma trận 8 Thư mục Hồ sơ Nộp `DS317_R11_Nhom03_HoSoNopDoAn/`, dòng 90-104):**
   - `README.md` & `03_SourceCode/`: Cập nhật số đếm notebook thực tế (hiện ghi `"86 notebook..."` cũ - đến nay đã bổ sung thêm chuỗi `08_` đến `25_` gồm riêng Đợt 24 `81` notebook và Đợt 25 `87` notebook) và cập nhật mã nguồn/tài liệu cấu hình `demo_app/` nếu thay đổi tổ hợp mô hình sau Đợt 24.
   - `01_BaoCao/`: Cập nhật yêu cầu kiểm chuẩn **nhánh chính (`30-50` trang) chỉ chứa thực nghiệm chính**, **Phụ lục chứa các thực nghiệm `M7+` phụ (`Đợt 07-25`)**.
   - `02_Slides/`: Cập nhật phần 6 (Kết quả) ưu tiên số liệu Đợt 24 + `M7+` + 1 ghi chú ngắn về `Đợt 25` (`hist3h`, loại bỏ `physical`/`ordinal`).
   - `05_Model/`: Chạy lại `dong_bo_ho_so_nop.py` nếu chốt cập nhật model/checkpoint từ Đợt 24 (`xgb_tpe` hoặc `cat_tpe`).
   - `06_Results/`: Mở rộng phạm vi log từ mốc `"352 dòng"` (chỉ tới `M7+`) sang bao phủ hoặc liên kết đầy đủ nhật ký & CSV tổng hợp Đợt 24 (`tong_hop_mae_full.md`) và Đợt 25 (`exp25_6models_eval.csv`, `tong_hop_mae_exp25.md`).
   - `08_QuanLyNhom/`: Cập nhật `Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md` và Nhật ký thực nghiệm tổng hợp bằng `Nhật ký toàn bộ thực nghiệm dự báo ETA.md` bản mới nhất (đủ tới Mục 24 - Đợt 25).

### 2.3. Chi tiết mã đầu việc cần sửa trong Mục 3 (theo từng thành viên)

| Thành viên | Mã đầu việc hiện tại | Nội dung cần chỉnh / bổ sung trong bảng phân công |
| :--- | :--- | :--- |
| **TV02 (Đỗ Văn Lộc)** | `TV02-D1-02`, `TV02-D2-02`, `TV02-D2-04` | Cập nhật căn cứ chọn tổ hợp `pipeline + mô hình` cho `demo_app/` theo kết quả Đợt 24 (`xgb_tpe_macro_hours` hoặc `cat_tpe_disagreement_grouped_mix`); đồng bộ Chương 6 & `08_QuanLyNhom/` với nhật ký thực nghiệm tới Đợt 25. |
| **TV03 (Quách Tuấn Kiệt)** | `TV03-D2-03` | Cập nhật lại số đếm tệp/notebook trong `DS317_R11_Nhom03_HoSoNopDoAn/README.md` (không giữ số cũ `86`), đồng bộ `05_Model/` và `03_SourceCode/` nếu chốt trọng số Đợt 24. |
| **TV04 (Huỳnh Chí Kiên)** | `TV04-D1-03`, `TV04-D2-03` | Xem xét bổ sung `1` biểu đồ hoặc ghi chú trực quan về Đợt 24 (so sánh `7` Baseline trước/sau TPE & trộn checkpoint) và/hoặc Đợt 25 nếu đưa vào Ch.5; giữ các biểu đồ Đợt 07-23 còn lại ở Phụ lục. |
| **TV05 (Nguyễn Hữu Bảo Lộc)** | `TV05-D2-01`, `TV05-D2-02` | **Đầu mối biên tập quan trọng nhất:** áp dụng quy tắc giảng viên khi ghép Chương 4, 5, 7 và Phần cuối - chỉ giữ `M7+`, Đợt 24 (TPE + checkpoint mix), đối chứng ngắn SOTA + tóm lược 1 đoạn Đợt 25 trong `30-50` trang chính; tách toàn bộ `Đợt 07-23` và bảng đầy đủ Đợt 25 sang **Phụ lục báo cáo**. |
| **TV06 (Lê Sỹ Liêm)** | `TV06-D1-03`, `TV06-D2-02`, `TV06-D2-03`, `TV06-D2-04` | Bổ sung vào `Ch.4` mô tả `Optuna TPE` (Đợt 21-24) và `disagreement_grouped_mix` (Đợt 18, 24); cập nhật `Ch.5` phần kết quả chính (bảng `7` Baseline Đợt 24 + đối chứng Đợt 25) và chuyển phần bảng mở rộng còn lại sang Phụ lục; cập nhật log `06_Results/` vượt mốc `352` dòng `M7+`; cập nhật input Slide Phần 6 cho TV07. |
| **TV07 (Trần Hồng Lĩnh)** | `TV07-D2-02` | Cập nhật `Phần 6 Slide` (3-4 slides kết quả): trình bày bảng tóm tắt `7` mô hình Đợt 24 + `M7+` ROI, chỉ nêu 1 gạch đầu dòng tổng kết mở rộng Đợt 25 (`hist3h`, loại bỏ `physical`/`ordinal`), tránh nhồi bảng chi tiết lên slide. |

### 2.4. Mục 4 (Checklist Tự Rà Soát 10 Điểm, dòng 253-276)

- **Tiêu chí #1 (`Đúng nguồn chân lý số liệu`):** Mở rộng danh sách Single Source of Truth để bổ sung bảng kết quả chính thức mới nhất từ `M7+` đến Đợt 25 (không chỉ dừng ở `benchmark_5horizons_mean_std.csv`).
- **Tiêu chí #7 (`Đúng khung 7 Chương PDF`):** Thêm kiểm tra ranh giới **Nội dung chính (`30-50` trang)** vs **Phụ lục báo cáo** đối với chuỗi thực nghiệm từ `M7+` đến Đợt 25 theo đúng chỉ đạo của giảng viên.
- **Tiêu chí #8 (`Đủ bộ sản phẩm kép & tái lập`):** Cập nhật yêu cầu kiểm đếm `experiment_log.csv` / nhật ký thực nghiệm không bị giới hạn cứng ở con số `352` dòng cũ mà phản ánh đủ các đợt đã bổ sung đến Đợt 25.

---

## 3. Lưu ý đồng bộ nguồn chân lý trước khi sửa file phân công gốc

1. **Tệp `Tong_hop_hieu_nang_thuc_nghiem_tu_M7_Plus.md` mới dừng ở Đợt 18:** Khi TV05 và TV06 trích số liệu cho Đợt 19-25 (đặc biệt Đợt 24 và Đợt 25), cần lấy trực tiếp từ [Nhật ký toàn bộ thực nghiệm dự báo ETA.md](../03_Bao_Cao_Va_Ket_Qua_Thuc_Nghiem/Nh%E1%BA%ADt%20k%C3%BD%20to%C3%A0n%20b%E1%BB%99%20th%E1%BB%B1c%20nghi%E1%BB%87m%20d%E1%BB%B1%20b%C3%A1o%20ETA.md), [tong_hop_mae_full.md (Đợt 24)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/tong_hop_mae_full.md), [tong_hop_best_params.md](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/24_C3_Baseline7_Upgrades/results/stage2_tpe/tong_hop_best_params.md) và [tong_hop_mae_exp25.md (Đợt 25)](../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/25_C3_Exp10_12_13_6Models/results/tong_hop_mae_exp25.md).
2. **Điểm cần TV01 & TV02 chốt trước khi cập nhật `demo_app/`:** Lựa chọn dứt khoát giữa phương án **1-checkpoint** (`xgb_tpe_macro_hours` - đơn giản hóa vận hành, dẫn đầu `macro_hours` cả 3 fold trong nhóm 1-checkpoint) hay phương án **trộn đa checkpoint** (`cat_tpe_disagreement_grouped_mix` - đạt MAE gộp tốt nhất ở Fold 1-2 nhưng đòi hỏi nạp 3 mốc cây và quy tắc trộn theo `Val_Cal`).
3. **Số liệu `Đợt 20`:** Tuyệt đối chỉ ghi trong Phụ lục như một thí nghiệm bị dừng (`BATCH_SUSPENDED`) do rủi ro rò rỉ trong mẫu, không đưa vào bất kỳ bảng xếp hạng hiệu năng nào của Báo cáo chính hay Slide.
