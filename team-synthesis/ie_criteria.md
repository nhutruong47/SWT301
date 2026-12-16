# Tiêu chí nhận và loại tài liệu gốc của nhóm

Cập nhật ngày 16/12/2026 theo workbook người dùng xác nhận là IC/EC ban đầu của nhóm. Nguồn là [workbook gốc](inputs/IC_EC_Giai_thich_va_danh_gia_20261209.xlsx), sheet **1. Giải thích IC-EC & Ví dụ**, vùng **B19:J29**. Các định nghĩa dưới đây giữ nguyên văn cột D. Không còn xem mốc năm hay quy tắc preprint/survey là tiêu chí chưa thống nhất.

## Bộ 11 tiêu chí gốc

| Mã | Định nghĩa nguyên văn từ workbook | Ô nguồn |
|---|---|---|
| EC-D | Bản ghi trùng DOI/thông tin thư mục hoặc hai báo cáo công bố cùng một nghiên cứu đã xác minh (bản hội nghị mở rộng thành bản tạp chí thì giữ bản tạp chí, không tự kết luận trùng chỉ vì tiêu đề giống). | D19 |
| IC-Y | Nghiên cứu được công bố chính thức từ năm 2020 trở đi. Tính theo năm công bố thật của nghiên cứu, không dùng năm cập nhật chỉ mục/E-Publication trên ACM để biến bài 2019 thành 2020. | D20 |
| IC-L | Thân bài báo khoa học được viết bằng tiếng Anh. | D21 |
| IC-T | Đã xuất bản tại conference hoặc journal có phản biện. Loại blog, thesis/luận văn và preprint chưa xuất bản. Cho phép đọc bản thảo tác giả (author copy/arXiv) khi đối chiếu khớp bài đã công bố. | D22 |
| EC-O | Chỉ nghiên cứu hiệu năng, định dạng mã, phát hiện mã độc/backdoor/Trojan, dịch mã, sửa lỗi/vá lỗi từ lỗi đã biết, dịch ngược hoặc nhiệm vụ ngoài phát hiện lỗ hổng mã nguồn theo RQ. Bài kết hợp nhiều kỹ thuật vẫn xét nếu có đánh giá riêng phần phát hiện lỗ hổng. | D23 |
| IC-P | Liên quan đến phát hiện lỗ hổng bảo mật trong MÃ NGUỒN C/C++. Phải xác minh ngôn ngữ dữ liệu đầu vào thực tế. Không coi việc công cụ được viết bằng C/C++ hay chỉ phân tích mã nhị phân/assembly (binary/x86) là mã nguồn C/C++. | D24 |
| IC-I | Sử dụng hoặc đánh giá static analysis, SAST, Flawfinder, Cppcheck hoặc kỹ thuật phân tích tĩnh liên quan trong phương pháp đề xuất hoặc làm baseline thực sự được chạy/đánh giá. Chỉ nhắc tên trong Related Work là chưa đủ. | D25 |
| IC-E | Có ít nhất một con số kết quả thực nghiệm trình bày trong Table hoặc Figure của bài toàn văn. Không lấy con số chỉ viết trong Abstract hoặc đoạn văn xuôi (prose) để kết luận đạt IC-E. | D26 |
| EC-S | Bài báo có độ dài dưới 4 trang nội dung công bố. Phải ghi rõ phiên bản PDF đã đếm và tách riêng trang bìa của kho lưu trữ (repository cover page) khỏi số trang thực của bài. | D27 |
| EC-N | Bài báo không có thực nghiệm đánh giá (ví dụ vision paper, position paper thuần túy, tutorial). Không tự động loại mọi bài review/SLR theo EC-N nếu bài có dữ liệu đánh giá thực tế; xét đúng bản chất nội dung. | D28 |
| EC-A | Không lấy được toàn văn sau khi đã thực hiện đầy đủ 4 nhóm cách ở Bước 5 (Unpaywall, bản mở Scholar/S2/arXiv/CORE/trang tác giả, các kênh cô hướng dẫn, và liên hệ tác giả qua ResearchGate/email chờ hết ngày 4). Hiện CHƯA ÁP EC-A cho bất kỳ bài nào. | D29 |

