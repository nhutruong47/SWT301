# Search log — ACM DL

Nhật ký dưới đây ghi lại truy vấn ACM DL ngày 07/12/2026 và các mốc xử lý đến 09/12/2026. Năm tệp minh chứng được liên kết ở mục tương ứng. Tiến độ sàng lọc ngày 14/12/2026 được ghi trong [PRISMA Flow](prisma-flow.md) và [Evidence Table](evidence-table.md).

Nguồn tìm chính: ACM Full-Text Collection; ngày tìm 07/12/2026, Asia/Bangkok. Các quyết định trên tập 393 được chốt bởi người dùng. Bất thường P03 giữ trong log, không coi Missing Records chưa biết là 0.

## A01

- **Search ID**: A01
- **Database**: ACM DL
- **Collection**: Not verified
- **Search Query**:
- **Search Field**: Not applied
- **Year Filter**: Not applied
- **Search Date**: 2026-12-07T16:10:37.803000Z
- **Total Results**:
- **Records Retrieved**: 0
- **Missing Records**:
- **Status**: Access later recovered
- **Search URL**: https://dl.acm.org/search/advanced
- **Evidence or Screenshot**: [Ảnh hộp thoại cookie ACM](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence/acm_advanced_cookie_dialog.jpg)
- **Notes**: Initial AX state showed transient Cloudflare verification. At screenshot capture, the page had already reached a Cookiebot dialog. Access later recovered; this was not an executed query.

## A02

- **Search ID**: A02
- **Database**: ACM DL
- **Collection**: Not verified
- **Search Query**:
- **Search Field**: Not applied
- **Year Filter**: Not applied
- **Search Date**: 2026-12-07T16:10:42.895000Z
- **Total Results**:
- **Records Retrieved**: 0
- **Missing Records**:
- **Status**: Access later recovered
- **Search URL**: https://dl.acm.org/
- **Evidence or Screenshot**: [Ảnh xác minh bảo mật tại trang chủ ACM](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence/acm_home_cloudflare.jpg)
- **Notes**: Initial home page showed Cloudflare verification. Access later recovered automatically. This access attempt is not an executed query.

## P01

- **Search ID**: P01
- **Database**: ACM DL
- **Collection**: ACM Full-Text Collection
- **Search Query**: [Title: 'flawfinder'] OR [Title: 'cppcheck'] AND [E-Publication Date: (01/01/2020 TO 12/31/2026)]
- **Search Field**: Title
- **Year Filter**: 2020-01 through 2026-12 (UI month precision)
- **Search Date**: 2026-12-07T16:25:40.318000Z
- **Total Results**: 0
- **Records Retrieved**: 0
- **Missing Records**: 0
- **Status**: Completed pilot
- **Search URL**: https://dl.acm.org/action/doSearch?fillQuickSearch=false&target=advanced&expand=dl&field1=Title&text1=%22Flawfinder%22+OR+%22Cppcheck%22&AfterMonth=1&AfterYear=2020&BeforeMonth=12&BeforeYear=2026
- **Evidence or Screenshot**: [Kết quả truy vấn thử P01](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence/acm_pilot_query_response.txt)
- **Notes**: Narrow Title-only pilot, not the final review search. Zero displayed results does not imply no relevant studies exist. UI E-publication date filter has month precision.

## P02

