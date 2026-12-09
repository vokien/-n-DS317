# Chương 5: Đánh giá Khoảng Tin cậy Phân cụm (`M7`), Kiểm định Wilcoxon 35 Cặp & ROI (Chuẩn 3 Seeds)

> **Tóm tắt ý chính (Engine v2.1 - 3 Seeds `[42, 100, 999]`):**
> 1. **`M7_Adaptive` (8 cụm cự ly × loại tàu):** Trên cả 7 mô hình (3 Seeds × 3 Folds), `M7_Adaptive` giữ độ phủ **`PICP_90 All = 90.90% - 91.57%`** (`LE_168h = 92.97% - 93.67%`), đồng thời thu hẹp độ rộng `MPIW` toàn cục **`77.60h - 87.03h`** (`1,028.84h - 1,041.58h` xuống **`948.37h - 956.26h`**) và thu hẹp tầng `LE_168h` trung bình **`-105.08h`** (riêng cận cảng `H1_LE_24h` thu hẹp **`-236.80h`**).
> 2. **Kiểm định Wilcoxon Holm-Bonferroni toàn diện (`35` cặp × `7` mô hình × `9` lượt × `6` tầng = `21,924` dòng):** `C3_Full_Log1p` (`LE_168h`) thắng **`9/9`** lượt theo chuyến ở cả `CatBoost` (`-3.3751h`, `p = 1.00e-107`) và `XGBoost` (`-3.3831h`, `p = 5.97e-99`).
> 3. **Mô hình ROI 3-Seed (`Maritime_Logistics_ROI_Model_3Seeds.xlsx`):** Kịch bản `Base` (`2,400` lượt/năm) đạt Tổng giá trị kinh tế gộp **`\$2,053,612.32/năm`**, Chi phí MLOps **`\$150,000.00/năm`**, Lợi ích ròng **`\$1,903,612.32/năm`**, **`ROI = 1,269.07%`**, hoàn vốn sau **`0.88 tháng`**.

---

## 5.1. Đánh giá Khoảng Tin cậy `M7_Adaptive` vs `M7_Global` (3 Seeds × 3 Folds)
| Mô hình | Global `PICP_90` All | Adaptive `PICP_90` All | Global `MPIW` All | Adaptive `MPIW` All | $\Delta$ `MPIW` All | Adaptive `LE_168` PICP | Adaptive `LE_168` MPIW |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CatBoost** | 92.58% | 91.35% | 1028.84h | 948.37h | **-80.47h** | 93.49% | 925.01h |
| **XGBoost** | 92.46% | 91.42% | 1029.93h | 950.26h | **-79.67h** | 93.59% | 926.46h |
| **Bi-LSTM** | 92.40% | 90.90% | 1037.89h | 951.10h | **-86.79h** | 92.97% | 927.41h |
| **ST-GNN** | 92.25% | 91.15% | 1039.39h | 952.36h | **-87.03h** | 93.33% | 928.81h |
| **LightGBM** | 92.55% | 91.57% | 1030.78h | 953.18h | **-77.60h** | 93.67% | 928.98h |
| **PatchTST** | 92.38% | 91.52% | 1038.39h | 954.33h | **-84.06h** | 93.51% | 930.00h |
| **TFT** | 92.41% | 91.39% | 1041.58h | 956.26h | **-85.32h** | 93.37% | 932.02h |

## 5.2. Kiểm định Thống kê & ROI 3-Seed
- Toàn bộ kết quả kiểm định 35 biến thể × 9 lượt được xuất tại [`statistical_test_results.xlsx`](../statistical_tests/stat_test_results_bundle/statistical_test_results.xlsx) (khớp 100% với [`wilcoxon_summary_9runs_35variants.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv)).
- Chi tiết quy đổi kinh tế 3 kịch bản được lưu tại [`Maritime_Logistics_ROI_Model_3Seeds.xlsx`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx) và [`Maritime_Logistics_ROI_Model.xlsx`](../roi_model/Maritime_Logistics_ROI_Model.xlsx).
