# BƯỚC 5 (SHAP / XAI): KẾ HOẠCH & NGHIỆM THU HOÀN TẤT 24/24 LƯỢT (~3.48M DÒNG EVAL)

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Trạng thái thực thi SHAP hiện tại:** **ĐÃ HOÀN TẤT 100% (`24/24` lượt trên Kaggle: `SHAP_00` GPU XGBoost + `SHAP_01..05` CPU CatBoost)** trên toàn bộ `~3.48 triệu` dòng Eval Fold 3 (Q4, Seed 42). Kết quả chuẩn lưu tại [`05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/shap_additivity_check_all12_2models.csv) (`177` tệp PNG/PDF/CSV).

## 1. Phạm vi 12 Cấu hình x 2 Mô hình (`CatBoost` + `XGBoost`)
- Nhóm nền & tách lẻ: `B0` (20 feats), `M3_EXP6_ALL` (50 feats), `M4_RTMA_32` (32 feats), `M5_ST2` (12 feats, `log1p`), `M5_T1` (20 feats, `log1p`), `M6_V2` (20 feats), `M6_V3` (20 feats), `M8_EXP2_C10` (25 feats), `M8_EXP4_Clean` (50 feats).
- Nhóm kết hợp tích lũy: `C1` (40 feats), `C2` (`C2_Plus_M4_M8`, 57 feats), `C3` (`C3_Full_Log1p`, 57 feats, `log1p`).
- Tái lập MAE Fold 3 (`B0 CatBoost = 103.6154h`, `B0 XGBoost = 104.5600h`, `M3_EXP6_ALL CatBoost = 101.1278h`, `M4_RTMA_32 CatBoost = 104.1814h`) khớp hoàn toàn với meta JSON từ bộ 49 notebook xuất model.
