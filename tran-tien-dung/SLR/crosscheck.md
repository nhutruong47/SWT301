# RBL-1 — Kiểm chéo sàng lọc và trích xuất

Đã đối chiếu mã hồ sơ và quyết định giữa ba tệp CSV, rồi đối chiếu ba dòng Evidence Table với hồ sơ V2 tương ứng. Kiểm chéo độc lập bởi thành viên thứ hai và xác nhận số liệu theo toàn văn vẫn đang chờ.

| Hạng mục | Kết quả đối chiếu nội bộ |
| --- | --- |
| Định danh và nguồn | [CSV đầu vào](search-data/01_all_records.csv) có 272 mã duy nhất, cùng tập mã với [CSV V1](search-data/02_after_screening_v1.csv). Có 260 hồ sơ Google Scholar, 6 backward và 6 forward. Cả 12 dòng snowballing có DOI seed của R030. |
| Hồ sơ sang V2 | [CSV V2](search-data/03_final_included.csv) chứa đúng 20 hồ sơ còn lại sau V1, gồm 13 từ Google Scholar và 7 từ snowballing. Các dòng khớp với CSV V1. |
| Quyết định V2 | Trong 20 hồ sơ có 8 `INCLUDE`, 4 `EXCLUDE`, 5 ô quyết định trống, 2 hồ sơ chưa có báo và 1 `Unsure`. Số `INCLUDE` khớp với [sơ đồ PRISMA](prisma-flow.md) và [nhật ký tìm kiếm](search-log.md). |
| Mức bao phủ trích xuất | [Evidence Table](evidence-table.md) có 3/8 bài `INCLUDE`. R030, R269 và R315 khớp mã, DOI và nhãn Gần RQ với hồ sơ V2. |

## Mục cần xác nhận

| Hồ sơ | Việc cần người đọc thứ hai đối chiếu |
| --- | --- |
| R030 | Đối chiếu Bảng VIII–IX và Hình 4. Ghi riêng kết quả CodeQL trên Juliet C/C++ và kết quả DeepDFA/LineVul trên Big-Vul. |
| R269 | Đối chiếu Bảng 3b và 8, gồm mô hình, bộ dữ liệu và mẫu số của các chỉ số. |
| R315 | Đối chiếu Bảng I và phần VI để xác nhận quần thể dùng khi tính recall. |
| R199 | Xác minh tình trạng xuất bản ở hội nghị hoặc tạp chí theo IC-T. Quyết định `INCLUDE` đang ở trạng thái tạm. |
| R007, R062, R090, R131, R199 | Hoàn tất năm dòng trích xuất còn thiếu trước khi tổng hợp cả tám bài. |

Người kiểm thứ hai cần ghi quyết định hoặc số liệu trích độc lập, kèm trang, bảng hoặc hình. Sau đó đối chiếu từng khác biệt và lưu quyết định thống nhất. Hiện chưa có dữ liệu để tính tỷ lệ đồng thuận.
