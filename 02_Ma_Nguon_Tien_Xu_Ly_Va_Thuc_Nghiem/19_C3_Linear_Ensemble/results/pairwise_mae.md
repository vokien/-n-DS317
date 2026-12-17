# Ensemble 50/50 theo từng cặp

MAE (giờ) trên Eval, lấy trung bình đều ba seed 42, 100 và 999.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 checkpoint ngắn + G1 MAE log | 5,687 | 11,887 | 22,300 | 54,022 | **20,018** |
| C3 MAE log + C3 checkpoint ngắn | 5,626 | 11,860 | 22,349 | 54,340 | 20,063 |
| C3 checkpoint ngắn + Random Forest 350 cây | 5,665 | 11,579 | 22,425 | 54,962 | 20,163 |
| C3 trộn ba checkpoint + Random Forest 350 cây | 5,238 | 13,738 | 23,922 | 53,308 | 20,308 |
| C3 trộn ba checkpoint + G1 MAE log | 5,265 | 14,135 | 23,930 | **52,893** | 20,319 |
| C3 MAE log + C3 trộn ba checkpoint | 5,206 | 14,097 | 24,001 | 53,118 | 20,346 |
| C3 checkpoint ngắn + C3 trộn ba checkpoint | 6,102 | **10,854** | **20,463** | 57,474 | 20,468 |
| C3 MAE log + Random Forest 350 cây | **4,897** | 14,784 | 26,799 | 56,256 | 21,439 |
| G1 MAE log + Random Forest 350 cây | 4,964 | 14,884 | 26,792 | 56,244 | 21,484 |
| C3 MAE log + G1 MAE log | 4,927 | 15,185 | 26,868 | 56,350 | 21,573 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 trộn ba checkpoint + G1 MAE log | 4,273 | 12,514 | 22,299 | **53,919** | **19,239** |
| C3 checkpoint ngắn + G1 MAE log | 5,098 | 11,089 | 21,178 | 54,498 | 19,254 |
| C3 trộn ba checkpoint + Random Forest 350 cây | 4,323 | 12,334 | 22,480 | 53,968 | 19,254 |
| C3 checkpoint ngắn + Random Forest 350 cây | 5,181 | 10,985 | 21,426 | 54,402 | 19,278 |
| C3 MAE log + C3 checkpoint ngắn | 5,125 | 11,151 | 21,436 | 54,466 | 19,305 |
| C3 MAE log + C3 trộn ba checkpoint | 4,301 | 12,621 | 22,631 | 53,994 | 19,335 |
| C3 checkpoint ngắn + C3 trộn ba checkpoint | 5,465 | **10,573** | **20,072** | 55,856 | 19,444 |
| G1 MAE log + Random Forest 350 cây | 4,055 | 12,883 | 24,286 | 57,326 | 20,234 |
| C3 MAE log + G1 MAE log | **4,035** | 13,120 | 24,446 | 57,080 | 20,248 |
| C3 MAE log + Random Forest 350 cây | 4,074 | 12,934 | 24,577 | 57,338 | 20,295 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| C3 trộn ba checkpoint + Random Forest 350 cây | 3,997 | 13,308 | 23,104 | **53,182** | **19,661** |
| C3 trộn ba checkpoint + G1 MAE log | 4,089 | 13,567 | 23,500 | 53,307 | 19,838 |
| C3 MAE log + C3 trộn ba checkpoint | 4,111 | 13,652 | 23,563 | 53,382 | 19,891 |
| C3 checkpoint ngắn + Random Forest 350 cây | 4,837 | 11,790 | 22,471 | 54,606 | 19,938 |
| C3 checkpoint ngắn + G1 MAE log | 4,922 | 11,955 | 22,721 | 54,410 | 20,000 |
| C3 MAE log + C3 checkpoint ngắn | 4,942 | 12,019 | 22,735 | 54,468 | 20,037 |
| G1 MAE log + Random Forest 350 cây | **3,810** | 13,863 | 25,209 | 55,053 | 20,404 |
| C3 MAE log + Random Forest 350 cây | 3,827 | 13,915 | 25,243 | 55,096 | 20,436 |
| C3 checkpoint ngắn + C3 trộn ba checkpoint | 5,200 | **11,435** | **21,264** | 57,410 | 20,492 |
| C3 MAE log + G1 MAE log | 3,921 | 14,179 | 25,731 | 55,636 | 20,722 |
