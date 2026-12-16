# Tình trạng cấu trúc hồ sơ nghiên cứu

Ngày kiểm 16/12/2026. Sinh bằng scripts/audit_repository.py trên checkout hiện tại. Số hàng CSV là inventory hiện vật, không phải số included đã dedup chung. Có file template không đồng nghĩa hoàn thành học phần.

## Hồ sơ từng thành viên

| Thành viên và đường dẫn hiện hành | Hàng 01 / 03 | Cột chuẩn còn thiếu ở 01 | PDF lưu trong repo | Crosscheck |
|---|---|---|---|---|
| [Tống Vỹ Thuận](../SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/) | 353 / 96 | Đủ tên cột, chưa xác minh mọi ô | 0 PDF trực tiếp, 67 PDF trong ZIP | có hồ sơ, cần đọc kết luận |
| [Nguyễn Hoàng Kha](../ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/) | 645 / 87 | Đủ tên cột, chưa xác minh mọi ô | 0 PDF trực tiếp, 0 PDF trong ZIP | có hồ sơ, cần đọc kết luận |
| [Trương Thái Như](../OpenAlex_%5BTruong%20Thai%20Nhu_SE180082%5D/SLR/) | 171 / 140 | Đủ tên cột, chưa xác minh mọi ô | 0 PDF trực tiếp, 0 PDF trong ZIP | có hồ sơ, cần đọc kết luận |
| [Lê Đức Dần](../IEEE%20Xplore%20%5BSE180750%20-%20Le%20Duc%20Dan%5D/) | 217 / 17 | record_id, seed | 17 PDF trực tiếp, 0 PDF trong ZIP | khung PENDING |
| [Trần Tiến Dũng](../tran-tien-dung/SLR/) | 272 / 20 | Đủ tên cột, chưa xác minh mọi ô | 0 PDF trực tiếp, 0 PDF trong ZIP | có hồ sơ, cần đọc kết luận |
| [Vũ Ngọc Dương](../arxiv_submission/Group7/VuNgocDuong/SLR/) | 424 / 149 | record_id, seed | 0 PDF trực tiếp, 0 PDF trong ZIP | có hồ sơ, cần đọc kết luận |

Thư mục cá nhân đang dùng tên lịch sử gồm nguồn, MSSV hoặc nhiều cấp. Cây mẫu yêu cầu tên thật không dấu và /SLR; lần bổ sung này giữ các đường dẫn đã có để tránh đổi hàng loạt liên kết. CSV của Dũng ở search-data/, PDF của Dần ở paper/paper/, ZIP của Thuận nằm trong papers/. Các đường dẫn này được rà như hiện vật tương đương, không nhân bản corpus.

Audit nhận biết tên cột lịch sử không phân biệt hoa/thường, ví dụ Source tương ứng source; tên cột chính xác và giá trị từng ô vẫn cần đồng bộ khi khóa dữ liệu nhóm. Các tên rq_check.md của Thuận/Dần có file rq-check.md dẫn về nguyên bản. Bản rq-check Dương được bổ sung từ đúng file nguồn nhóm đã nhận.

## Vấn đề cá nhân còn mở

- Tống Vỹ Thuận: đã có các tên file cơ bản; nội dung và kết luận vẫn cần xác nhận.
- Nguyễn Hoàng Kha: chưa có PDF đọc được trong checkout; danh mục/URL và LFS pointer cần kiểm riêng
- Trương Thái Như: chưa có PDF đọc được trong checkout; danh mục/URL và LFS pointer cần kiểm riêng
- Lê Đức Dần: cần đồng bộ cột record_id, seed có truy vết; chưa có kết quả kiểm chéo độc lập; dữ liệu phân cách tab dù đuôi .csv
- Trần Tiến Dũng: chưa có PDF đọc được trong checkout; danh mục/URL và LFS pointer cần kiểm riêng
- Vũ Ngọc Dương: cần đồng bộ cột record_id, seed có truy vết; chưa có PDF đọc được trong checkout; danh mục/URL và LFS pointer cần kiểm riêng

## Hiện vật theo các mốc RBL

