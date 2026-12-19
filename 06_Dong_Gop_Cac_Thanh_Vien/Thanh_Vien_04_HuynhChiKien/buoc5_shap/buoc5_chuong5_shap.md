> **[TRẠNG THÁI LƯU TRỮ - BẢN LẺ CŨ, KHÔNG DÙNG ĐỂ GHÉP BÁO CÁO CHÍNH]**
> Tệp này là bản thảo lẻ cũ từ Bước 5 (chưa bổ sung phân rã SHAP theo 5 khoảng rời H1-H4). Khi tổng biên tập Chương 5, TV05 vui lòng sử dụng bản gộp mới nhất đã bổ sung đầy đủ 5 khoảng rời và xác minh sau RTMA q1-q4 tại [../Chuong_05_M1_M2_M4_M8_SHAP.md](../Chuong_05_M1_M2_M4_M8_SHAP.md) / `Chuong_05_M1_M2_M4_M8_SHAP.docx`.

# CHƯƠNG 5 (PHẦN ĐÓNG GÓP): GIẢI THÍCH MÔ HÌNH BẰNG TREE SHAP TOÀN TẬP EVAL (~3.48M DÒNG, FOLD 3 / Q4)

- **Thành viên thực hiện:** Huỳnh Chí Kiên (MSSV: `24520880`, nhóm `DS317.R11` - Nhóm 03)
- **Notebook tái lập trên Kaggle:** [`06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/shap/`](../../../02_Ma_Nguon_Tien_Xu_Ly_Va_Thuc_Nghiem/06_Notebook_SHAP_Va_Kiem_Dinh_3Seeds/shap/SHAP_00_GPU_XGBoost_All12_3M.ipynb) (`SHAP_00` XGBoost CUDA + `SHAP_01..05` CatBoost CPU)
- **Bộ kết quả đầy đủ (`177` tệp):** [`05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/`](../../../05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/shap_additivity_check_all12_2models.csv) (bản trích yếu trong [`buoc5_shap_outputs/`](buoc5_shap_outputs/)).

---

## 5.Z.1. Thiết lập Toàn tập Eval Fold 3 (~3.48M dòng) & Kiểm tra Tính cộng (24 lượt)

- Chạy **TreeSHAP trên toàn bộ tập kiểm thử mù Fold 3 (Q4, Seed 42)**: `3,482,238` dòng cho các biến thể đơn lẻ (`B0`, `M3`, `M4`, `M5`, `M6`, `M8`) và `3,477,993` dòng cho các biến thể tích hợp có lọc ngoại lai `M1` (`C1`, `C2`, `C3`), không còn phải dừng ở mẫu con nhỏ.
- **12 cấu hình × 2 mô hình (`CatBoost` + `XGBoost`) = `24/24` lượt hoàn tất:**
  - `CatBoost`: đạt `PASS` tuyệt đối `12/12` (`max_additivity_err = 1.33e-14 .. 3.30e-12`).
  - `XGBoost`: `3/3` cấu hình `log1p` (`M5_T1`, `M5_ST2`, `C3`) đạt `PASS` (`8.41e-6 .. 1.79e-5`); `9/9` cấu hình `raw` trên GPU `float32` có `mean_additivity_err` cực nhỏ (`3.33e-5 .. 7.62e-5`) và `max_additivity_err = 9.22e-4 .. 2.45e-3` ở các mẫu đuôi $>1,500$h.

