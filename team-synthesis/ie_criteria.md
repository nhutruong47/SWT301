# Tiêu chí nhận và loại tài liệu của nhóm

Ngày đối chiếu 16/12/2026. Bản tổng hợp để nhóm xác nhận, chưa thay thế nhật ký quyết định của từng thành viên. RQ, PICO và mức tính mới tham chiếu [RQ Validation](rq-validation.md).

## Phạm vi

Nghiên cứu đánh giá hoặc phát hiện lỗ hổng trong mã nguồn C/C++, có phân tích tĩnh/SAST ở phương pháp hoặc đối chứng. Paper có thể dùng benchmark hoặc công cụ khác Big-Vul và Flawfinder để cung cấp bằng chứng nền. Mức khớp PICO được chấm riêng theo [bản đồ bằng chứng](rq-evidence-map.md).

## Tiêu chí nhận

| Mã | Điều kiện | Bằng chứng cần lưu |
|---|---|---|
| IC-Y | Khoảng năm do nhóm khóa trước khi sàng lọc. Hiện chưa thống nhất toàn nhóm. | Semantic Scholar và truy vấn ACM dùng từ 2020; hồ sơ Như dùng 2015–2026. Ghi mốc từng nguồn và trình nhóm chọn phạm vi chung. |
| IC-L | Thân bài bằng tiếng Anh. | Ngôn ngữ toàn văn. |
| IC-T | Có bài hội nghị hoặc tạp chí đã xác minh. | DOI, tên nơi đăng, năm và phiên bản. Có thể đọc bản tác giả khớp bài công bố. Preprint độc lập cần ghi là nguồn kiểm tra bổ sung. |
| IC-P | Có dữ liệu hoặc đánh giá phát hiện lỗ hổng trên mã nguồn C/C++. | Tên dataset, ngôn ngữ, đơn vị hàm/tệp/commit và mục/trang. |
| IC-I | Phân tích tĩnh được dùng trong phương pháp hoặc làm đối chứng có đánh giá. | Công cụ/kỹ thuật và vai trò trong thực nghiệm. Việc chỉ nhắc tên ở Related Work chưa đủ. |
| IC-E | Có ít nhất một kết quả định lượng trong bảng hoặc hình. | Tên metric, số liệu, mẫu số, bảng/hình và trang PDF. |

## Tiêu chí loại

| Mã | Điều kiện | Cách ghi |
|---|---|---|
| EC-D | Trùng DOI hoặc cùng nghiên cứu đã xác minh. | Ghi ID giữ lại, ID bỏ, căn cứ đối chiếu và phiên bản được giữ. Đếm tại bước dedup. |
| EC-O | Ngoài nhiệm vụ phát hiện lỗ hổng mã nguồn. | Dẫn bằng chứng cho nhiệm vụ thực tế, xét trước IC-P/IC-I. |
| EC-S | Bài dưới 4 trang theo bản công bố đã xác minh. | Số trang, bỏ trang bìa do kho lưu trữ thêm. |
| EC-N | Không có đánh giá thực nghiệm đáp ứng phạm vi. | Mục/trang toàn văn. Bài survey có thể làm nền hoặc seed, vai trò phải ghi riêng. |
| EC-A | Không lấy được toàn văn sau khi hoàn tất kế hoạch truy xuất. | Nhật ký các cách đã thử và ngày thử. Một lỗi HTTP hoặc một paywall chưa đủ để gán mã. |

## Thứ tự áp dụng

Vòng 1 xét IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I từ tiêu đề, abstract và metadata. Vòng 2 kiểm lại các tiêu chí đó rồi IC-E → EC-S → EC-N bằng toàn văn. Một quyết định EXCLUDE dùng một mã chính đầu tiên có bằng chứng. INCLUDE để trống reason. UNSURE ghi mã chưa rõ kèm dấu hỏi, giữ tới khi có căn cứ.

Thiếu abstract, DOI hoặc PDF không tự xác nhận rằng bài sai phạm vi. Ghi riêng trạng thái truy xuất; hồ sơ chưa được đọc toàn văn không được đưa vào evidence như một nghiên cứu đã thẩm định.

## Khác biệt còn phải thống nhất

| Vấn đề | Hồ sơ hiện có | Việc cần làm |
|---|---|---|
| Khoảng năm | Thuận/ACM từ 2020, Như từ 2015. | Nhóm chốt khoảng năm và ghi amendment nếu cần rà lại. |
| Preprint | Dương tìm arXiv, một số bài chưa có quyết định toàn văn; các nguồn khác yêu cầu nơi đăng. | Tách nguồn kiểm tra tính mới với tập included của SLR. |
| Survey và thực nghiệm sơ cấp | Một số nguồn cho phép survey có dữ liệu, nguồn khác yêu cầu thực nghiệm sơ cấp. | Khóa vai trò survey trước khi tính lại số included chung. |
| Số included | PRISMA lịch sử và inventory hiện hành chưa khớp. | Đối chiếu ID/DOI, quyết định và source; 29 hàng evidence là tập đã trích, chưa đại diện toàn bộ phễu. |

Tiêu chí này ghi rõ điểm chưa khóa để nhóm giải quyết, không áp hồi tố một khoảng năm chưa được thống nhất. Quy trình xử lý nằm trong [review-protocol.md](review-protocol.md).
