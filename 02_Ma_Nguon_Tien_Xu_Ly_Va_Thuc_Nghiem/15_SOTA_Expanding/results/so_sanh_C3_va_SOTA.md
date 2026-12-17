# MAE của thực nghiệm C3 và tái lập SOTA

CSV hiện có 9/9 notebook C3 và 27/27 notebook tái lập.
MAE Eval theo giờ, tính trên mọi dòng trong khoảng ETA thực tế của từng seed, rồi trung bình đều qua seed 42, 100, 999. Gộp ≤168h tính trực tiếp trên các dòng trong [0,168] giờ.
SOTA dùng Eval_C3. Mã băm giữa hai đợt khớp ở 9/9 cặp fold–seed.

## Fold_1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 + XGBoost · MAE log | 4,870 | 15,149 | 26,962 | 56,495 | 21,587 |
| C3 + XGBoost · chọn cây theo MAE bốn khoảng | 5,320 | 12,260 | 22,816 | 54,538 | 20,132 |
| C3 chỉ G1 + XGBoost · MAE log | 5,017 | 15,383 | 27,035 | 56,647 | 21,742 |
| C3 chỉ G1 + XGBoost · MAE bốn khoảng | 5,329 | 12,374 | 23,145 | 54,526 | 20,205 |
| C3 + GPS 60 phút + XGBoost · MAE log | 4,939 | 15,286 | 27,071 | 56,392 | 21,638 |
| C3 + GPS 60 phút + XGBoost · MAE bốn khoảng | 5,346 | 12,113 | 22,625 | 54,721 | 20,128 |
| C3 + XGBoost · trộn cố định 50/50 | 5,051 | 13,601 | 24,611 | 54,199 | 20,489 |
| C3 + XGBoost · trộn toàn cục Val_Cal | 5,266 | 12,485 | 23,110 | 54,358 | 20,158 |
| C3 + XGBoost · trộn theo ETA dự báo Val_Cal | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| LightGBM | 8,192 | 18,502 | 30,047 | 59,199 | 24,750 |
| XGBoost | 7,111 | 18,647 | 30,364 | 59,305 | 24,392 |
| CatBoost | 7,567 | 18,837 | 31,296 | 61,109 | 25,152 |
| RandomForest | 6,493 | 18,711 | 31,479 | 60,404 | 24,543 |
| Stacked_Ensemble_GBDT | 100,027 | 121,924 | 129,864 | 132,389 | 116,242 |
| VATP_CNN_Attn_LSTM | 5,257 | 16,592 | 30,700 | 61,339 | 23,656 |
| GRU | 5,643 | 18,299 | 31,659 | 64,056 | 24,934 |
| TCN | 5,450 | 17,194 | 30,808 | 61,917 | 24,011 |
| BiLSTM_Attention | 5,627 | 17,061 | 30,906 | 63,572 | 24,441 |

## Fold_2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 + XGBoost · MAE log | 4,065 | 13,228 | 24,822 | 57,287 | 20,380 |
| C3 + XGBoost · chọn cây theo MAE bốn khoảng | 5,250 | 11,587 | 21,862 | 54,653 | 19,558 |
| C3 chỉ G1 + XGBoost · MAE log | 4,036 | 13,139 | 24,291 | 57,220 | 20,262 |
| C3 chỉ G1 + XGBoost · MAE bốn khoảng | 5,229 | 11,781 | 22,142 | 54,783 | 19,659 |
| C3 + GPS 60 phút + XGBoost · MAE log | 4,045 | 13,051 | 24,706 | 57,081 | 20,272 |
| C3 + GPS 60 phút + XGBoost · MAE bốn khoảng | 5,168 | 11,767 | 22,110 | 54,697 | 19,606 |
| C3 + XGBoost · trộn cố định 50/50 | 4,581 | 12,256 | 22,969 | 54,841 | 19,604 |
| C3 + XGBoost · trộn toàn cục Val_Cal | 5,076 | 11,691 | 22,034 | 54,349 | 19,460 |
| C3 + XGBoost · trộn theo ETA dự báo Val_Cal | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| LightGBM | 7,091 | 16,777 | 28,950 | 63,112 | 24,264 |
| XGBoost | 6,280 | 16,289 | 28,633 | 62,973 | 23,745 |
| CatBoost | 6,701 | 16,979 | 29,468 | 63,455 | 24,289 |
| RandomForest | 5,546 | 16,139 | 28,740 | 62,563 | 23,326 |
| Stacked_Ensemble_GBDT | 146,987 | 162,046 | 168,290 | 161,696 | 156,514 |
| VATP_CNN_Attn_LSTM | 5,050 | 15,222 | 27,935 | 60,961 | 22,451 |
| GRU | 5,230 | 16,647 | 30,383 | 65,120 | 24,069 |
| TCN | 4,737 | 15,308 | 27,631 | 60,735 | 22,249 |
| BiLSTM_Attention | 4,820 | 15,283 | 27,932 | 62,956 | 22,798 |

## Fold_3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 + XGBoost · MAE log | 3,946 | 14,266 | 25,823 | 55,779 | 20,796 |
| C3 + XGBoost · chọn cây theo MAE bốn khoảng | 4,905 | 12,344 | 23,476 | 55,751 | 20,477 |
| C3 chỉ G1 + XGBoost · MAE log | 3,918 | 14,180 | 25,799 | 55,732 | 20,752 |
| C3 chỉ G1 + XGBoost · MAE bốn khoảng | 4,958 | 12,299 | 23,471 | 55,822 | 20,506 |
| C3 + GPS 60 phút + XGBoost · MAE log | 3,942 | 14,248 | 25,888 | 55,687 | 20,777 |
| C3 + GPS 60 phút + XGBoost · MAE bốn khoảng | 4,942 | 12,273 | 23,393 | 55,770 | 20,471 |
| C3 + XGBoost · trộn cố định 50/50 | 4,360 | 13,167 | 24,319 | 54,502 | 20,250 |
| C3 + XGBoost · trộn toàn cục Val_Cal | 4,716 | 12,583 | 23,677 | 55,027 | 20,311 |
| C3 + XGBoost · trộn theo ETA dự báo Val_Cal | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| LightGBM | 5,937 | 15,923 | 27,089 | 57,342 | 22,520 |
| XGBoost | 5,237 | 15,733 | 26,735 | 56,990 | 22,053 |
| CatBoost | 6,030 | 16,203 | 28,274 | 58,248 | 22,980 |
| RandomForest | 4,746 | 15,544 | 27,359 | 57,365 | 21,970 |
| Stacked_Ensemble_GBDT | 129,498 | 140,732 | 143,465 | 131,116 | 134,071 |
| VATP_CNN_Attn_LSTM | 4,196 | 14,643 | 26,441 | 57,625 | 21,484 |
| GRU | 4,428 | 16,667 | 27,985 | 60,346 | 22,828 |
| TCN | 3,989 | 15,171 | 26,953 | 58,325 | 21,731 |
| BiLSTM_Attention | 5,047 | 14,899 | 27,831 | 59,467 | 22,508 |
