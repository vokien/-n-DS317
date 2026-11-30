# BÀI TẬP VỀ NHÀ 2: ĐO LƯỜNG VÀ GIÁM SÁT ĐỘ ĐO CHẤT LƯỢNG DỮ LIỆU
**Môn học:** DS317 - Khai phá dữ liệu trong doanh nghiệp  
**Căn cứ:** Nội dung Chương 4 (Chất lượng dữ liệu), tiêu chuẩn DAMA-DMBOK và ISO 8000  
**Bộ số liệu chuẩn hóa duy nhất:** [`05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/`](../../05_Output_Cac_Notebook/02_DS317_02_Kham_Pha_DAMA_26_Dac_Trung/README.md) (`dama_comparison_raw_vs_prep27.csv`, `dama_raw_overall.csv`, `dama_prep27_overall.csv`)

---

## 1. Mục tiêu bài tập
- Cài đặt đo lường định lượng 6 khía cạnh chất lượng dữ liệu ở mức hạt dữ liệu trên **Tập dữ liệu thô (`RAW_18` - `208,622,888` dòng sau chia quý)** và **Tập tiền xử lý (`PREP_27` - `96,998,859` dòng)**.
- Giám sát chất lượng dữ liệu theo trục thời gian phân rã qua 4 Quý (Q1 - Q4 năm 2025) để phát hiện biến động mùa vụ và dịch chuyển phân phối (Data Drift).
- Đối chiếu định lượng Trước vs Sau tiền xử lý (`RAW_18` vs `PREP_27`) nhằm chứng minh tính tất yếu của các module làm sạch (M1, M2) và tạo đặc trưng (M3).

---

## 2. Kết quả đo lường định lượng 6 chiều DAMA trên `RAW_18` (`208,622,888` dòng)

| STT | Chiều chất lượng | Kết quả trên `RAW_18` (`208.62M` dòng) | Đánh giá đạt chuẩn |
|:---:|:---|:---|:---:|
| 1 | **Tính đầy đủ (Completeness)** | Record All: **94.2348%** \| Record Non-Cargo: **94.6955%** \| Field All: **99.6181%** (khuyết chính: `heading` 2.58%, `draft` 1.87%, `width` 1.13%, `cargo` 0.54%) | **CHƯA ĐẠT** (Mức bản ghi < 95.0%) |
| 2 | **Tính nhất quán (Consistency)** | Kinematic: **51.1433%** \| Operational (`<= 168h`): **40.3009%** (do tàu neo/buộc bến `status = 1, 5` chiếm 39.20% và `sog = 0` chiếm 35.29%) | **KHÔNG ĐẠT** (Vi phạm logic hành hải) |
| 3 | **Tính chính xác (Accuracy)** | `v_implied >= 1.62 kn`: **50.3233%**; `Pearson r = +0.26336` (full), `Spearman rho = +0.27402` (mẫu 320k) | **KHÔNG ĐẠT** (Động học thô yếu) |
| 4 | **Tính kịp thời (Timeliness)** | `2025 Causal`: **99.9575%** \| `168h Window`: **71.9671%** (27.99% bản ghi nằm ngoài cửa sổ 7 ngày) | **CHƯA ĐẠT** (Ngoài cửa sổ 7 ngày) |
| 5 | **Tính hợp lệ (Validity)** | `Physical Rules`: **49.6629%** (do chứa trạng thái neo đậu tĩnh và giá trị khuyết/ngoại lai) | **KHÔNG ĐẠT** |
| 6 | **Tính duy nhất (Uniqueness)** | `MMSI+Timestamp`: **99.6558%** (`718,171` dòng trùng lặp trạm bờ VHF) | **ĐẠT** (>= 99.0%, vẫn cần khử trùng) |

---

## 3. Giám sát chất lượng dữ liệu qua 4 Quý năm 2025 (`dama_raw_by_quarter.csv` & `dama_prep27_by_quarter.csv`)

