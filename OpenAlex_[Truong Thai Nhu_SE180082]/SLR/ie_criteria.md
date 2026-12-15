# Tiêu chí nhận và loại tài liệu

**Nguồn tìm chính:** OpenAlex

**RQ:** Trong mẫu cố định 100 hàm C/C++ dễ bị tổn thương từ Big-Vul, tỷ lệ của từng nhóm CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo khác thế nào so với tỷ lệ tương ứng trên toàn bộ cùng mẫu, theo nhãn CWE công bố?

## Tiêu chí nhận (IC)

| Mã | Tiêu chí |
|---|---|
| IC-L | Bài viết bằng tiếng Anh. |
| IC-T | Bài công bố ở hội nghị hoặc tạp chí. Preprint, luận án hoặc báo cáo kỹ thuật không tự đáp ứng điều kiện xuất bản. Bản tác giả hoặc chương luận án chỉ dùng để đối chiếu với một bài hội nghị/tạp chí đã xác minh, không tính thành một nghiên cứu khác. |
| IC-E | Có ít nhất một kết quả định lượng trong bảng hoặc hình. |
| IC-Y | Năm xuất bản từ 2015 đến 2026, tính cả hai đầu. |
| IC-P | Có nghiên cứu phát hiện hoặc đánh giá lỗ hổng bảo mật trên mã nguồn hoặc bộ dữ liệu lỗ hổng C/C++. |
| IC-I | Có sử dụng, đánh giá hoặc cải tiến phân tích tĩnh/SAST làm phương pháp, đối chứng hoặc thành phần. Không bắt buộc bài phải dùng Flawfinder hay Big-Vul để được nhận. |

## Tiêu chí loại (EC)

| Mã | Tiêu chí |
|---|---|
| EC-D | Bản ghi trùng hoặc các phiên bản đã xác nhận của cùng nghiên cứu; ưu tiên bản đã xuất bản đủ thông tin và lưu dấu đối chiếu. |
| EC-A | Không lấy được toàn văn sau các bước truy xuất phù hợp. Không kết luận EC-A chỉ vì một nguồn lỗi hoặc việc tìm còn dang dở. |
| EC-S | Dưới 4 trang, chỉ có tóm tắt hoặc poster. |
| EC-N | Không có thực nghiệm sơ cấp. |
| EC-O | Ngoài phạm vi lỗ hổng C/C++ bằng phân tích tĩnh/SAST. |

## Cách áp dụng và giới hạn

- Vòng 1 rà tiêu đề/tóm tắt; giữ `UNSURE` nếu chưa đủ căn cứ. Vòng 2 chốt từ thông tin xuất bản và bằng chứng phù hợp; có PDF không tự thành `INCLUDE` và có link không đồng nghĩa đã đọc.
- Vòng 1 của phễu OpenAlex giữ nhãn lịch sử và chưa được rà lại toàn bộ theo RQ hiện tại. Không trình bày đây là lần chạy lại. Xem [Search Log](search-log.md), [CSV vòng 1](02_after_screening_v1.csv) và [CSV vòng 2](03_final_included.csv).
- `near_rq` và Tin cậy dùng để đọc bằng chứng, không thay quyết định IC/EC. Các hồ sơ chưa chốt nằm riêng trong [PRISMA tạm](prisma-flow.md).
