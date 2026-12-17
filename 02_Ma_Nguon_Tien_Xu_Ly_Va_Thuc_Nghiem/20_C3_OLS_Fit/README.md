# DS317 OLS học trên Fit

18 notebook XGBoost xuất các cấu hình C3 và G1. Một lượt C3 xuất cả ba cấu hình checkpoint. 33 notebook Random Forest giữ nguyên 350 cây và thứ tự seed của cây, chia 3 phần cho mỗi cặp Fold 1/2 và 5 phần cho mỗi cặp Fold 3.

Mỗi lượt ghi `Fit.npz`, `Val_ES.npz`, `Val_Cal.npz` và `Eval.npz`. Các đầu ra từ Kaggle đặt ở `results/<folder>/` theo `queue.json`. Chạy `summarize.py` để kiểm tra căn chỉnh dòng, ghép Random Forest trên thang log rồi đổi về giờ, fit OLS và năm ablation trên Fit, sau đó ghi MAE từng seed trên bốn tập. Báo cáo Markdown tổng hợp riêng ba fold trên Eval.

`queue.json` phân 51 lượt CPU cho bảy tài khoản. Các notebook xuất dự báo chạy độc lập. Bước tổng hợp dùng đầu ra của từng cặp fold–seed.