| Đường dẫn | Trạng thái |
|---|---|
| [team-synthesis/ie_criteria.md](../team-synthesis/ie_criteria.md) | Đã đối chiếu bộ gốc, IC-Y từ 2020 |
| [team-synthesis/ic-ec-source-note.md](../team-synthesis/ic-ec-source-note.md) | Nguồn gốc tiêu chí và khác biệt Accuracy/CWE tại B3 |
| [team-synthesis/review-protocol.md](../team-synthesis/review-protocol.md) | Quy trình đề xuất, chưa chứng nhận các bước con người |
| [team-synthesis/authorship.md](../team-synthesis/authorship.md) | Có bảng đóng góp, còn xác nhận vai trò/tác giả |
| [team-synthesis/evidence-table-merged.md](../team-synthesis/evidence-table-merged.md) | Đã có, 29 hàng evidence là phạm vi trích xuất |
| [team-synthesis/prisma-team.md](../team-synthesis/prisma-team.md) | Lịch sử, chưa hòa giải toàn bộ số liệu |
| [team-synthesis/rq-evidence-map.md](../team-synthesis/rq-evidence-map.md) | Đã có |
| [team-synthesis/rq-validation.md](../team-synthesis/rq-validation.md) | Đã có, thiết kế chờ phê duyệt |
| [team-synthesis/proposal.md](../team-synthesis/proposal.md) | Đã có bản dự thảo |
| [team-synthesis/proposal_en.docx](../team-synthesis/proposal_en.docx) | Bản Word v0.2, đọc kèm đối chiếu IC/EC gốc mới nhận; chưa chuyển thiết kế nghiên cứu |
| [data/raw/README.md](../data/raw/README.md) | Có nguồn và thông tin license; chưa tải snapshot |
| [data/raw/sources.json](../data/raw/sources.json) | Provenance template, revision/hash chính chưa khóa |
| [data/pilot_sample.csv](../data/pilot_sample.csv) | Khung CSV, 0 hàng dữ liệu |
| [data/full_sample.csv](../data/full_sample.csv) | Khung CSV, 0 hàng dữ liệu |
| [data/pilot_ground_truth.csv](../data/pilot_ground_truth.csv) | Khung CSV, 0 hàng dữ liệu |
| [data/full_ground_truth.csv](../data/full_ground_truth.csv) | Khung CSV, 0 hàng dữ liệu |
| [scripts/test_api.py](../scripts/test_api.py) | Kiểm môi trường Flawfinder CLI |
| [scripts/run_experiment.py](../scripts/run_experiment.py) | Runner phân tích tĩnh, cần manifest thật |
| [scripts/compute_metric.py](../scripts/compute_metric.py) | Metric mô tả, chưa triển khai Fisher/Holm |
| [results/pilot_llm_output.csv](../results/pilot_llm_output.csv) | Khung CSV, 0 hàng dữ liệu |
| [results/pilot_api_log.txt](../results/pilot_api_log.txt) | PENDING, chưa có log chạy |
| [results/pilot_analysis.ipynb](../results/pilot_analysis.ipynb) | Khung notebook, chưa chạy |
| [results/full_llm_output.csv](../results/full_llm_output.csv) | Khung CSV, 0 hàng dữ liệu |
| [results/full_api_log.txt](../results/full_api_log.txt) | PENDING, chưa có log chạy |
| [results/full_analysis.ipynb](../results/full_analysis.ipynb) | Khung notebook, chưa chạy |
| [results/summary.csv](../results/summary.csv) | Khung CSV, 0 hàng dữ liệu |
| figures/fig1_distribution.png | Chưa sinh, cần dữ liệu thật |
| figures/fig2_comparison.png | Chưa sinh, cần dữ liệu thật |
| [paper/main.tex](../paper/main.tex) | Khung LaTeX, chưa có kết quả chính |
| [paper/references.bib](../paper/references.bib) | Nguồn nền đã dùng trong proposal |
| [paper/sections/00-abstract.tex](../paper/sections/00-abstract.tex) | Khung bản thảo |
| [paper/sections/01-introduction.tex](../paper/sections/01-introduction.tex) | Khung bản thảo |
| [paper/sections/02-related-work.tex](../paper/sections/02-related-work.tex) | Khung bản thảo |
| [paper/sections/03-method.tex](../paper/sections/03-method.tex) | Khung bản thảo |
| [paper/sections/04-results.tex](../paper/sections/04-results.tex) | Khung bản thảo |
| [paper/sections/05-discussion.tex](../paper/sections/05-discussion.tex) | Khung bản thảo |
| [paper/sections/06-threats.tex](../paper/sections/06-threats.tex) | Khung bản thảo |
| [paper/sections/07-conclusion.tex](../paper/sections/07-conclusion.tex) | Khung bản thảo |
| paper/output/paper_final.pdf | Chưa tạo bản cuối, cần hoàn tất nghiên cứu |
| [paper/quality/ai_check_log.md](../paper/quality/ai_check_log.md) | Ghi hỗ trợ thực tế, chưa có kiểm tra detector |
| presentation/slides_proposal.pptx | Ngoài phạm vi theo yêu cầu bỏ slide |
| presentation/slides_proposal.pdf | Ngoài phạm vi theo yêu cầu bỏ slide |
| presentation/slides_final.pptx | Ngoài phạm vi theo yêu cầu bỏ slide |
| presentation/slides_final.pdf | Ngoài phạm vi theo yêu cầu bỏ slide |
| [notes.md](../notes.md) | Đã lập sổ quyết định/lỗi |

## Các việc cần dữ liệu hoặc xác nhận thật

1. Áp IC/EC gốc từ workbook: IC-Y từ 2020, IC-T và EC-N đúng định nghĩa; rà các quyết định lệch và hòa giải PRISMA theo ID/DOI.
2. Hoàn tất cột provenance còn thiếu và biên bản kiểm chéo độc lập, xác nhận khả năng đọc PDF từng bài.
3. Xác nhận phiên bản RQ: B3 workbook gốc là Accuracy Flawfinder/Cppcheck trên 50 cặp, draft hiện có là CWE; cần hồ sơ đổi nếu giữ nhánh CWE, rồi khóa thiết kế và manifest.
4. Chạy pipeline, đối chiếu số đếm và mẫu số, hoàn thiện kiểm định thăm dò Fisher/Holm, xuất figures từ kết quả thật.
5. Viết kết quả/thảo luận, kiểm nguồn và xuất paper cuối. Slide tiếp tục ngoài phạm vi hiện tại.

Các mục trên chưa được đánh dấu hoàn tất chỉ bằng cách tạo một file cùng tên.