- **Search ID**: P02
- **Database**: ACM DL
- **Collection**: ACM Full-Text Collection
- **Search Query**: [[Abstract: 'static analysis'] OR [Abstract: 'static code analysis'] OR [Abstract: 'static program analysis'] OR [Abstract: 'static analyzer'] OR [Abstract: 'static analyzers'] OR [Abstract: 'static analysis tools'] OR [Abstract: 'sast']] AND [[Abstract: 'vulnerability'] OR [Abstract: 'vulnerabilities'] OR [Abstract: 'vulnerability detection'] OR [Abstract: 'software security'] OR [Abstract: 'security weakness'] OR [Abstract: 'security weaknesses'] OR [Abstract: 'security flaw'] OR [Abstract: 'security flaws']] AND [E-Publication Date: (01/01/2020 TO 12/31/2026)]
- **Search Field**: Abstract
- **Year Filter**: 2020-01 through 2026-12 (UI month precision)
- **Search Date**: 2026-12-07T16:26:36.038000Z
- **Total Results**: 372
- **Records Retrieved**: 372
- **Missing Records**: 0
- **Status**: All result rows captured
- **Search URL**: https://dl.acm.org/action/doSearch?fillQuickSearch=false&target=advanced&expand=dl&field1=Abstract&text1=%28%22static+analysis%22+OR+%22static+code+analysis%22+OR+%22static+program+analysis%22+OR+%22static+analyzer%22+OR+%22static+analyzers%22+OR+%22static+analysis+tools%22+OR+%22SAST%22%29+AND+%28%22vulnerability%22+OR+%22vulnerabilities%22+OR+%22vulnerability+detection%22+OR+%22software+security%22+OR+%22security+weakness%22+OR+%22security+weaknesses%22+OR+%22security+flaw%22+OR+%22security+flaws%22%29&AfterMonth=1&AfterYear=2020&BeforeMonth=12&BeforeYear=2026
- **Evidence or Screenshot**: [Kết quả trang 19 của P02](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence/acm_P02_page_19.txt)
- **Notes**: All 372 result rows captured across 19 pages; 372 distinct DOI URLs. Initial page-16 verification later recovered automatically. Export All Results failed; public UI pagination used. Raw is preserved before deduplication.

## P03

- **Search ID**: P03
- **Database**: ACM DL
- **Collection**: ACM Full-Text Collection
- **Search Query**: [[[Abstract: 'static analysis'] OR [Abstract: 'static code analysis'] OR [Abstract: 'static program analysis'] OR [Abstract: 'static analyzer'] OR [Abstract: 'static analyzers'] OR [Abstract: 'static analysis tools'] OR [Abstract: 'sast']] AND [[Abstract: 'vulnerability'] OR [Abstract: 'vulnerabilities'] OR [Abstract: 'vulnerability detection'] OR [Abstract: 'software security'] OR [Abstract: 'security weakness'] OR [Abstract: 'security weaknesses'] OR [Abstract: 'security flaw'] OR [Abstract: 'security flaws']]] OR [Abstract: 'flawfinder'] OR [Abstract: 'cppcheck'] OR [Abstract: 'big-vul'] OR [Abstract: 'bigvul'] OR [Abstract: 'big vul'] AND [E-Publication Date: (01/01/2020 TO 12/31/2026)]
- **Search Field**: Abstract
- **Year Filter**: 2020-01 through 2026-12 (UI month precision)
- **Search Date**: 2026-12-07T16:51:58.959000Z
- **Total Results**: 393
- **Records Retrieved**: 393
- **Missing Records**:
- **Status**: Audit pending: repeated DOI
- **Search URL**: https://dl.acm.org/action/doSearch?fillQuickSearch=false&target=advanced&expand=dl&field1=Abstract&text1=%28%28%28%22static+analysis%22+OR+%22static+code+analysis%22+OR+%22static+program+analysis%22+OR+%22static+analyzer%22+OR+%22static+analyzers%22+OR+%22static+analysis+tools%22+OR+%22SAST%22%29+AND+%28%22vulnerability%22+OR+%22vulnerabilities%22+OR+%22vulnerability+detection%22+OR+%22software+security%22+OR+%22security+weakness%22+OR+%22security+weaknesses%22+OR+%22security+flaw%22+OR+%22security+flaws%22%29%29+OR+%22Flawfinder%22+OR+%22Cppcheck%22+OR+%22Big-Vul%22+OR+%22BigVul%22+OR+%22Big+Vul%22%29&AfterMonth=1&AfterYear=2020&BeforeMonth=12&BeforeYear=2026
- **Evidence or Screenshot**: [Kết quả trang cuối của P03](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence/acm_P03_last_page.txt)
- **Notes**: All 393 result positions read across 20 pages, but only 392 distinct DOI URLs: PAGENT repeats across pages 9 and 10. One P02 DOI was not seen in P03. Recheck blocked by Cloudflare; distinct-membership completeness is not certified. Missing Records is left unknown. See pagination_anomaly.json.

