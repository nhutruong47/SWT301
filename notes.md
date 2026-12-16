# Quyết định kỹ thuật và nhật ký lỗi

## Mốc hiện tại

Ngày 16/12/2026, đã pull `main` tại commit `a0e9054`. Nhánh làm việc `feature/repository-deliverables`. PR #24 đã được merge và cung cấp RQ Validation, bốn gap, proposal Việt/Anh cùng các hồ sơ hỗ trợ.

## Quyết định

| ID | Quyết định | Căn cứ và tác động |
|---|---|---|
| D01 | Giữ các đường dẫn thành viên hiện hành và lập bảng ánh xạ. | Bổ sung hồ sơ còn thiếu theo yêu cầu; tránh nhân đôi corpus hoặc đổi các liên kết lịch sử. |
| D02 | Đã nhận bộ IC/EC gốc của nhóm ngày 16/12/2026 và đồng bộ tài liệu theo workbook. | IC-Y từ 2020; IC-T loại preprint chưa xuất bản; EC-N không tự loại review/SLR có đánh giá. Các nguồn dùng mốc khác cần rà tuân thủ, không còn ghi tiêu chí gốc chưa thống nhất. |
| D03 | Thiết kế thực nghiệm bám Flawfinder 2.0.20. | Proposal hiện tại dùng phân tích tĩnh, không gọi model API. Tên `*_llm_output.csv`/`*_api_log.txt` được giữ theo cây mẫu và mô tả ý nghĩa trong results/README.md. |
| D04 | Dữ liệu và kết quả chưa có được tạo dưới dạng schema, không điền số thực nghiệm chính. | Chưa có manifest 100 hàm, nhãn audit độc lập hoặc phê duyệt thiết kế. Header CSV và notebook chưa chạy được ghi rõ là khung. |
| D05 | Dữ liệu raw phải có nguồn, revision, hash và license. | Nguồn gốc Big-Vul và bản sao Hugging Face của pilot là hai provenance khác nhau; cần khóa snapshot mới trước khi lấy mẫu chính. |
| D06 | Script chỉ phân tích tĩnh, lưu stdout/stderr và tách chạy lỗi khỏi 0 cảnh báo. | Mỗi input phải có hash khớp manifest; công cụ chạy lỗi không được đưa vào tập 0 cảnh báo. |
| D07 | Không tạo slide trong lần bổ sung này. | Người dùng đã yêu cầu bỏ slide. Thư mục presentation ghi lại trạng thái và tên đầu ra khi có yêu cầu mới. |
| D08 | Chưa xuất figure hoặc PDF paper cuối khi chưa có dữ liệu chính. | LaTeX là bản khung; notebooks không có output thực nghiệm. Báo cáo cấu trúc phân biệt hiện vật, template và đầu ra chưa tạo. |

## Nhật ký lỗi và điểm cần xử lý

| Mốc | Quan sát | Xử lý và trạng thái |
|---|---|---|
| 16/12/2026, rà cấu trúc | Ba file tiêu chí, protocol và authorship chung còn thiếu. | Đã bổ sung bản có căn cứ và ghi các xác nhận còn thiếu. |
| 16/12/2026, rà cá nhân | IEEE dùng tệp TSV với đuôi .csv và dòng trống đầu; arXiv chưa có cột source/seed chuẩn. | Script audit nhận diện delimiter và báo cột thiếu. Giữ dữ liệu gốc để nhóm sửa có truy vết. |
| 16/12/2026, rà RBL-1 | Một số papers/ chỉ có danh mục/URL, không có PDF trong repo; Thuận dùng ZIP, Dần dùng paper/paper/. | Báo đúng dạng hiện vật, không đánh đồng URL với PDF đã tải. |
| 16/12/2026, kiểm số liệu | PRISMA lịch sử chưa khớp inventory mới, có hồ sơ dùng mốc năm khác IC-Y gốc từ 2020. | Đã xác định tiêu chí gốc; cần rà các quyết định và đối chiếu ID/DOI trước khi chốt tổng. |

Các lượt chạy mới phải thêm command, môi trường, split, manifest/hash, run_id, output, lỗi và quyết định xử lý. [Báo cáo cấu trúc](team-synthesis/repository-status.md) được sinh từ audit của repo.

## Bổ sung nguồn gốc IC/EC ngày 16/12/2026

Workbook nguyên trạng được lưu trong team-synthesis/inputs/ kèm trích ô và SHA-256. Ô B3 ghi SP27-W3-07, Accuracy Flawfinder so với Cppcheck trên 50 cặp trước/sau sửa. Draft CWE hiện tại khác thiết kế đó; hồ sơ chưa có amendment để xác nhận đổi. Xem [biên bản đối chiếu](team-synthesis/ic-ec-source-note.md). Chưa đổi hướng nghiên cứu hoặc ghi nhận sàng lọc lại khi chưa thực hiện.

## Kiểm tra phần bổ sung ngày 16/12/2026

- Python 3.12, Flawfinder 2.0.20. Cả 16 kiểm thử unit/integration đã đạt. Có kiểm input đổi hash, timeout, CSV sai schema, mẫu số Δ và pipeline trên mã tổng hợp trong thư mục tạm.
- Test môi trường trả mode=synthetic_environment_smoke, không gọi API hoặc ghi kết quả nghiên cứu. Manifest CSV rỗng được runner từ chối trước khi tạo log thực nghiệm.
- Hai hình tổng hợp dùng kiểm thử riêng được xuất và kiểm metadata 300 DPI với Matplotlib 3.11.2. Metadata lưu hash summary và phiên bản thư viện. Không đưa các hình thử vào figures/ của nghiên cứu.
- Khung LaTeX biên dịch thành công bằng Tectonic, bản xem trước 3 trang đã được rà bố cục. PDF xem trước lưu nội bộ ngoài checkout, chưa phải paper_final.pdf.
- Đã kiểm liên kết nội bộ, số cột bảng Markdown, cú pháp Python/notebook và trạng thái notebook chưa chạy. CSV data/results mới chỉ có header; dữ liệu cá nhân đã theo dõi trong Git giữ nguyên.