| Chỉ số DAMA (`RAW_18` -> `PREP_27`) | Quý 1 (Q1) | Quý 2 (Q2) | Quý 3 (Q3) | Quý 4 (Q4) | Toàn năm 2025 |
|:---|:---:|:---:|:---:|:---:|:---:|
| **Số dòng (`RAW_18`)** | 57,639,006 | 53,468,044 | 50,196,082 | 47,319,756 | **208,622,888** |
| **Số dòng (`PREP_27`)** | 18,486,710 | 27,906,228 | 26,413,447 | 24,192,474 | **96,998,859** |
| **Consistency Kinematic (`RAW` -> `PREP`)** | 47.23% -> 100.00% | 52.72% -> 99.99% | 53.43% -> 99.97% | 51.71% -> 99.99% | **51.14% -> 99.99%** |
| **Accuracy (`RAW` -> `PREP`)** | 44.91% -> 100.00% | 52.71% -> 72.39% | 53.48% -> 72.41% | 50.86% -> 70.90% | **50.32% -> 77.29%** |
| **Validity (`RAW` -> `PREP`)** | 46.18% -> 100.00% | 51.16% -> 96.90% | 51.56% -> 96.41% | 50.21% -> 97.03% | **49.66% -> 97.39%** |
| **Uniqueness (`RAW` -> `PREP`)** | 99.96% -> 100.00% | 99.94% -> 100.00% | 99.10% -> 100.00% | 99.56% -> 100.00% | **99.66% -> 100.00%** |

---

## 4. Bảng đối chiếu tổng thể Trước vs Sau tiền xử lý (`dama_comparison_raw_vs_prep27.csv`)

| STT | Chiều chất lượng DAMA | `RAW_18` (`208.62M`) | `PREP_27` (`97.00M`) | Chênh lệch (Delta) |
|:---:|:---|:---:|:---:|:---:|
| 1 | **1a. Completeness (Record All)** | 94.2348% | 96.9054% | **+2.6706%** |
| 2 | **1b. Completeness (Record Non-Cargo)** | 94.6955% | 97.3901% | **+2.6946%** |
| 3 | **2a. Consistency (Kinematic)** | 51.1433% | 99.9870% | **+48.8437%** |
| 4 | **3. Accuracy (`v_implied >= 1.62 kn`)** | 50.3233% | 77.2877% | **+26.9644%** |
| 5 | **4b. Timeliness (`168h` Window)** | 71.9671% | 81.2076% | **+9.2405%** |
| 6 | **5. Validity (Physical Rules)** | 49.6629% | 97.3901% | **+47.7272%** |
| 7 | **6. Uniqueness (`MMSI+Timestamp`)** | 99.6558% | 100.0000% | **+0.3442%** |
| - | **Pearson `r` / Spearman `rho` (`Dist`, `Target`)** | `0.26336` / `0.27402` | **`0.35068` / `0.62287`** | **`+0.08732` / `+0.34885`** |

---

## 5. Danh mục tài liệu và sản phẩm bàn giao

- [`BT - Đo lường và giám sát độ đo chất lượng dữ liệu.docx`](BT%20-%20%C4%90o%20l%C6%B0%E1%BB%9Dng%20v%C3%A0%20gi%C3%A1m%20s%C3%A1t%20%C4%91%E1%BB%99%20%C4%91o%20ch%E1%BA%A5t%20l%C6%B0%E1%BB%A3ng%20d%E1%BB%AF%20li%E1%BB%87u.docx) (và `.pdf`): Báo cáo hoàn chỉnh.
- Notebook tính toán và trích xuất: [`DS317 - Đo lường giám sát chất lượng 6 khía cạnh.ipynb`](DS317%20-%20%C4%90o%20l%C6%B0%E1%BB%9Dng%20gi%C3%A1m%20s%C3%A1t%20ch%E1%BA%A5t%20l%C6%B0%E1%BB%A3ng%206%20kh%C3%ADa%20c%E1%BA%A1nh.ipynb).