## Áp dụng theo vòng

- Trước vòng 1, bỏ trùng bản ghi có truy vết. Kiểm lại EC-D ở vòng 2 khi toàn văn chứng minh các báo cáo cùng nghiên cứu.
- Vòng 1 xét **IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I**. Không dùng IC-E, EC-S hay EC-N để loại ở vòng 1.
- Vòng 2 kiểm lại sáu tiêu chí trên, rồi **IC-E → EC-S → EC-N**. Chỉ gán EC-A sau khi đủ quy trình và mốc chờ được quy định.
- EXCLUDE ghi đúng một mã chính đầu tiên, kèm diễn giải “Không đạt IC-…” hoặc “Gặp EC-…” và bằng chứng cụ thể. Các tiêu chí phía sau ghi chưa xét sau mã loại chính.
- INCLUDE vòng 1 cho phép chuyển sang đọc toàn văn. Thiếu abstract, chưa rõ ngôn ngữ dữ liệu hoặc chưa xác minh phiên bản được giữ Unsure khi đã xem nhưng chưa đủ căn cứ.
- **Chưa đánh giá, chờ toàn văn** là trạng thái riêng của bài chưa được đọc. Không gộp thành Unsure và không tự loại theo EC-A.

Nguồn quy tắc là D7:D13, F19:I29. Những con số 393 bản ghi, 372 dòng trùng hoặc số đã sàng lọc trong workbook thuộc snapshot ACM của tài liệu ngày 09/12/2026, không thay thế số hiện hành của từng thành viên hay PRISMA nhóm.

## Phạm vi bằng chứng và nguồn gốc RQ

IC-P yêu cầu thực nghiệm trên mã nguồn C/C++; IC-I yêu cầu thực sự sử dụng/đánh giá phân tích tĩnh. Một bài không cần dùng đúng Big-Vul hoặc cả hai công cụ mục tiêu mới được dùng làm nền nếu vẫn đạt đủ bộ tiêu chí. near_rq/PICO được ghi riêng.

Ô B3 ghi thẻ **SP27-W3-07** với thiết kế ban đầu về **Classification Accuracy của Flawfinder và Cppcheck trên 100 trường hợp, gồm 50 cặp trước/sau sửa**. Proposal hiện có về phân bố CWE là một thiết kế khác. [Biên bản đối chiếu nguồn](ic-ec-source-note.md) ghi rõ khác biệt và ảnh hưởng; bộ IC/EC không tự xác nhận đã có amendment đổi RQ.

## Cách xử lý hồ sơ đang lệch tiêu chí gốc

| Điểm phát hiện | Xử lý theo bộ gốc |
|---|---|
| Nguồn từng dùng mốc 2015 | Rà các bài trước 2020 theo IC-Y. Giữ log và quyết định cũ để truy vết. |
| Preprint chưa có xuất bản | Không đạt IC-T. Bản tác giả khớp bài conference/journal đã xuất bản được đọc và phải ghi phiên bản. |
| Review/SLR | Không tự loại theo EC-N chỉ vì là review/SLR. Kiểm đánh giá thực tế và các IC còn lại. |
| Bảng evidence 29 hàng | Là tập đã trích, chưa tự chứng nhận 29 bài đều đạt IC/EC gốc. Có E14 năm 2019 cần xử lý theo IC-Y. |
| PRISMA lịch sử | Tính lại theo ID/DOI và quyết định có căn cứ sau khi rà lệch chuẩn, không lấy số ACM trong workbook thay cho tổng nhóm. |

Quy trình vận hành nằm trong [review-protocol.md](review-protocol.md). [Bản trích ô nguồn có SHA-256](validation-support/ic-ec-original-source.json) giúp đối chiếu nguyên văn mà không sửa workbook gốc.
