# Tiêu chí chọn và loại bài (IC/EC)

Phạm vi là nghiên cứu về phát hiện lỗ hổng bảo mật trong mã nguồn C/C++ có sử dụng hoặc đánh giá phân tích tĩnh. Áp dụng bộ tiêu chí đã dùng trong hai vòng sàng lọc của hồ sơ Semantic Scholar. [Search Log](search-log.md) · [PRISMA](prisma-flow.md)

| Mã | Điều kiện | Bằng chứng dùng để quyết định |
| --- | --- | --- |
| IC-Y | Công bố từ năm **2020**. | Dùng năm công bố chính thức trên bài hoặc kỷ yếu. |
| IC-L | Thân bài viết bằng **tiếng Anh**. | Kiểm tiêu đề và tóm tắt ở vòng 1, xác nhận ngôn ngữ thân bài ở vòng 2. |
| IC-T | Bài đã đăng ở hội nghị hoặc tạp chí có phản biện. | Kiểm nơi công bố qua DOI hoặc hồ sơ nhà xuất bản. Có thể đọc bản tác giả nếu đối chiếu được với bản đã công bố. Preprint đứng riêng, blog và luận văn trượt tiêu chí. |
| EC-O | Nhiệm vụ nằm ngoài phát hiện lỗ hổng mã nguồn. | Loại bài chỉ phát hiện mã độc, chỉ vá lỗi đã biết, chỉ đo hiệu năng hoặc chỉ chấm mức độ nghiêm trọng. Giữ để xét tiếp nếu bài có đánh giá riêng nhiệm vụ phát hiện lỗ hổng. |
| IC-P | Đối tượng đánh giá là lỗ hổng bảo mật trong **mã nguồn C hoặc C++**. | Kiểm ngôn ngữ của dữ liệu thực nghiệm. Việc công cụ được viết bằng C/C++ hoặc chỉ nhận mã nhị phân, bytecode hay assembly chưa đáp ứng tiêu chí. |
| IC-I | Phân tích tĩnh được dùng trong phương pháp hoặc là đối chứng có kết quả thực nghiệm. | Xác nhận vai trò của SAST, Flawfinder, Cppcheck hoặc phương pháp tĩnh tương đương. Đề cập công cụ trong tổng quan chưa đủ bằng chứng. |
| IC-E | Có ít nhất một kết quả thực nghiệm định lượng trong **bảng hoặc hình** của toàn văn. | Ghi vị trí bảng hoặc hình và trang PDF. Số liệu chỉ xuất hiện trong tóm tắt hoặc văn xuôi chưa đủ để xác nhận IC-E. |
| EC-S | Bản công bố dài **dưới 4 trang**. | Đếm trang bài báo theo bản đã xác minh và bỏ trang bìa do kho lưu trữ thêm. |
| EC-N | Bài **không có đánh giá thực nghiệm**. | Xác nhận từ toàn văn. Bài tổng quan có dữ liệu đánh giá vẫn được xét theo nội dung. |
| EC-D | Trùng bản ghi hoặc cùng nghiên cứu đã xác minh. | Đối chiếu DOI hoặc tiêu đề, tác giả và năm. Với bản hội nghị và bản tạp chí mở rộng cùng nghiên cứu, giữ bản có bằng chứng đầy đủ hơn và ghi ID được giữ. |
| EC-A | Không truy xuất được toàn văn sau khi hoàn tất quy trình và hết mốc chờ. | Cần nhật ký theo DOI ghi các cách đã thử, ngày thử và tình trạng liên hệ. Hồ sơ này chưa gán EC-A cho bài nào. |

## Áp dụng theo vòng

- **Bỏ trùng** trước vòng 1 bằng EC-D. Tính riêng số bỏ trùng trong PRISMA và giữ `record_id` của bản được chọn.
- **Vòng 1** xét tiêu đề, tóm tắt và metadata theo thứ tự IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I. Chuyển INCLUDE và Unsure sang bước tìm toàn văn. Thiếu tóm tắt hoặc thiếu căn cứ về phương pháp là lý do giữ Unsure khi chưa có tiêu chí loại đã xác minh.
- **Vòng 2** đọc toàn văn, kiểm lại sáu tiêu chí trên, rồi xét IC-E → EC-S → EC-N. EXCLUDE ghi đúng một mã chính theo thứ tự. Unsure ghi tiêu chí chưa xác minh kèm dấu hỏi. INCLUDE để trống mã lý do.
- **Thiếu toàn văn** được ghi ở bước truy xuất trong phễu PRISMA. Có 23 hồ sơ bị loại khỏi tập tổng hợp ở mốc chốt vì chưa lấy được toàn văn. Bảng vòng 2 giữ trạng thái truy xuất và quyết định tổng hợp cho từng hồ sơ.

[CSV vòng 1](02_after_screening_v1.csv) · [CSV vòng 2](03_final_included.csv)
