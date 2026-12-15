# RBL-2 — Kiểm chứng câu hỏi nghiên cứu

## Câu hỏi

Trong một mẫu cố định gồm 100 hàm C/C++ có lỗ hổng từ Big-Vul, tỷ lệ của từng nhóm CWE trong các hàm mà Flawfinder chạy hợp lệ và không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trong toàn bộ cùng mẫu?

Một nghiên cứu trả lời trực tiếp câu hỏi cần dùng nhãn CWE ở cấp hàm, chạy Flawfinder trên mẫu Big-Vul và báo số đếm theo CWE cho cả hai nhóm so sánh.

## Đối chiếu bằng chứng hiện có

| Bài | Phần liên quan | Phép đo còn thiếu so với RQ |
| --- | --- | --- |
| R030 | Bảng VIII–IX và Hình 4 trong [Evidence Table](evidence-table.md) ghi kết quả trên Big-Vul, phân tích theo CWE và đánh giá CodeQL ở thí nghiệm khác. | Phân bố nhóm CWE của các hàm Big-Vul mà Flawfinder không cảnh báo. |
| R269 | Bảng 3b đối chiếu các mô hình trên Big-Vul. Bảng 8 và mục 5.5 bàn về kết quả trên DbgBench. | Số đếm theo CWE cho các hàm không có cảnh báo Flawfinder và cho toàn mẫu. |
| R315 | Bảng I báo kết quả BugLens, Suture và CodeQL-OOB trên tập cảnh báo ở Linux kernel. | Hai mẫu số ở cấp hàm Big-Vul và kết quả chạy Flawfinder. |
| R007, R062, R090, R131, R199 | Ghi chú Gần RQ trong [CSV V2](search-data/03_final_included.csv) ghi các kết quả về phát hiện, bỏ sót hoặc phân bố CWE. | Các ghi chú chưa ghi nhận đủ công cụ, dữ liệu và hai nhóm so sánh trong cùng một thực nghiệm. |

Trong phạm vi tám bài `INCLUDE` tạm thời, chưa thấy bài trả lời trực tiếp phép so sánh này. Đánh giá dựa trên ba dòng đã trích và ghi chú sàng lọc của năm bài còn lại. Chưa có lượt tìm bổ sung để kết luận khoảng trống nghiên cứu ngoài tập hiện tại.

## Cách kiểm chứng thực nghiệm

1. Chốt danh sách 100 mã hàm, phiên bản Big-Vul, quy tắc lấy mẫu và cách ánh xạ nhãn CWE vào nhóm trước khi chạy. Ghi rõ cách xử lý hàm có nhiều nhãn hoặc thiếu nhãn.
2. Ghi phiên bản và tùy chọn Flawfinder. Với từng hàm, lưu trạng thái có cảnh báo, không cảnh báo hoặc lỗi xử lý. Xác minh các lỗi trước khi chốt tập phân tích.
3. Với từng nhóm CWE, báo số hàm và tỷ lệ trong toàn mẫu và trong nhóm chạy hợp lệ mà không có cảnh báo, rồi lấy tỷ lệ sau trừ tỷ lệ trước theo điểm phần trăm. Nếu nhóm thứ hai rỗng, ghi tỷ lệ là không xác định.

Tệp này ghi cách kiểm chứng RQ. Kết quả chạy Flawfinder và số đo chênh lệch chưa được thu thập.