## Sau loại trùng và thay đổi mẫu ngày 08/12/2026

765 dòng thu thô được giữ trong `00_raw_export.csv`; 372 dòng trùng có Duplicate Log; `01_all_records.csv` ở thời điểm đó là tập ACM sau loại trùng, gồm 393 dòng. Giữ Paper ID ACM-xxxxxx đã có làm record_id xuyên 01 → 02 → 03. Đây là bổ sung ID truy vết trên hồ sơ đã thu, không giả sử ID đã tồn tại trong bản xuất ACM gốc.
Đã đọc trực quan RBL-1 trên trang gốc sau khi người dùng cung cấp quyền truy cập. Đổi tên/cột CSV theo đúng Bước 3–6; query/metadata và quyết định vòng 1 được bảo toàn. near_rq dùng chữ P/I/C/O, không dùng điểm.
Bốn nhóm cách tải ở Bước 5 đã đọc. Chưa gửi yêu cầu tác giả và chưa hoàn tất mọi phương pháp/mốc chờ cho từng bài; không áp EC-A. Tiếp tục tìm bản mở hợp pháp; không tuyên bố đã thực hiện những phương pháp chưa làm.
RQ card SP27-W3-07 đã đối chiếu đúng đề tài. Danh mục 20 bài trên thẻ chỉ là ứng viên, không tự INCLUDE; chưa nhập chúng như bản ghi ACM khi chưa có bằng chứng tìm từ ACM.

## Seed và snowballing

| Lượt | Seed | Backward | Forward | Tổng lượt ghi nhận |
| --- | --- | ---: | ---: | ---: |
| Ban đầu | STT 37 · `ACM-000369` | 68 | 84 | 152 |
| Bổ sung | STT 57 · `SB-0129` | 60 | 26 | 86 |
| Bổ sung | STT 61 · `SB-0148` | 43 | 0 | 43 |
| **Tổng** | | **171** | **110** | **281** |

Backward đối chiếu danh mục tài liệu tham khảo trong PDF. Forward dùng Semantic Scholar cho seed 37 và OpenAlex cho seed 57, 61. Giá trị 0 của seed 61 là số lượt OpenAlex trả về tại thời điểm tra cứu.

Sau khi gộp 29 lượt đã có, lặp hoặc khác phiên bản, còn 252 hồ sơ snowball vào V1, 70 hồ sơ vào V2 và 29 bài INCLUDE. [PRISMA](prisma-flow.md) · [Quyết định toàn văn snowball](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/search-data/snowball-fulltext.csv)

Ngày 08/12, seed còn là ứng viên và chỉ có citation OpenAlex 111. Ngày 09/12, người dùng xác nhận cô chốt 47 INCLUDE để chuyển sang snowball; biên bản `../../snowball_20261209/protocol-amendment.md` ghi rõ phạm vi thay đổi, bảo toàn 145 hồ sơ gốc chưa chốt. Chọn seed ACM-000369 (I C O) đã INCLUDE vòng 2; Semantic Scholar Graph API ngày 09/12 trả 84 citations. Không dùng số OpenAlex thay cho điều kiện citation này.
Quy tắc: 1 seed/người, INCLUDE vòng 2, ≥3 yếu tố, citation khoảng 10–200; ưu tiên SLR/danh mục References dài hoặc bài mới ba năm; phá hòa theo số yếu tố → khớp I và O → citation/năm → năm. Một lượt lùi và tiến, không đệ quy.