| Cấu hình | Mô hình | Feats | Đơn vị | Fold 3 N | MAE All Tái lập | MAE `LE_168h` | Max Additivity Err | Trạng thái |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `B0` | CatBoost | 20 | `hours` | 3,482,238 | 103.6154h | 22.8217h | 1.85e-12 | ĐẠT |
| `B0` | XGBoost | 20 | `hours` | 3,482,238 | 104.5600h | 23.2538h | 1.82e-03 | FLOAT32_TAIL (<2.5e-3) |
| `C1` | CatBoost | 40 | `hours` | 3,477,993 | 101.2110h | 22.1771h | 3.30e-12 | ĐẠT |
| `C1` | XGBoost | 40 | `hours` | 3,477,993 | 101.2538h | 22.2554h | 1.33e-03 | FLOAT32_TAIL (<2.5e-3) |
| `C2` | CatBoost | 57 | `hours` | 3,477,993 | 101.6442h | 22.3512h | 2.16e-12 | ĐẠT |
| `C2` | XGBoost | 57 | `hours` | 3,477,993 | 101.6108h | 22.2338h | 9.22e-04 | FLOAT32_TAIL (<2.5e-3) |
| `C3` | CatBoost | 57 | `log1p_hours` | 3,477,993 | 102.7755h | 20.7904h | 1.33e-14 | ĐẠT |
| `C3` | XGBoost | 57 | `log1p_hours` | 3,477,993 | 102.5615h | 20.7978h | 8.41e-06 | ĐẠT |
| `M3_EXP6_ALL` | CatBoost | 40 | `hours` | 3,482,238 | 101.1278h | 22.1973h | 2.27e-12 | ĐẠT |
| `M3_EXP6_ALL` | XGBoost | 40 | `hours` | 3,482,238 | 101.2647h | 22.2776h | 2.45e-03 | FLOAT32_TAIL (<2.5e-3) |
| `M4_RTMA_32` | CatBoost | 32 | `hours` | 3,482,238 | 104.1814h | 23.1331h | 2.05e-12 | ĐẠT |
| `M4_RTMA_32` | XGBoost | 32 | `hours` | 3,482,238 | 104.9361h | 23.5426h | 2.41e-03 | FLOAT32_TAIL (<2.5e-3) |
| `M5_ST2` | CatBoost | 12 | `log1p_hours` | 3,482,238 | 104.3563h | 21.3063h | 1.51e-14 | ĐẠT |
| `M5_ST2` | XGBoost | 12 | `log1p_hours` | 3,482,238 | 104.1054h | 21.3021h | 1.79e-05 | ĐẠT |
| `M5_T1` | CatBoost | 20 | `log1p_hours` | 3,482,238 | 104.4692h | 21.2217h | 1.55e-14 | ĐẠT |
| `M5_T1` | XGBoost | 20 | `log1p_hours` | 3,482,238 | 103.9261h | 21.2562h | 1.66e-05 | ĐẠT |
| `M6_V2` | CatBoost | 20 | `hours` | 3,482,238 | 108.4624h | 29.4031h | 1.48e-12 | ĐẠT |
| `M6_V2` | XGBoost | 20 | `hours` | 3,482,238 | 105.2238h | 25.9556h | 1.96e-03 | FLOAT32_TAIL (<2.5e-3) |
| `M6_V3` | CatBoost | 20 | `hours` | 3,482,238 | 109.1755h | 31.2951h | 1.48e-12 | ĐẠT |
| `M6_V3` | XGBoost | 20 | `hours` | 3,482,238 | 106.8662h | 28.4985h | 1.12e-03 | FLOAT32_TAIL (<2.5e-3) |
| `M8_EXP2_C10` | CatBoost | 25 | `hours` | 3,482,238 | 102.5821h | 22.3711h | 1.82e-12 | ĐẠT |
| `M8_EXP2_C10` | XGBoost | 25 | `hours` | 3,482,238 | 102.6321h | 22.5875h | 1.09e-03 | FLOAT32_TAIL (<2.5e-3) |
| `M8_EXP4_Clean` | CatBoost | 50 | `hours` | 3,482,238 | 102.3602h | 22.3635h | 2.16e-12 | ĐẠT |
| `M8_EXP4_Clean` | XGBoost | 50 | `hours` | 3,482,238 | 102.1415h | 22.3807h | 1.83e-03 | FLOAT32_TAIL (<2.5e-3) |

---

## 5.Z.2. Xếp hạng Đặc trưng Toàn cục ở Hai Kỷ lục `C2_Plus_M4_M8` & `C3_Full_Log1p`

#### Top-8 Đặc trưng `C2_Plus_M4_M8` (`CatBoost`, `raw` giờ, `MAE All = 101.6442h` Fold 3)
| Hạng | Đặc trưng | `Mean |SHAP|` (giờ) | `Mean SHAP` (giờ) |
| :---: | :--- | :---: | :---: |
| 1 | `Dist_To_Berth_NM` | 22.0163 | -4.7550 |
| 2 | `log_dist_to_berth` | 14.2471 | -3.5965 |
| 3 | `eta_kinematic_prior` | 8.3958 | -2.6039 |
| 4 | `eta_closing_hours` | 6.0401 | -0.2744 |
| 5 | `v_closing` | 5.3744 | +2.7717 |
| 6 | `block_draft_ratio` | 4.5422 | +0.1216 |
| 7 | `delta_lon` | 4.0226 | +0.1835 |
| 8 | `berth_lat` | 3.5646 | +0.3807 |

#### Top-8 Đặc trưng `C3_Full_Log1p` (`XGBoost`, `log1p`, `LE_168h MAE = 20.7978h` Fold 3)
| Hạng | Đặc trưng | `Mean |SHAP|` (`log1p_hours`) | `Mean SHAP` (`log1p_hours`) |
| :---: | :--- | :---: | :---: |
| 1 | `Dist_To_Berth_NM` | 0.3860 | -0.0935 |
| 2 | `eta_kinematic_prior` | 0.2853 | -0.0476 |
| 3 | `log_dist_to_berth` | 0.2798 | -0.0740 |
| 4 | `eta_closing_hours` | 0.1182 | +0.0157 |
| 5 | `berth_lat` | 0.0406 | +0.0083 |
| 6 | `berth_lon` | 0.0337 | +0.0078 |
| 7 | `block_draft_ratio` | 0.0321 | +0.0038 |
| 8 | `cargo` | 0.0302 | +0.0021 |
