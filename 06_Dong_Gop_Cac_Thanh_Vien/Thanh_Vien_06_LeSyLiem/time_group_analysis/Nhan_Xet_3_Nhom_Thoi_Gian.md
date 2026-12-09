# Tóm tắt Kết quả Phân tích 4 Tầng Thời gian (`H1..H4` - Chuẩn 3 Seeds)

- **Thành viên thực hiện:** Lê Sỹ Liêm (MSSV: `24520951`)
- **Nguồn số liệu chuẩn 3-seed:** [`wilcoxon_summary_9runs_35variants.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/wilcoxon_summary_9runs_35variants.csv) (trung bình 9 lượt cho đủ 35 biến thể) & [`time_group_4horizons_fold3_seed42.csv`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/time_group_4horizons_fold3_seed42.csv).

## 1. Đối chuẩn `B0` qua 9 Lượt (3 Seeds × 3 Folds)
| Mô hình (`B0`) | `H1_LE_24h` (`<24h`) | `H2_24_72h` (`24-72h`) | `H3_72_168h` (`72-168h`) | `LE_168h` (`<=168h`) | `H4_GT_168h` (`>168h`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **XGBoost** | 6.6445 | 21.9999 | 61.9647 | 24.3093 | 430.1197 |
| **CatBoost** | 6.9561 | 22.1238 | 61.4840 | 24.3801 | 430.0811 |
| **LightGBM** | 6.8220 | 21.8822 | 61.6893 | 24.2794 | 429.6580 |
| **Bi-LSTM** | 6.2653 | 22.0126 | 62.4848 | 24.2675 | 434.6191 |
| **PatchTST** | 5.9706 | 22.5151 | 63.6809 | 24.5884 | 436.1789 |
| **TFT** | 6.4880 | 22.1343 | 62.4746 | 24.4107 | 436.8419 |
| **ST-GNN** | 7.3420 | 22.6392 | 61.8576 | 24.8272 | 433.1312 |

## 2. Kết luận Nổi bật
- **`H1_LE_24h` (`<24h`):** `C3_Full_Log1p TFT` đạt `4.0604h` (`-2.4247h`, `9/9` Sig); `C3 XGBoost` đạt `4.2937h` (`9/9`).
- **`H2_24_72h` (`24-72h`):** `C3_Full_Log1p XGBoost` đạt `18.6427h` (`-3.3583h`, `9/9` Sig).
- **`H3_72_168h` (`72-168h`):** `M4_RTMA TFT` đạt `58.2232h` (`-4.2514h`, `9/9` Sig); `C2_Plus_M4_M8 XGBoost` đạt `58.1747h` (`8/9` Sig).
- **`M7_Adaptive` (`MPIW`):** Thu hẹp dải tin cậy trung bình 9 lượt `-236.80h` tại `H1_LE_24h`, `-105.08h` tại `LE_168h` và `-83.10h` trên `All`.
