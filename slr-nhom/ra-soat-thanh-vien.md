# Rà soát hồ sơ SLR theo thành viên

Cập nhật 15/12/2026 từ [repo SWT301](https://github.com/nhutruong47/SWT301) tại `main` `13e7d2c` và các commit thành viên dưới đây. Nhánh mới của Lê Đức Dần và Vũ Ngọc Dương đã được kiểm trực tiếp. Các số **INCLUDE cá nhân** phản ánh nhãn trong hồ sơ nộp. Một công trình có thể xuất hiện trong nhiều hồ sơ. Cột **Bài đủ điều kiện có trong hồ sơ** đếm công trình ở trạng thái *Dùng tổng hợp* mà hồ sơ người đó có liên kết, kể cả khi thành viên khác đã nộp cùng bài.

| Thành viên | Phiên bản rà | INCLUDE cá nhân | Dòng evidence do thành viên nộp | Bài đủ điều kiện có trong hồ sơ |
| --- | --- | ---: | ---: | ---: |
| Tong Vy Thuan | `main` · `13e7d2c` | 56 | 56 | 56 |
| Nguyễn Hoàng Kha | `feature/kha-research-gap` · `82078cd` | 87 | 87 | 87 |
| Trương Thái Như | `feature/nhutruong-slr` · `cf594c9` | 16 | 16 | 12 |
| Trần Tiến Dũng | `trantiendung` · `df11ebe` | 8 tạm | 3 | 3 |
| Lê Đức Dần | `feature/slr-le-duc-dan` · `0f199b0` | 17 | 17, trích sơ bộ | 6, gồm 2 bài trùng đã có và 4 bài mới |
| Vũ Ngọc Dương | `ngocduong` · `3847d6c` | 0 | 0, có 148 dòng chờ điền | 0 |

## Tong Vy Thuan

- **Đã nộp.** Search Log Semantic Scholar, dữ liệu tìm kiếm và sàng lọc, bảng snowball hai hướng từ R0204, PRISMA, `Papers.zip`, Evidence Table và Research Gap. RQ so sánh Accuracy của Flawfinder và Cppcheck trên 50 cặp hàm Big-Vul trước và sau vá. [Hồ sơ trên main](https://github.com/nhutruong47/SWT301/tree/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR)
- **Đã đối chiếu.** CSV có 353 dòng đã khử trùng và 96 ứng viên vòng 2. Khớp 56 INCLUDE với 56 dòng Evidence Table, gồm 48 từ tìm từ khóa và 8 từ snowball. PRISMA ghi 23 hồ sơ thiếu toàn văn và 3 Unsure; các hồ sơ này nằm ngoài tập tổng hợp. Nhánh tìm từ khóa bị HTTP 429 và được ghi PARTIAL. [Vòng 2](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/search-data/03_final_included.csv) · [PRISMA](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/prisma-flow.md)

## Nguyễn Hoàng Kha

- **Đã nộp.** Hồ sơ ACM với Search Log, IC/EC, dữ liệu sàng lọc, PRISMA dạng PDF, danh mục toàn văn, Evidence Table, bảng số liệu, chấm chất lượng và Research Gap. RQ dùng cùng thiết kế 50 cặp và nêu rõ cấu hình mặc định cùng quy tắc có cảnh báo trong phạm vi hàm. [Hồ sơ và hướng dẫn](https://github.com/nhutruong47/SWT301/blob/82078cd6798b4c5002d11672f0d347663fee08fd/nguyen-hoang-kha/SLR/README.md)
- **Đã đối chiếu.** 393 quyết định V1. 58 INCLUDE từ ACM và 29 từ snowball khớp 87 dòng evidence. Có 165 dòng kết quả số của 75 bài, được giữ với đơn vị và điều kiện gốc. Nhật ký còn 77 hồ sơ chưa chốt. Hồ sơ đã lập mẫu kiểm chéo V1 cho 79 bài và mẫu trích xuất 17 bài, chờ người chấm độc lập. [Evidence Table](https://github.com/nhutruong47/SWT301/blob/82078cd6798b4c5002d11672f0d347663fee08fd/nguyen-hoang-kha/SLR/evidence-table.csv) · [Kiểm chéo](https://github.com/nhutruong47/SWT301/blob/82078cd6798b4c5002d11672f0d347663fee08fd/nguyen-hoang-kha/SLR/crosscheck.md)

## Trương Thái Như

- **Đã nộp.** Search Log, hai vòng sàng lọc, PRISMA, Evidence Table, Evidence Map và mẫu kiểm chéo. RQ xem phân bố nhóm CWE của các hàm Big-Vul mà Flawfinder bỏ sót. Dùng nhánh `feature/nhutruong-slr` làm nguồn. Nhánh `nhutruong` là một bản nộp khác của cùng người. [Hồ sơ cập nhật](https://github.com/nhutruong47/SWT301/tree/cf594c9787e6a6d01276b88a713ef354acfb67f8/SLR) · [PR #4](https://github.com/nhutruong47/SWT301/pull/4)
- **Đã đối chiếu.** 16 INCLUDE khớp 16 dòng Evidence Table. Nguồn gốc cá nhân gồm 13 kết quả tìm kiếm và 3 snowball từ P07. Trong bảng nhóm, ba bài xuất bản trước năm 2020 được giữ làm tham khảo. 13 dòng còn lại tương ứng 12 công trình sau khi gộp GLICE 2023 với MultiGLICE 2025. CSV vòng 2 còn 101 Unsure. Hồ sơ có mẫu 34 dòng vòng 1 và 4 bài để kiểm trích xuất, chưa có kết quả chấm độc lập. [PRISMA](https://github.com/nhutruong47/SWT301/blob/cf594c9787e6a6d01276b88a713ef354acfb67f8/SLR/prisma-flow.md) · [Kiểm chéo](https://github.com/nhutruong47/SWT301/blob/cf594c9787e6a6d01276b88a713ef354acfb67f8/SLR/crosscheck.md) · [MultiGLICE](https://www.mdpi.com/2073-431X/14/3/98)

## Trần Tiến Dũng

- **Đã nộp.** Hồ sơ cá nhân ở gốc nhánh, gồm dữ liệu Google Scholar, Search Log, snowball từ R030 trên Semantic Scholar, PRISMA tạm và Evidence Table. RQ xét nhóm CWE của 100 hàm dương Big-Vul. Bản hồ sơ Thuận nằm trong thư mục riêng trên cùng nhánh và đã được tính qua `main`. [Search Log](https://github.com/nhutruong47/SWT301/blob/df11ebe4fc0e9ca7a32a345b3809cb3baff8d5ea/search-log.md) · [PRISMA](https://github.com/nhutruong47/SWT301/blob/df11ebe4fc0e9ca7a32a345b3809cb3baff8d5ea/prisma-flow.md)
- **Đã đối chiếu.** Có 8 INCLUDE tạm gồm 6 từ tìm kiếm và 2 từ snowball, nhưng chỉ R030, R269, R315 có trích xuất. Trong 5 bài còn lại, R007 và R062 thiếu bằng chứng toàn văn theo phạm vi, R199 đang chờ xác minh công bố, R090 đánh giá trên Python và R131 đánh giá trên PHP nên loại IC-P. Nhật ký seed ghi 100/172 trích dẫn tiến đã xác minh đã lướt. [Evidence Table của Dũng](https://github.com/nhutruong47/SWT301/blob/df11ebe4fc0e9ca7a32a345b3809cb3baff8d5ea/evidence-table.md) · [Bài R090](https://www.nature.com/articles/s41598-026-80367-7_reference.pdf#page=41) · [Bài R131](https://link.springer.com/chapter/10.1007/978-3-032-12092-2_3)

## Lê Đức Dần

- **Đã nộp ở nhánh mới.** Có 217 dòng IEEE Xplore, 13 dòng ở tệp vòng 1, 17 dòng được ghi INCLUDE gồm 13 tìm kiếm và 4 snowball tiến, cùng 17 dòng evidence sơ bộ khớp theo tiêu đề. Ba commit gần nhất bổ sung Search Log, PRISMA và Research Gap. Gap cá nhân chia các mặt P/I/C/O của cùng câu hỏi về CWE trong 100 hàm dương Big-Vul. Bản gộp dùng các mặt đó làm căn cứ cho G2. [Hồ sơ mới](https://github.com/nhutruong47/SWT301/tree/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR) · [Research Gap cá nhân](https://github.com/nhutruong47/SWT301/blob/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/research-gap.md)
- **Đã đối chiếu PRISMA và Search Log.** Bản mới ghi đúng 217 = 196 EXCLUDE + 21 INCLUDE ở 01. Trong 21 bài INCLUDE chỉ 13 tiêu đề sang tệp 02. Tám tiêu đề còn lại được ghi cần đối chiếu trong cả hai báo cáo. PRISMA mới ghi rõ toàn văn của 17 bài còn phải xác minh hoặc lưu. Hai báo cáo đang dẫn tới tên `01_all_records.csv`, trong khi tên thực tế trên nhánh có thêm hậu tố ` - le duc dan`. [PRISMA mới](https://github.com/nhutruong47/SWT301/blob/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/prisma-flow.md) · [Search Log mới](https://github.com/nhutruong47/SWT301/blob/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/search-log.md) · [Tệp 01 và 02](https://github.com/nhutruong47/SWT301/tree/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/search-data)
- **Snowball.** CSV mới có 59 bài thật gồm 55 lùi và 4 tiến, cộng một dòng ghi chú. Trong 55 bài lùi có 45 EXCLUDE và 10 UNSURE. Rà được cả bốn bài tiến có trích dẫn seed PRI08. Seed công bố năm 2018 và nằm ngoài mốc năm của tập chính. Bảng gộp giữ nguồn phát hiện ban đầu và tính FW03 theo bằng chứng toàn văn của chính bài này. [CSV Snowball](https://github.com/nhutruong47/SWT301/blob/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/search-data/snowball.csv) · [Seed ICSE 2018](https://yanhuacs.github.io/papers/18icse.pdf) · [FW01, tham khảo 57](https://link.springer.com/chapter/10.1007/978-3-030-32304-2_4#references) · [FW02, tham khảo 8](https://link.springer.com/article/10.1007/s11390-019-1955-3#references) · [FW03, tham khảo 50](https://sjtu.lijuanru.com/sjtu/publications/inscrypt21.pdf#page=19) · [FW04, tham khảo 4](https://onlinelibrary.wiley.com/doi/10.1002/spe.3057)
- **Thông số cần sửa trong đề cương.** Research Gap cá nhân ghi 0 là ngưỡng mặc định của Flawfinder. Hướng dẫn công cụ xác nhận mặc định là 1. Ngưỡng 0 là cấu hình riêng và có thể làm đổi nhóm hàm không cảnh báo. [Hướng dẫn Flawfinder](https://dwheeler.com/flawfinder/flawfinder.pdf#page=5)

### Kết quả rà 17 bài của Dần

| Dòng nguồn | Mã nhóm | Quyết định và bằng chứng |
| --- | --- | --- |
| PRI01 | SLR-140 | Chờ toàn văn. TORE và kho tác giả xác nhận Flawfinder, Cppcheck, BigVul và F1 xấp xỉ 0,1 trong thí nghiệm chuẩn hóa định danh. Chưa xác minh Accuracy và thiết kế cặp. [TORE](https://tore.tuhh.de/entities/publication/190027eb-ee13-4d39-927f-192d3854a968/) |
| PRI02 | SLR-004 | Trùng DOI với R0015 của Thuận. Giữ trích xuất dựa trên toàn văn của bài gốc. [DOI](https://doi.org/10.1109/prdc55274.2022.00029) |
| PRI03 | SLR-141 | Chờ toàn văn. IEEE xác nhận bài về Cppcheck sửa đổi nhưng trang xem được thiếu kết quả và đối chứng. [IEEE](https://ieeexplore.ieee.org/document/9703043) |
| PRI04 | SLR-012 | Trùng DOI với R0051 của Thuận. Giữ trích xuất đã có. [DOI](https://doi.org/10.1109/ispa-bdcloud-socialcom-sustaincom57177.2022.00015) |
| PRI05 | SLR-142 | Chờ xác minh danh tính công bố. Chuỗi `10.1109/ACCESS.2026 Error doi` bị lỗi, chưa xác nhận được DOI hoặc trang nhà xuất bản. |
| PRI06 | SLR-143 | Dùng tổng hợp. Bảng III đối chiếu Flawfinder với phương pháp đề xuất và Clang/LLVM trên tệp C của Juliet và DataRaceBench. [Toàn văn](https://www.researchgate.net/publication/356812563_Efficient_Identification_of_Race_Condition_Vulnerability_in_C_Code_by_Abstract_Interpretation_and_Value_Analysis) |
| PRI07 | SLR-144 | Tham khảo trước 2020. Xác nhận công bố APSEC 2018. [Chương trình APSEC](https://www.sigse.jp/apsec/research-detail/) |
| PRI08 | SLR-145 | Tham khảo trước 2020. Bài seed CRed, ICSE 2018. [PDF tác giả](https://yanhuacs.github.io/papers/18icse.pdf) |
| PRI09 | SLR-146 | Chờ toàn văn. Xác nhận công bố ISPRAS 2021, cần kiểm dữ liệu và bảng thực nghiệm. [Chương trình ISPRAS](https://www.isprasopen.ru/2021/en/) |
| PRI10 | SLR-147 | Dùng tổng hợp. SYMLOC báo kết quả theo số lỗi bộ nhớ phát hiện trên Juliet C/C++ cho CWE-415 và CWE-416. [Bản tác giả, §4.2](https://haoxintu.github.io/files/SymLoc_TSE2024_Just_Accepted.pdf#page=12) |
| PRI11 | SLR-148 | Dùng tổng hợp. IntRepair kiểm lỗi đúng vị trí và chạy lại sau sửa trên Juliet CWE-190 và mẫu mô phỏng. Dẫn engine của PRI13. Hai bài cùng dùng Juliet CWE-190, chưa có căn cứ cộng kết quả như các mẫu độc lập. [Toàn văn, §5.2.1](https://www.cs.cit.tum.de/fileadmin/w00cfj/ct/papers/2019-TSE-Muntean.pdf#page=11) |
| PRI12 | SLR-149 | Tham khảo trước 2020. Bài về luồng thông tin trên UML và mã C năm 2015. [Hồ sơ TUM](https://portal.fis.tum.de/de/publications/automated-detection-of-information-flow-vulnerabilities-in-uml-st/) |
| PRI13 | SLR-150 | Tham khảo trước 2020. Bài tìm lỗi integer overflow năm 2015, TPR được báo cho phần chương trình C. [Hồ sơ TUM](https://portal.fis.tum.de/en/publications/smt-constrained-symbolic-execution-engine-for-integer-overflow-de/) |
| FW01 | SLR-151 | Tham khảo trước 2020. SAS 2019, xác minh an toàn vùng nhớ tại lần dereference. [Springer](https://link.springer.com/chapter/10.1007/978-3-030-32304-2_4) |
| FW02 | SLR-152 | Tham khảo trước 2020. Vanguard, công bố năm 2019. [Springer](https://link.springer.com/article/10.1007/s11390-019-1955-3) |
| FW03 | SLR-153 | Dùng tổng hợp. SparrowHawk có 596 cảnh báo, 51 ca sau rà thủ công và 28 ca được xác nhận. [PDF tác giả, Bảng 3](https://www.lijuanru.com/sjtu/publications/inscrypt21.pdf#page=15) |
| FW04 | SLR-154 | Chờ toàn văn. Wiley xác nhận SafeOSL và đề cập thực nghiệm, cần bảng kết quả và cỡ mẫu. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/spe.3057) |

## Vũ Ngọc Dương

- **Đã nộp.** Gói nằm tại `arxiv_submission/Group7/VuNgocDuong/SLR`, có workbook, Search Log arXiv, PRISMA, CSV tìm kiếm và quyết định V1. 424 lượt thu về, khử 12 trùng theo arXiv ID, còn 412. V1 có 148 INCLUDE, 263 EXCLUDE và 1 UNSURE. Log ghi query A04 dùng API dự phòng, 119 dòng phân tích được so với 149 kỳ vọng. [Hồ sơ arXiv](https://github.com/nhutruong47/SWT301/tree/3847d6c032586f00a521853dc76693f3ee1b6de2/arxiv_submission/Group7/VuNgocDuong/SLR) · [Search Log](https://github.com/nhutruong47/SWT301/blob/3847d6c032586f00a521853dc76693f3ee1b6de2/arxiv_submission/Group7/VuNgocDuong/SLR/search-log.md)
- **Đã đối chiếu.** Cả 412 dòng có quyết định toàn văn `NOT ASSESSED`. CSV cuối chỉ có tiêu đề cột. Cả 148 đề mục trong bảng evidence đều ở trạng thái `PENDING FULL-TEXT REVIEW`. Chưa có bài đủ điều kiện đưa vào bảng nhóm. Thư mục ghi Group7, nên báo cáo ghi theo hồ sơ tìm thấy trên repo. [PRISMA](https://github.com/nhutruong47/SWT301/blob/3847d6c032586f00a521853dc76693f3ee1b6de2/arxiv_submission/Group7/VuNgocDuong/SLR/prisma-flow.md) · [Tình trạng Evidence Table](https://github.com/nhutruong47/SWT301/blob/3847d6c032586f00a521853dc76693f3ee1b6de2/arxiv_submission/Group7/VuNgocDuong/SLR/evidence-table.md)

## Đối chiếu kết quả gộp

**184 dòng từ các hồ sơ INCLUDE → 154 công trình sau khử trùng**, gồm 28 dòng trùng DOI, 1 bản hội nghị gộp vào bản tạp chí và 1 dòng cùng nghiên cứu không có DOI. Trong 154 công trình, **135 dùng tổng hợp**, 9 tham khảo trước 2020, 8 chờ xác minh và 2 loại IC-P. Các số theo thành viên trong bảng đầu có thể chồng lấn. [Evidence Table gộp](evidence-table-merged.xlsx) · [Bốn gap và lý do chọn](research-gaps.md)
