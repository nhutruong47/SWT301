# Đối chiếu IC/EC và đề tài trong workbook gốc

Ngày nhận và kiểm 16/12/2026. Người dùng xác nhận đây là bộ IC/EC ban đầu của nhóm. Nguồn [workbook](inputs/IC_EC_Giai_thich_va_danh_gia_20261209.xlsx), sheet **1. Giải thích IC-EC & Ví dụ**.

## Những điểm được xác định lại

| Nội dung | Căn cứ | Kết luận |
|---|---|---|
| Khoảng năm | D20, F20 | Công bố chính thức từ 2020; năm cập nhật chỉ mục không thay năm công bố gốc. |
| Loại công bố | D22 | Conference/journal có phản biện; preprint độc lập chưa xuất bản không đạt; được đọc author copy khớp bài công bố. |
| Review/SLR | D28 | Không tự loại mọi review/SLR theo EC-N khi có dữ liệu đánh giá thực tế. |
| Bằng chứng định lượng | D26 | Cần số thực nghiệm trong Table/Figure, không chỉ Abstract/prose. |
| Thiếu toàn văn | D12, D29 | Chưa đánh giá/chờ toàn văn khác Unsure; EC-A cần đủ quy trình và hết mốc chờ. |

Các phát biểu trước đây rằng tiêu chí năm hoặc vai trò preprint/survey chưa thống nhất được thay bằng các định nghĩa gốc này. Sai khác trong hồ sơ cá nhân là việc cần rà tuân thủ, không phải bằng chứng nhóm chưa có tiêu chí ban đầu.

## Đề tài được ghi tại B3

> Đề tài (Thẻ SP27-W3-07): So sánh độ chính xác phân loại (Classification Accuracy) của Flawfinder và Cppcheck trên 100 trường hợp hàm C/C++ cố định từ Big-Vul (50 cặp trước/sau sửa: 50 hàm trước sửa dùng nhãn vul=1 gốc của Big-Vul; 50 hàm sau sửa dùng analysis_label=0 với label_origin=derived_post_fix). Nguồn tìm kiếm được phân công: ACM Digital Library (ACM Full-Text Collection).

| Yếu tố | Thiết kế gốc theo B3 | Draft proposal CWE hiện có |
|---|---|---|
| P | 100 trường hợp từ 50 cặp trước/sau sửa, 50 hàm vul=1 và 50 hàm sau sửa có analysis_label=0, label_origin=derived_post_fix. | 100 hàm có nhãn lỗ hổng, không có nhánh 50 hàm sau sửa tương ứng. |
| I | Flawfinder. | Flawfinder. |
| C | Cppcheck trên cùng các trường hợp. | Phân bố CWE của toàn bộ cùng mẫu. |
| O | Classification Accuracy. | Chênh lệch tỷ trọng CWE theo điểm phần trăm trong tập 0 cảnh báo. |

Đây là khác biệt ở P, C và O. Workbook xác định nguồn gốc đề tài, còn bộ hồ sơ nhận chưa có amendment xác nhận chuyển sang RQ CWE. Không tự thay toàn bộ RQ, gap, metric, threshold hoặc pipeline dựa vào việc vừa nhận workbook.

Bốn gap, rq-check tổng hợp và các thiết kế thực nghiệm hiện có cần được đọc như đề xuất theo nhánh RQ CWE. Khi nhóm xác nhận giữ thiết kế gốc hay đã có đổi RQ được duyệt, đồng bộ PICO, phản chứng, gap, sample và metric theo đúng thiết kế đó. Đây là việc xác định phiên bản nghiên cứu, không phải lý do để bịa kết quả hoặc sửa lùi log.

## Phần chưa được thực hiện trong lượt đồng bộ IC/EC

Chưa chạy lại sàng lọc toàn bộ corpus, chưa sửa hàng loạt CSV cá nhân, chưa xác nhận lại số included chung và chưa đổi nội dung thực nghiệm sang Accuracy hai công cụ. Các số cũ được giữ với trạng thái lịch sử; [báo cáo cấu trúc](repository-status.md) theo dõi các việc này.

**SHA-256 workbook** c649913da45760efbaeb2abedd6d48eea716a8b961babffb914251a2a96954d3
