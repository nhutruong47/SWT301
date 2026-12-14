# Kiểm chéo độc lập

| Phần việc | Mẫu | Trạng thái |
| --- | --- | --- |
| Chấm mù V1 | [79/393 hồ sơ ACM](crosscheck/round1-blind.csv), mẫu đã lập với seed `30220261208`. | Chờ người kiểm thứ hai. |
| Hiệu chỉnh cách trích | [3 bài ACM-000014, ACM-000361 và ACM-000369](crosscheck/calibration-blind.csv). | Chờ người kiểm thứ hai điền bảng độc lập. |
| Kiểm chéo Evidence Table | [17/82 bài](crosscheck/evidence-blind.csv), lấy đủ 20% làm tròn lên. Ưu tiên ACM-000369, SB-0129, SB-0202 có ba thành phần PICO, rồi chọn ngẫu nhiên 14 bài còn lại với seed `30220261214`. | Chờ người kiểm thứ hai. |

Gửi từng mẫu mù cho người kiểm. Với V1, dùng cùng [tiêu chí IC/EC](screening-criteria.md), ghi `INCLUDE`, `EXCLUDE` hoặc `Unsure`, lý do, người kiểm và ngày. Với trích xuất, ghi giá trị, đơn vị và Table/Figure hoặc trang nguồn vào mẫu. Giữ phần đánh giá đầu tiên riêng cho đến khi người kiểm nộp kết quả.

Bảng Evidence hiện là bản trích xuất lần đầu. Sau khi có kết quả độc lập, đối chiếu ba bài hiệu chỉnh trước khi chốt cách trích và hoàn thiện các hàng còn thiếu. Tính tỷ lệ đồng thuận V1 theo số hồ sơ có cùng quyết định chia số hồ sơ cả hai đã chấm. Với Evidence Table, nếu hơn 10% số ô kiểm bị lệch, trích lại bảng theo cách ghi đã thống nhất.

Đánh giá độ tin cậy dựa trên bốn câu về thiết kế và số lượt, tập dữ liệu và cỡ mẫu, đối chứng, và định nghĩa chỉ số cùng cách đo. Từ 3 đến 4 câu đạt là Cao, 2 là Vừa, 0 đến 1 là Thấp. Khi dữ kiện chưa xác minh còn có thể làm đổi mức, giữ trạng thái Chờ chốt. [Bảng đánh giá lần đầu](quality-appraisal.csv)

| Mã bài | Ô hoặc tiêu chí | Giá trị người 1 | Giá trị người 2 | Cách thống nhất | Người kiểm và ngày |
| --- | --- | --- | --- | --- | --- |
| Chờ kết quả độc lập | | | | | |
