# Phân tích khoảng trống nghiên cứu

Phân tích dựa trên [16 bài INCLUDE cá nhân](evidence-table.md): 13 từ phễu OpenAlex và 3 từ một lượt snowball của P07. Đây là tập đang giữ, không phải kết quả rà toàn bộ tài liệu.

| Yếu tố | Bằng chứng hiện có | Khoảng trống đối với RQ |
|---|---|---|
| P — Dữ liệu | 15/16 bài có dữ liệu thực nghiệm lỗi hoặc lỗ hổng C/C++ gần phạm vi. E01 dùng benchmark mã C; E07 dùng commit gây lỗ hổng. | Hai bài gần nhất không dùng cùng mẫu cố định 100 hàm Big-Vul với nhãn CWE công bố. |
| I — Công cụ | 7/16 bài thực sự chạy Flawfinder, kể cả khi công cụ được dùng làm đối chứng. | Có Flawfinder không đồng nghĩa có cùng cấu hình, đơn vị hàm hoặc cách xử lý lỗi chạy. |
| C — Mốc so sánh | 0/16 bài khớp mốc so sánh của đề tài. | Chưa thấy bài lấy tỷ lệ từng nhóm CWE trong toàn bộ cùng mẫu làm mốc cho tập hàm không cảnh báo. |
| O — Kết quả | 2/16 bài gần yếu tố này: E01 (Hình 5–8) và E07 (Bảng 5) đối chiếu cảnh báo với hàm; E07 báo theo nhóm CWE và thống kê theo commit. | Không dùng tỷ lệ phát hiện, F1, tổng cảnh báo hoặc số commit có cảnh báo thay cho phân bố nhóm CWE trong tập hàm không cảnh báo. |

**Hai bài ưu tiên đối chiếu phản chứng:** E01 và E07, cùng đạt 3/4 Gần RQ và đều đến từ phễu chính OpenAlex. Cần kiểm lại đơn vị, mẫu số và cách gán nhóm CWE; chưa kết luận có hay không có phản chứng. Các hồ sơ `UNSURE` và preprint chưa được rà hết.

Xem [ma trận theo từng bài](rq-evidence-map.md#ma-trận-pico-cá-nhân) và [phát biểu GAP](gap-statement.md). Không tổng hợp số đo từ các bài có bộ dữ liệu, thiết kế hoặc đơn vị khác nhau thành một kết quả chung.
