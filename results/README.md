# Kết quả và log thực nghiệm

Trạng thái hiện tại là khung RBL-4. Các CSV chỉ có schema, log chỉ ghi trạng thái chưa chạy, notebook chưa được thực thi. Chưa có kết quả mới cho mẫu pilot hoặc 100 hàm chính.

Tên `pilot_llm_output.csv`, `full_llm_output.csv`, `pilot_api_log.txt` và `full_api_log.txt` giữ theo cây thư mục học phần. Với RQ này, nội dung thực tế là đầu ra và log của Flawfinder CLI; không có model LLM hoặc API token trong pipeline.

| Hiện vật | Khi nào được tạo nội dung |
|---|---|
| pilot_llm_output.csv, pilot_api_log.txt | Chạy manifest pilot thật và lưu log từng input. |
| full_llm_output.csv, full_api_log.txt | Chạy manifest chính đã khóa sau khi thiết kế được phê duyệt. |
| pilot_summary.csv, summary.csv | Tính từ output thật khớp ID ground truth. |
| pilot_analysis.ipynb, full_analysis.ipynb | Chạy notebook sau khi CSV tương ứng có dữ liệu; lưu code và output có căn cứ. |

Runner yêu cầu manifest không rỗng, hash đúng và phiên bản công cụ khớp. Output CSV/log đang có nội dung thực nghiệm sẽ được bảo vệ khỏi ghi đè. Các file chỉ có header hoặc dòng `PENDING` có thể được thay bằng kết quả thật. Mỗi lượt có thư mục log riêng dưới `results/runs/<run_id>/`, giữ stdout/stderr cùng metadata để kiểm lại.

Đọc [scripts/README.md](../scripts/README.md) để chạy. Kiểm định thống kê trong proposal là phần thăm dò cần hoàn thiện riêng; script metric hiện cung cấp các số đếm, mẫu số và Δ, không phát sinh p-value tự động.
