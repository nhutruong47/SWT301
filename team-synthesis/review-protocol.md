# Quy trình review và tổng hợp bằng chứng

Phiên bản 0.1, ngày 16/12/2026. Đây là quy trình hợp nhất được đề xuất sau khi đối chiếu các hồ sơ đang có. Những bước cần người đọc độc lập vẫn cần biên bản thực hiện.

## 1. Khóa phạm vi và phiên bản

Áp dụng [IC/EC gốc](ie_criteria.md) từ workbook nhóm cung cấp, với năm công bố từ 2020, loại preprint chưa xuất bản và không tự loại review/SLR có đánh giá thực tế. Rà lại các hồ sơ đã dùng mốc hoặc quy tắc khác. [Đối chiếu nguồn và RQ](ic-ec-source-note.md) ghi thiết kế Accuracy hai công cụ ở B3, khác draft RQ CWE hiện có. Ghi ngày, người xác nhận và Git commit làm mốc. Nội dung RQ, metric và threshold ở [proposal](proposal.md) đang chờ phê duyệt; mọi thay đổi sau phê duyệt phải có amendment.

## 2. Tìm kiếm và provenance

Mỗi thành viên lưu truy vấn nguyên văn, nguồn, bộ lọc, ngày/giờ tìm, số kết quả đã xem, giới hạn trang và lỗi truy cập trong search-log cá nhân. API có rate limit phải dùng giãn cách và backoff theo Retry-After. Không bỏ câu truy vấn lỗi khỏi nhật ký.

Mỗi record có ID ổn định. `source=search`, `snowball-back` hoặc `snowball-fwd`; nhánh snowball ghi DOI seed và hướng. Cột database/nguồn tìm cụ thể giữ riêng. Tên cột lịch sử khác chuẩn phải có bảng ánh xạ, tránh tự suy ra các giá trị không có trong nguồn.

## 3. Bỏ trùng

Chuẩn hóa DOI bằng cách bỏ tiền tố URL, trim và so không phân biệt hoa/thường. DOI thiếu thì đối chiếu tiêu đề, tác giả và năm. Giữ một phiên bản đủ bằng chứng nhất của cùng nghiên cứu, lưu quan hệ ID bỏ → ID giữ với mã EC-D. Giữ nguyên hồ sơ gốc; dữ liệu nhóm cần truy vết được về từng nguồn.

## 4. Hai vòng sàng lọc

Áp thứ tự trong [IC/EC](ie_criteria.md). Vòng 1 đọc tiêu đề/abstract/metadata, vòng 2 đọc toàn văn cho các bài INCLUDE/UNSURE của vòng 1. Không tự chuyển UNSURE thành EXCLUDE do thiếu thông tin. Ghi một mã loại chính, dẫn bằng chứng và lưu quyết định cũ khi sửa.

Mỗi nguồn có 01_all_records.csv → 02_after_screening_v1.csv → 03_final_included.csv. Các cột cũ và ID phải giữ xuyên suốt. Thiếu toàn văn được theo dõi ở bước truy xuất trong PRISMA, tách khỏi các bài đã đọc rồi loại.

## 5. Kiểm chéo độc lập

Chọn ngẫu nhiên khoảng 20% vòng 1, lấy cả bài nhận và loại, làm tròn lên và lưu seed cùng danh sách ID trước khi gửi người thứ hai. Người thứ hai ghi quyết định trước khi xem kết quả người thứ nhất. Báo N, số đồng thuận, số bất đồng và cách giải quyết. Người thứ ba/PL xử lý bất đồng chưa thống nhất.

Kiểm trích xuất là một việc riêng. Lấy khoảng 20% các bài đã trích, đối chiếu từng trường với PDF, ghi số ô kiểm và số ô lệch. Biên bản phải phân biệt hai việc này. Không suy ra có kiểm độc lập chỉ từ việc đã có file `crosscheck.md`. Người kiểm và người được kiểm do nhóm phân công, chưa gán tên khi chưa có xác nhận.

## 6. Trích xuất và đánh giá

Mỗi nghiên cứu có một hàng với Tool/LLM, Dataset, Metric, Đối chứng, Kết quả có số và mẫu số, Code/Data, Hạn chế, PICO và Tin cậy. Số liệu giữ đúng đơn vị hàm/tệp/dòng/commit. Ghi mục/trang/bảng/hình. Lời hạn chế nguyên văn cần trích ngắn và đúng nguồn.

Các cổng P1–P5 của RBL-2 gồm ít nhất 12 paper included, Tool có dữ liệu ít nhất 90%, Kết quả có số ít nhất 50%, Hạn chế có dữ liệu ít nhất 50%, Metric có tên cụ thể. Đạt các cổng này chưa xác nhận xong toàn bộ PRISMA. Bảng nhóm hiện có 29 nghiên cứu đã trích.

## 7. Snowballing

Mỗi người chọn một seed đã INCLUDE vòng 2, ghi `near_rq`, lý do chọn, citation/năm và bộ lọc. Lướt cả References và Citations đúng một lượt, lưu số đã lướt, số thêm vào 01 và số included cuối. Paper mới đi qua cùng hai vòng, dedup xuyên nguồn trước khi tính vào số chung. Giữ log lịch sử của từng người.

## 8. Gộp, gap và RQ

Gộp theo nghiên cứu duy nhất, giữ danh sách nguồn đóng góp. PICO chấm theo từng paper và cùng định nghĩa ở [rq-evidence-map.md](rq-evidence-map.md), không cộng yếu tố từ nhiều paper để tạo một bản khớp giả. Các điểm cũ trong evidence là lịch sử và không thay ma trận đã chuẩn hóa.

Đếm hạn chế theo nhóm tác giả độc lập, kiểm xem đã có paper khác giải quyết cùng bài toán/metric chưa, ghi mức mạnh/yếu và phạm vi tìm kiếm. [Bốn gap](gap-proposals.md) và [RQ Validation](rq-validation.md) ghi rõ các điểm chưa đủ căn cứ. Không dùng số lượng paper nhắc vấn đề để khẳng định tính mới tuyệt đối.

## 9. PRISMA và hồ sơ chưa hoàn tất

Mỗi nguồn đối chiếu các phép trừ theo ID trước khi gộp. Nhánh search và snowball được trình bày riêng. Sau dedup nhóm, một nghiên cứu chỉ được tính một lần. PRISMA lịch sử chưa hòa giải được giữ kèm trạng thái và không thay bằng số ước tính mới.

## 10. Phê duyệt và lưu dấu

Mỗi thay đổi có tác giả, thời điểm, lý do, ID/path liên quan và commit. Dùng branch `feature/`, tiêu đề commit theo README và PR để review. [Authorship](authorship.md) ghi nguồn đóng góp có bằng chứng, [notes.md](../notes.md) lưu quyết định kỹ thuật và lỗi phát sinh. Báo cáo cấu trúc ở [repository-status.md](repository-status.md) chỉ phản ánh hiện vật và trạng thái, không chứng nhận các bước con người chưa thực hiện.
