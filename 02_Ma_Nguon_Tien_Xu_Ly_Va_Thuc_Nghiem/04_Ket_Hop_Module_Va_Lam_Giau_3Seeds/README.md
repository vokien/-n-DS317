# Phân Hệ Kết Hợp Module & Kiểm Chứng Làm Giàu 3 Seeds (`04_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`)

Thư mục này chứa 2 Jupyter Notebook chuẩn **Engine v2.1 chạy đa hạt giống (`SEEDS = [42, 100, 999]`)** nhằm kiểm chứng tác động làm giàu đặc trưng (Module M8) và hiệu quả kết hợp đồng thời các module cải tiến (`M1..M8`).

## Danh Mục Tệp

| STT | Tên tệp | Nội dung chính | Thư mục output tương ứng |
| :-: | :--- | :--- | :--- |
| 1 | `ds317-chung-minh-lam-giau-3seeds.ipynb` | Đối chứng giữa không tạo đặc trưng (`EXP0_BASELINE`, 20 đặc trưng) và các cấu hình làm giàu cụm/chuỗi thời gian (`EXP1_TH2a_C8`, `EXP2_TH2b_C10`, `EXP3_TH2_Full`, `EXP4_CleanTrain`) qua 3 seed x 3 fold x 7 mô hình, kèm kiểm định Trip-Wilcoxon + Holm-Bonferroni. | [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/Lam_Giau_3Seeds/`](../../05_Output_Cac_Notebook/10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) |
| 2 | `ds317-ket-hop-cac-module-3seeds.ipynb` | Thực nghiệm kết hợp tích lũy các module cải tiến (`C0_Baseline`, `C1_M1_M2_M3_M7`, `C2_Plus_M4_M8`, `C3_Full_Log1p`) qua 3 seed x 3 fold x 7 mô hình, kèm đối chiếu Common-Rows (`MAE`, `RMSE`, `R2`, `AsymCost`, `PICP_90`, `MPIW`) và Trip-Wilcoxon Holm. | [`10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/Ket_Hop_Module_3Seeds/`](../../05_Output_Cac_Notebook/10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/README.md) |
| 3 | `ds317-ket-hop-cac-module-3seeds.zip` | Gói nén đồng bộ chứa bản sạch (đã xóa output) của cả 2 notebook trên để tải lên Kaggle. | - |
