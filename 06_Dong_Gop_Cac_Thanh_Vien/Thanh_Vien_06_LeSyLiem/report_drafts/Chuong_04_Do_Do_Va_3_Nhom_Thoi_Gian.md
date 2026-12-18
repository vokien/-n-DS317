# Chương 4: Hệ thống Độ đo Đánh giá và Phân tích Thực nghiệm theo Nhóm Thời gian (Chuẩn 3 Seeds)

> **Tóm tắt ý chính Chương 4 (Engine v2.1 - 3 Seeds `[42, 100, 999]`):**
> - Phân rã toàn bộ **35 biến thể đối chứng × 7 mô hình × 9 lượt (3 Folds × 3 Seeds)** trên 6 tầng đánh giá: `All`, `LE_168h`, **`H1_LE_24h` (`<24h`)**, **`H2_24_72h` (`24-72h`)**, **`H3_72_168h` (`72-168h`)** và `H4_GT_168h` (`>168h`).
> - Trên trung bình 9 lượt (`wilcoxon_summary_9runs_35variants.csv` ngày `2026-12-10` trước RTMA `q1..q4`): `C3_Full_Log1p TFT` dẫn đầu **`H1_LE_24h`** (`4.0604h`, `9/9` Sig); `C3_Full_Log1p XGBoost` dẫn đầu **`H2_24_72h`** (`18.6427h`, `9/9` Sig) và **`LE_168h`** (`20.8892 ± 0.3608h` pre-RTMA; **`20.9445 ± 0.3513h`** trên bản `05_Output` sau RTMA `q1..q4`); ở **`H3_72_168h`**, `M4_RTMA TFT` đạt `58.2232h` (`9/9` Sig, pre-RTMA) còn `C3_Full_Log1p CatBoost/XGBoost` đạt `56.51h - 56.52h` (`5/9` Sig).

## 4.1. Kết quả Mô hình Nền `B0` qua 9 Lượt (3 Seeds × 3 Folds)
| Mô hình (`B0`) | `H1_LE_24h` MAE (h) | `H2_24_72h` MAE (h) | `H3_72_168h` MAE (h) | `LE_168h` MAE (h) | `H4_GT_168h` MAE (h) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **XGBoost** | 6.6445 | 21.9999 | 61.9647 | 24.3093 | 430.1197 |
| **CatBoost** | 6.9561 | 22.1238 | 61.4840 | 24.3801 | 430.0811 |
| **LightGBM** | 6.8220 | 21.8822 | 61.6893 | 24.2794 | 429.6580 |
| **Bi-LSTM** | 6.2653 | 22.0126 | 62.4848 | 24.2675 | 434.6191 |
| **PatchTST** | 5.9706 | 22.5151 | 63.6809 | 24.5884 | 436.1789 |
| **TFT** | 6.4880 | 22.1343 | 62.4746 | 24.4107 | 436.8419 |
| **ST-GNN** | 7.3420 | 22.6392 | 61.8576 | 24.8272 | 433.1312 |

*Nguồn:* [`wilcoxon_summary_9runs_35variants.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv) (`N_Runs = 9`) và [`time_group_4horizons_fold3_seed42.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/time_group_4horizons_fold3_seed42.csv).
