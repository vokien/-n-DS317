# MAE thực nghiệm nâng cấp C3

MAE theo giờ trên toàn bộ dòng Eval trong từng khoảng ETA thực tế, tính riêng theo seed rồi lấy trung bình đều qua 42, 100, 999. Gộp ≤168h tính trực tiếp trên tất cả dòng thuộc [0,168] giờ.

## Fold 1

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 4,920 | 13,625 | 22,489 | 53,282 | 19,950 |
| three_checkpoint | 5,632 | 13,048 | 21,353 | 53,483 | 20,007 |
| short_checkpoint | 6,634 | 9,254 | 21,486 | 63,352 | 21,766 |
| waiting_two_checkpoint | 4,971 | 13,738 | 22,417 | 53,180 | 19,965 |
| rf_blend_fixed | 4,912 | 13,792 | 23,428 | 53,163 | 20,085 |
| rf_blend_by_pred | 4,897 | 13,817 | 22,889 | 52,885 | 19,949 |

## Fold 2

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 4,169 | 12,476 | 21,517 | 53,194 | 18,928 |
| three_checkpoint | 4,595 | 12,017 | 20,749 | 53,262 | 18,916 |
| short_checkpoint | 6,476 | 9,535 | 20,446 | 59,947 | 20,586 |
| waiting_two_checkpoint | 4,178 | 12,362 | 21,616 | 53,294 | 18,940 |
| rf_blend_fixed | 4,140 | 12,482 | 22,109 | 53,280 | 19,012 |
| rf_blend_by_pred | 4,151 | 12,477 | 21,654 | 53,001 | 18,896 |

## Fold 3

| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |
|---|---:|---:|---:|---:|---:|
| checkpoints_two_checkpoint | 3,961 | 13,579 | 22,587 | 54,117 | 19,847 |
| three_checkpoint | 4,323 | 13,043 | 21,591 | 54,261 | 19,787 |
| short_checkpoint | 6,217 | 10,276 | 21,981 | 61,531 | 21,713 |
| waiting_two_checkpoint | 3,963 | 13,501 | 22,526 | 54,084 | 19,815 |
| rf_blend_fixed | 3,890 | 13,547 | 23,022 | 53,469 | 19,721 |
| rf_blend_by_pred | 3,867 | 13,541 | 22,752 | 53,721 | 19,730 |