API `/paper/DOI:10.1145/3475716.3475781` xác minh paperId `4a32300bcb56923943512d7d667c68f8be97ca5e`; `/references` trả 67 dòng, `/citations` trả 84 dòng. PDF seed có 68 References. Bỏ 3 graph matches sai và thêm 4 mục PDF bị thiếu, còn 152 hồ sơ hợp lệ. Gộp 2 report trùng phiên bản và bỏ 4 hồ sơ đã có trong 393, còn 146 ứng viên mới. V1: 96 EXCLUDE, 6 INCLUDE, 44 Unsure. V2 trên 50 giữ lại: 12 INCLUDE, 7 EXCLUDE, 12 Unsure, 19 PENDING. Tổng đã xác nhận 47 + 12 = 59, không cộng 31 hồ sơ chờ. Các phản hồi API, nguồn PDF, mapping 68 References, CSV và kiểm chứng nằm trong `../../snowball_20261209/`. Không gửi yêu cầu full-text cho tác giả; không tuyên bố đã thử đủ bốn nhóm cách cho từng bài và không áp EC-A.

## Kiểm chéo

Đã tạo mẫu ngẫu nhiên 79/393 record (ceil 20%), seed 30220261208, gồm cả INCLUDE/Unsure và EXCLUDE. Tệp [mẫu kiểm chéo vòng 1](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/crosscheck/round1-blind.csv) không chứa quyết định/lý do của reviewer đầu. Chưa có người thứ hai đánh giá, vì vậy chưa có agreement rate.
Đã chọn 3 paper trích thử ACM-000014, ACM-000361, ACM-000369 để thành viên khác trích độc lập. Các dòng evidence hiện có là bản nháp trước calibration; dừng trích xuất hàng loạt cho đến khi đối chiếu. Không dùng tác nhân này làm reviewer độc lập thứ hai.

## Rà tiếp V2 ngày 14/12/2026

Rà lại 84 hồ sơ đang mở, gồm 64 ACM và 20 snowball. Tra DOI, kiểm khả năng truy cập PDF mở và đọc đúng phiên bản ở những hồ sơ tìm được nguồn. Bảng rà ghi riêng DOI, nguồn, trang hoặc mục và điều còn thiếu ở từng hồ sơ. [Nhật ký 84 hồ sơ](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/search-data/screening-followup-84.csv)

Thêm hai bài ACM vào V2 (`ACM-000149`, `ACM-000228`) và loại hai bài ACM (`ACM-000246` theo EC-N, `ACM-000342` theo IC-P). Còn 80 hồ sơ đang mở, gồm 60 ACM và 20 snowball. Tổng sau lượt này là 56 bài ACM và 28 bài snowball. [PRISMA Flow](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/prisma-flow.pdf)

Đã rà và chấm sơ bộ 62 bài theo bốn câu. Mỗi ô có bằng chứng ghi trang, bảng hoặc mục. Ô chưa đủ căn cứ được đánh dấu để nhóm đối chiếu sau. [Bảng đánh giá chất lượng](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/quality-appraisal.csv)

## Lượt tiếp theo trên 80 hồ sơ ngày 14/12/2026

Tìm theo tiêu đề, đối chiếu 79 DOI qua OpenAlex, tra nguồn mở qua Semantic Scholar và dò tiêu đề/DOI trong 202 PDF duy nhất có sẵn. Rà thêm trang nhà xuất bản, chương trình hội nghị, kho tác giả và dữ liệu đi kèm ở những hồ sơ có đầu mối. Nhật ký ghi nguồn, quyết định và phần còn thiếu của cả 80 hồ sơ. [Nhật ký 80 hồ sơ](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/search-data/screening-followup-80.csv)

