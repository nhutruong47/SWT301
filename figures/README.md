# Hình thực nghiệm

Chưa có số liệu chính nên chưa sinh PNG. Khi có results/summary.csv với dữ liệu thật, dùng `scripts/plot_results.py` để tạo:

- fig1_distribution.png, so tỷ trọng CWE của toàn mẫu và tập 0 cảnh báo.
- fig2_comparison.png, chênh lệch Δ theo CWE tại cấu hình chính.

Script xuất 300 DPI, nhãn phần trăm và điểm phần trăm riêng, chỉ dùng các hàng minlevel=1. plot_metadata.json lưu hash summary, phiên bản Matplotlib và mẫu số. Cần kiểm ảnh, caption, mẫu số và khớp số liệu trước khi đưa vào paper. Thư mục này không có hình minh họa giả kết quả.