Chuyển `SB-0209` sang INCLUDE. Hồ sơ TIFS và bản tác giả arXiv v2 cùng tám tác giả theo cùng thứ tự, cùng phương pháp LOVA và cùng các mức cải thiện nêu trong tóm tắt, dù tựa bài khác nhau. Kết quả P/R/F1 trích theo Table 2 của bản tác giả, với đơn vị là dòng mã. Hai tập C gồm Big-Vul và CVEFixes-C. [Hồ sơ công bố](https://doi.org/10.1109/TIFS.2026.3725564) · [Bản tác giả](https://arxiv.org/html/2410.15288v2#S5.T2)

Còn 79 hồ sơ chưa chốt. Trong đó 42 hồ sơ chưa mở được toàn văn, 10 chưa khớp bản công bố, 21 chưa đủ bằng chứng về phạm vi hoặc phương pháp và 6 chưa đọc được bảng hoặc hình thực nghiệm. Mỗi hồ sơ được đếm theo một vướng mắc chính. Tập INCLUDE hiện có 85 bài. [PRISMA Flow](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/prisma-flow.pdf)

## Rà tiếp 79 hồ sơ ngày 14/12/2026

Ưu tiên 6 hồ sơ thiếu bảng hoặc hình và 10 hồ sơ chưa khớp bản công bố. Đối chiếu 78 DOI và nơi lưu bản đọc do OpenAlex liệt kê. Với `SB-0079`, đối chiếu thêm chương trình SecAssure và trang kỷ yếu Springer. [Nhật ký 79 hồ sơ](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/search-data/screening-followup-79.csv)

- `ACM-000087` chuyển INCLUDE. Chương 4 của luận án Raphael Muniz xác nhận chính nghiên cứu WTT công bố tại SBES 2021 và dẫn đúng DOI. Table 4.3 báo kết quả cho 61 cảnh báo đã kiểm từ 103 cảnh báo chọn ban đầu trên sáu dự án C. Chương 5 của luận án là một thí nghiệm riêng. [Bài SBES](https://doi.org/10.1145/3474624.3474633) · [Chương 4 của luận án](https://dspace.sti.ufcg.edu.br/bitstream/riufcg/27229/3/RAPHAEL%20DE%20CARVALHO%20MUNIZ%20%E2%80%93%20TESE%20PPGCC%202022.pdf#page=79)
- `ACM-000282` chuyển INCLUDE. PDF 7 trang ở kho CISPA in đúng DOI EuroSec. Table 2 báo kết quả rà ứng viên trên từng dự án, gồm Expat. Table 3 báo tỷ lệ biên dịch truy vấn trong thí nghiệm đa ngôn ngữ. [Bài EuroSec](https://doi.org/10.1145/3803525.3804978) · [PDF qua kho CISPA](https://doi.org/10.60882/cispa.32772210.v1)

Tổng hiện có 87 bài INCLUDE. Còn 77 hồ sơ chưa chốt, gồm 42 hồ sơ chưa mở được toàn văn, 9 chưa khớp bản công bố, 21 chưa đủ căn cứ về phạm vi hoặc phương pháp và 5 chưa đọc được bảng hoặc hình kết quả. [PRISMA Flow](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/prisma-flow.pdf)

## Bố cục hồ sơ nộp

Ba CSV trong `SLR/` dùng chung `record_id` cho ACM và snowball. Danh sách đầu vào và V1 có 393 hồ sơ ACM cùng 252 hồ sơ snowball. Danh sách cuối có 58 bài ACM và 29 bài snowball. Cột `source` ghi hướng snowball và cột `seed` ghi bài gốc. Ngày thu của hồ sơ snowball được để trống khi bản ghi gốc thiếu ngày. [Danh sách đầu vào](01_all_records.csv) · [Quyết định V1](02_after_screening_v1.csv) · [Tập INCLUDE](03_final_included.csv)

## Kiểm chứng RQ tuần 7 · 15/12/2026

Lượt tìm bổ sung phục vụ [bảng đối chiếu RBL-2](rq-check.md). Tìm trên web, sau đó đối chiếu bản công bố và dữ liệu tác giả. Với bài mới, kiểm tra ngày công bố trong khoảng 15/12/2025–15/12/2026. T11–T13 dùng để tìm kết quả âm, dữ liệu của công trình gần nhất và phép so sánh trực tiếp, không giới hạn năm. Số bên dưới là số mục công cụ trả về trong từng lượt, có thể trùng giữa các lượt. Không cộng chúng vào PRISMA của RBL-1.

| Lượt | Truy vấn nguyên văn | Số mục trả về |
| --- | --- | ---: |
| T1 | `"Flawfinder" "Big-Vul" "CWE" "false negatives" after:2025-12-14 before:2026-12-16` | 12 |
| T2 | `"Flawfinder" "CWE" C C++ static analysis tools empirical evaluation vulnerability detection after:2025-12-14 before:2026-12-16` | 18 |
| T3 | `"Big-Vul" vulnerability detection static analysis CWE C/C++ benchmark 2026 after:2025-12-14 before:2026-12-16` | 18 |
| T4 | `"Flawfinder" "2026" "CWE" SAST benchmark C C++ per-CWE evaluation static analyzers site:arxiv.org` | 0 |
| T5 | `"Flawfinder" "BigVul" vulnerability localization C/C++ 2026 ICSE ISSTA FSE ASE benchmark automated static analyzers` | 18 |
| T6 | `"BigVul" "CWE" 2026 "function-level" dataset quality empirical evaluation vulnerability detection C/C++ site:arxiv.org` | 0 |
| T7 | `"Flawfinder" "Big-Vul" static analysis tools "2026" function level detection Flawfinder Cppcheck empirical study cross dataset evaluation` | 13 |
| T8 | `"Flawfinder" "CWE" "2026" empirical study C/C++ static code analysis security false negatives vulnerability detection benchmark 2026 FSE ISSTA ICSE ASE arxiv` | 18 |
| T9 | `"Flawfinder" "false negatives" C/C++ CWE "2026" evaluation static analysis tools site:arxiv.org/pdf OR site:arxiv.org/html OR site:dl.acm.org OR site:ieeexplore.ieee.org` | 1 |
| T10 | `"Big-Vul" "CWE" "Flawfinder" 2026 site:arxiv.org OR site:arxiv.org/html OR site:arxiv.org/pdf` | 1 |
| T11 | `"Flawfinder" "Big-Vul" "CWE" "missed" OR "false negatives" OR "did not improve" distribution C/C++` | 13 |
| T12 | `"Impact of Identifier Normalization on Vulnerability Detection Techniques" "Flawfinder" threats Big-Vul PDF` | 7 |
| T13 | `"Flawfinder" "CWE distribution" "BigVul" "functions" "no warnings"` | 0 |

- T1 và T8 dẫn tới hai bài bổ sung có số liệu thực nghiệm về Flawfinder, lần lượt là Zhao và cộng sự (W7-2) và Belozerov và cộng sự (W7-1). Chọn để kiểm tra trực tiếp đơn vị đo và mẫu số. T2 và T8 còn gặp Li và cộng sự (R0270), đã có trong bảng gộp nên chỉ tính một lần.
- Ưu tiên cùng công cụ, tác vụ và ngôn ngữ. Loại bản trùng, bản chưa xác minh được nơi công bố theo tiêu chí RBL-1 và kết quả chỉ nhắc tên công cụ. T12 phục vụ kiểm tra dữ liệu bổ sung của Hinrichs và cộng sự (2025). T13 không trả về mục nào trong lượt này.
- Hai bài năm 2026 và dữ liệu đối chiếu ngoài nguồn cá nhân được ghi riêng trong `rq-check.md`. Không có phân công L1/L2/L3 cho Kha trong bản đồ bằng chứng đã nhận.

## Tra cứu minh chứng RBL-1

[Bản lưu đủ 22 tệp phụ tại commit 9190471](https://github.com/nhutruong47/SWT301/tree/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR) gồm [tiêu chí chọn bài](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/ie_criteria.md), [minh chứng ACM](https://github.com/nhutruong47/SWT301/tree/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/evidence), [dữ liệu sàng lọc](https://github.com/nhutruong47/SWT301/tree/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/search-data) và [các mẫu kiểm chéo](https://github.com/nhutruong47/SWT301/tree/919047190fa43d8781dce9016d2b670bf5796026/ACM_%5BNguyen%20Hoang%20Kha_SE192375%5D/SLR/crosscheck). Các đường dẫn này giữ nguyên bản đã dùng khi sàng lọc. Xem [báo cáo kiểm chéo](crosscheck.md) và [danh mục bài báo](papers/README.md) trong thư mục hiện tại.
