# Search Log cá nhân

## Semantic Scholar — 2026-12-10 — PARTIAL
- String A
  - Query gui API: ((Big Vul) | BigVul | (vulnerable functions)) + (Flawfinder | (static analysis)) + ((false negative) | (CWE distribution))
  - Thu được metadata: 32
  - Bo qua (thieu thong tin hoac khong co link): 12
  - Tong API bao: 44
- String B
  - Query gui API: ((Big Vul) | BigVul | (vulnerable functions) | ((C | Cpp) vulnerabilities)) + (Flawfinder | (static analysis) | SAST | (static application security testing)) + ((false negative) | (missed vulnerabilities) | (CWE distribution) | (detection rate))
  - Thu được metadata: 136
  - Bo qua (thieu thong tin hoac khong co link): 51
  - Tong API bao: 187
- String C
  - Query gui API: ((Big Vul) | BigVul | (CVE fixed functions) | ((C | Cpp) functions) | (vulnerability dataset)) + (Flawfinder | Cppcheck | RATS | (static code analyzer) | (static application security testing)) + ((false negatives) | (undetected vulnerabilities) | CWE | (vulnerability types) | (detection rate))
  - Thu được metadata: 106
  - Bo qua (thieu thong tin hoac khong co link): 117
  - Tong API bao: 223
- S2 A/B-1
  - Query gui API: Big Vul Flawfinder false negative
  - Thu được metadata: 1
  - Tong API bao: 1
- S2 A/B-2
  - Query gui API: vulnerable functions static analysis missed vulnerabilities
  - Thu được metadata: 87
  - Bo qua (thieu thong tin hoac khong co link): 13
  - Tong API bao: 35313
- Mẫu kiểm chéo vòng 1 của tập hiện hành gồm 61 hồ sơ.
- So trang dung cache: 3
- Ly do bo qua (1 paper co the thieu nhieu truong): abstract: 192, doi: 108
- Lượt thu đã bỏ qua 193 lượt kết quả trước khi ghi CSV thô vì thiếu trường bắt buộc. Trong số đó, 192 lượt thiếu abstract và 108 lượt thiếu DOI. Một lượt có thể thiếu cả hai trường, và cùng một bài có thể xuất hiện ở nhiều truy vấn. Đây là giới hạn của bước thu thập. Các lượt này nằm ngoài 362 dòng đã lưu và ngoài số EXCLUDE ở Vòng 1.
- Bản ghi thô: 362 dòng thu từ Semantic Scholar. [CSV thô](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/search-data/01_all_records_raw.csv)
- Sau bỏ trùng theo DOI còn 308 dòng. Sau khi gộp thêm 2 cặp preprint và bản công bố đã xác minh, phễu chính còn 306 dòng.
- LOI [S2 A/B-2] /paper/search: HTTP 429

## Bước 4 · Bỏ trùng và sàng lọc Vòng 1 · 10/12/2026

### Bỏ trùng

- Đầu vào là 362 dòng thô từ Semantic Scholar. Lượt thu có trạng thái PARTIAL do HTTP 429. File 01 hiện hành chứa 306 dòng tìm kiếm đã bỏ trùng và 47 dòng snowball từ Semantic Scholar. [CSV thô](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/search-data/01_all_records_raw.csv) · [CSV 01 hiện hành](01_all_records.csv)
- So trùng bằng DOI chuẩn hóa hoặc bộ tiêu đề chuẩn hóa, danh sách tác giả và năm. Giữ dòng đủ trường hơn, ưu tiên abstract đầy đủ hơn khi số trường ngang nhau, rồi lấy ID xuất hiện sớm hơn nếu vẫn hòa. Bước này bỏ 54 dòng trùng DOI, còn 308 dòng.
- Đối chiếu các tiêu đề gần nhau và nhóm tác giả để kiểm tra quan hệ phiên bản. Bỏ thêm 2 bản arXiv đã đối chiếu được bản công bố tương ứng. Còn **306 bản ghi**.
- R0144 → R0360 là nghiên cứu EmTaint. Preprint và bản ISSTA 2023 cùng mô tả công cụ, 35 mẫu firmware từ sáu hãng và cùng số phát hiện. [Preprint](https://arxiv.org/abs/2109.12209) · [ISSTA 2023](https://doi.org/10.1145/3597926.3598062)
- R0269 → R0215 là nghiên cứu Rust cho hệ thống nhúng. Bản arXiv v2 ghi DOI của bản CCS 2024. [Bản arXiv v2](https://arxiv.org/html/2311.05063v2) · [CCS 2024](https://doi.org/10.1145/3658644.3690275)
- R0020 và R0340 được giữ như hai báo cáo hội nghị đã công bố về cùng công cụ, một bài đầy đủ tại ASE và một bản demo tại ICSE Companion. R0004 và R0032 có tiêu đề và cách mô tả gần nhau, khác DOI, nhóm tác giả chỉ giao một phần, nên giữ cả hai để có thể xác minh thêm.

### Tiêu chí chọn và loại bài

Phạm vi là nghiên cứu về phát hiện lỗ hổng bảo mật trong mã nguồn C/C++ có sử dụng hoặc đánh giá phân tích tĩnh. Áp dụng bộ tiêu chí đã dùng trong hai vòng sàng lọc của hồ sơ Semantic Scholar. [PRISMA](prisma-flow.md)

| Mã | Điều kiện | Bằng chứng dùng để quyết định |
| --- | --- | --- |
| IC-Y | Công bố từ năm **2020**. | Dùng năm công bố chính thức trên bài hoặc kỷ yếu. |
| IC-L | Thân bài viết bằng **tiếng Anh**. | Kiểm tiêu đề và tóm tắt ở vòng 1, xác nhận ngôn ngữ thân bài ở vòng 2. |
| IC-T | Bài đã đăng ở hội nghị hoặc tạp chí có phản biện. | Kiểm nơi công bố qua DOI hoặc hồ sơ nhà xuất bản. Có thể đọc bản tác giả nếu đối chiếu được với bản đã công bố. Preprint đứng riêng, blog và luận văn trượt tiêu chí. |
| EC-O | Nhiệm vụ nằm ngoài phát hiện lỗ hổng mã nguồn. | Loại bài chỉ phát hiện mã độc, chỉ vá lỗi đã biết, chỉ đo hiệu năng hoặc chỉ chấm mức độ nghiêm trọng. Giữ để xét tiếp nếu bài có đánh giá riêng nhiệm vụ phát hiện lỗ hổng. |
| IC-P | Đối tượng đánh giá là lỗ hổng bảo mật trong **mã nguồn C hoặc C++**. | Kiểm ngôn ngữ của dữ liệu thực nghiệm. Việc công cụ được viết bằng C/C++ hoặc chỉ nhận mã nhị phân, bytecode hay assembly chưa đáp ứng tiêu chí. |
| IC-I | Phân tích tĩnh được dùng trong phương pháp hoặc là đối chứng có kết quả thực nghiệm. | Xác nhận vai trò của SAST, Flawfinder, Cppcheck hoặc phương pháp tĩnh tương đương. Đề cập công cụ trong tổng quan chưa đủ bằng chứng. |
| IC-E | Có ít nhất một kết quả thực nghiệm định lượng trong **bảng hoặc hình** của toàn văn. | Ghi vị trí bảng hoặc hình và trang PDF. Số liệu chỉ xuất hiện trong tóm tắt hoặc văn xuôi chưa đủ để xác nhận IC-E. |
| EC-S | Bản công bố dài **dưới 4 trang**. | Đếm trang bài báo theo bản đã xác minh và bỏ trang bìa do kho lưu trữ thêm. |
| EC-N | Bài **không có đánh giá thực nghiệm**. | Xác nhận từ toàn văn. Bài tổng quan có dữ liệu đánh giá vẫn được xét theo nội dung. |
| EC-D | Trùng bản ghi hoặc cùng nghiên cứu đã xác minh. | Đối chiếu DOI hoặc tiêu đề, tác giả và năm. Với bản hội nghị và bản tạp chí mở rộng cùng nghiên cứu, giữ bản có bằng chứng đầy đủ hơn và ghi ID được giữ. |
| EC-A | Không truy xuất được toàn văn sau khi hoàn tất quy trình và hết mốc chờ. | Cần nhật ký theo DOI ghi các cách đã thử, ngày thử và tình trạng liên hệ. Hồ sơ này chưa gán EC-A cho bài nào. |

#### Áp dụng theo vòng

- **Bỏ trùng** trước vòng 1 bằng EC-D. Tính riêng số bỏ trùng trong PRISMA và giữ `record_id` của bản được chọn.
- **Vòng 1** xét tiêu đề, tóm tắt và metadata theo thứ tự IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I. Chuyển INCLUDE và Unsure sang bước tìm toàn văn. Thiếu tóm tắt hoặc thiếu căn cứ về phương pháp là lý do giữ Unsure khi chưa có tiêu chí loại đã xác minh.
- **Vòng 2** đọc toàn văn, kiểm lại sáu tiêu chí trên, rồi xét IC-E → EC-S → EC-N. EXCLUDE ghi đúng một mã chính theo thứ tự. Unsure ghi tiêu chí chưa xác minh kèm dấu hỏi. INCLUDE để trống mã lý do.
- **Thiếu toàn văn** được ghi ở bước truy xuất trong phễu PRISMA. Có 23 hồ sơ bị loại khỏi tập tổng hợp ở mốc chốt vì chưa lấy được toàn văn. Bảng vòng 2 giữ trạng thái truy xuất và quyết định tổng hợp cho từng hồ sơ.

[CSV vòng 1](02_after_screening_v1.csv) · [CSV vòng 2](03_final_included.csv)

### Sàng lọc tiêu đề, tóm tắt và metadata

- Dùng [bộ tiêu chí IC/EC](#tiêu-chí-chọn-và-loại-bài). Phạm vi là nghiên cứu công bố từ 2020, bằng tiếng Anh, phát hiện lỗ hổng mã nguồn C/C++ và sử dụng hoặc đánh giá phân tích tĩnh trong phương pháp hay đường cơ sở.
- Thứ tự áp dụng là **IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I**. Ghi một mã đầu tiên có bằng chứng đủ để loại. Khi chưa xác nhận được lỗi tiêu chí nào và còn thiếu căn cứ, ghi Unsure với mã có dấu hỏi. INCLUDE để trống v1_reason. IC-E, EC-S và EC-N dành cho vòng toàn văn.
- Đối chiếu được 212 quyết định từ hồ sơ sàng lọc Semantic Scholar lưu trước đó bằng DOI và abstract giống nhau. Cột evidence_origin ghi nguồn của từng quyết định. Các hàng còn lại được rà theo dữ liệu hiện tại. Cả 306 bản có abstract trong CSV hiện tại.
- Ở lần lọc đầu, phễu chính có **40 INCLUDE**, **189 EXCLUDE** và **77 Unsure**. Có **117 bản** trong hàng đợi đọc toàn văn ở mốc này.
- Giữ nguyên 13 cột dữ liệu nguồn, giá trị gốc, record_id và thứ tự tương đối của các dòng được giữ. Tệp kết quả thêm đúng v1_decision và v1_reason.

| Mã loại chính | Số bản Vòng 1 |
| --- | ---: |
| IC-Y | 36 |
| IC-L | 2 |
| IC-T | 5 |
| EC-O | 69 |
| IC-P | 75 |
| IC-I | 2 |
| **Tổng EXCLUDE** | **189** |

Các mã chưa đủ thông tin gồm IC-T? = 24, EC-O? = 1, IC-P? = 35, IC-I? = 17. Số EC-D nằm trong thống kê bỏ trùng trước sàng lọc.

### Kiểm chéo độc lập Vòng 1

- Đã lấy ngẫu nhiên **61/306 bản (19,9%)** theo phân tầng gần tỷ lệ ba nhóm INCLUDE, EXCLUDE và Unsure, dùng seed 20261210, sau đó trộn thứ tự. Tệp mẫu có 13 cột nguồn và ba cột trống v1_second_*.
- Trạng thái là chờ người thứ hai sàng lọc độc lập. Sau khi có kết quả, ghép theo record_id, tính tỷ lệ đồng thuận bằng số quyết định trùng nhau chia cho số bản được cả hai bên đánh giá, và báo số bản bất đồng thực tế. Giữ Unsure là một trạng thái riêng khi đối chiếu.

### Rà lại các bản Unsure · 10/12/2026

- Rà cả 77 bản Unsure bằng tiêu đề, abstract và metadata hiện có. Khi cần, đối chiếu thêm đúng thông tin công bố, tập đánh giá hoặc vai trò SAST với hồ sơ tác giả, bài công bố hay tài liệu của benchmark. Các tiêu chí IC-E, EC-S, EC-N và EC-A thuộc vòng toàn văn.
- **31** bản chuyển sang EXCLUDE sau khi có căn cứ (IC-T = 3; EC-O = 4; IC-P = 19; IC-I = 5). **13** bản chuyển sang INCLUDE. Còn **33** bản cần xác minh (EC-O? = 1; IC-I? = 6; IC-P? = 13; IC-T? = 13). Mỗi quyết định được cập nhật có mã trước khi rà, bằng chứng và nguồn tại hồ sơ sàng lọc nội bộ.
- Sau lượt rà này, phễu chính có **53 INCLUDE**, **220 EXCLUDE** và **33 Unsure**. Hàng đợi toàn văn ở mốc này gồm 86 bản. Tổng EXCLUDE theo mã chính gồm IC-Y = 36, IC-L = 2, IC-T = 8, EC-O = 73, IC-P = 94 và IC-I = 7.
- Giữ 61 ID trong mẫu kiểm chéo độc lập để hai người đối chiếu cùng tập. Mẫu còn đủ cả ba nhóm quyết định sau khi rà lại.

### Xác minh bổ sung 33 bản Unsure · 10/12/2026

- Kiểm tra 33 bản còn Unsure theo DOI và tên tác giả. Đối chiếu hồ sơ xuất bản, bản tác giả, mô tả tập đánh giá và các mục phương pháp liên quan. Với các bài có trong hồ sơ cũ, đối chiếu thêm bằng chứng theo DOI trong bản lưu sàng lọc ngày 10/12/2026. Đợt rà dùng các mã Vòng 1.
- **14** bản chuyển sang EXCLUDE sau khi có căn cứ (IC-T = 6; IC-P = 7; IC-I = 1). **4** bản chuyển sang INCLUDE. Còn **15** bản cần xác minh (IC-I? = 4; IC-P? = 6; IC-T? = 5). Mỗi quyết định được cập nhật có mã trước khi rà, bằng chứng và nguồn tại hồ sơ sàng lọc nội bộ.
- Sau lượt xác minh 33 bài, phễu chính có **57 INCLUDE**, **234 EXCLUDE** và **15 Unsure**. Hàng đợi toàn văn ở mốc này gồm 72 bản. Tổng EXCLUDE theo mã chính gồm IC-Y = 36, IC-L = 2, IC-T = 14, EC-O = 73, IC-P = 101 và IC-I = 8.
- Giữ 61 ID trong mẫu kiểm chéo độc lập để hai người đối chiếu cùng tập. Mẫu còn đủ cả ba nhóm quyết định sau khi rà lại.

### Xác minh 15 bản Unsure · 11/12/2026

- Đã kiểm tra từng bản trong nhóm 15 Unsure bằng hồ sơ xuất bản, tài liệu bộ thử, mô tả phương pháp hoặc artifact của tác giả. Với bản xác minh được là preprint, đối chiếu theo tiêu đề và tác giả để tìm ấn bản phản biện tính đến 11/12/2026. Các quyết định này có thể xét lại khi một ấn bản tương ứng được xác nhận.
- **7** bản chuyển sang EXCLUDE sau khi có căn cứ (IC-T = 5; IC-P = 1; IC-I = 1). **1** bản chuyển sang INCLUDE. Còn **7** bản cần xác minh (IC-I? = 3; IC-P? = 4). Mỗi quyết định được cập nhật có mã trước khi rà, bằng chứng và nguồn tại hồ sơ sàng lọc nội bộ.
- Kết quả vòng 1 hiện hành của phễu chính gồm **58 INCLUDE**, **241 EXCLUDE** và **7 Unsure**. Có 65 bài chuyển sang lấy toàn văn. Tổng EXCLUDE theo mã chính gồm IC-Y = 36, IC-L = 2, IC-T = 19, EC-O = 73, IC-P = 102 và IC-I = 9. [CSV vòng 1 hiện hành](02_after_screening_v1.csv)
- Giữ 61 ID trong mẫu kiểm chéo độc lập để hai người đối chiếu cùng tập. Mẫu còn đủ cả ba nhóm quyết định sau khi rà lại.


## Bước 5 · Đối chiếu toàn văn · 11/12/2026

- Đối chiếu **65 bài** bằng toàn văn. [Tải Papers.zip](papers/Papers.zip) từ thư mục `papers/` và giải nén tại thư mục SLR để tạo thư mục `Papers`. Các đường dẫn `Papers/...` trong CSV dùng thư mục sau khi giải nén.
- **53 hồ sơ có PDF cục bộ** (INCLUDE vòng 1 = 51, Unsure vòng 1 = 2). Có 52 PDF dùng trực tiếp ở Vòng 2 và một bản arXiv v5 của R0062. Quyết định R0062 dựa trên bản CCS trực tuyến. Trong đó có 11 bản arXiv nhận diện được mã phiên bản. Đường dẫn, số trang và thông tin phiên bản nằm trong [CSV Vòng 2](03_final_included.csv).
- R0094 (bài về IKOS) từng có tên trong danh sách thiếu PDF. Tệp 5 trang trong Papers khớp tiêu đề, bốn tác giả và thông tin kỷ yếu ICACT 2026. R0094 được tính vào nhóm có toàn văn.
- **12 hồ sơ tìm kiếm không truy xuất được toàn văn** (INCLUDE Vòng 1 = 7, Unsure = 5). Đã loại khỏi tập tổng hợp tại mốc chốt. Hồ sơ chưa xác nhận đủ các bước lấy bài để gán EC-A.

## Bước 6 · Sàng lọc toàn văn và ghi near_rq · 11/12/2026

- Đánh giá 65 bài chuyển từ vòng 1 theo Tab 1 của workbook IC/EC. Thứ tự xét là IC-Y → IC-L → IC-T → EC-O → IC-P → IC-I → IC-E → EC-S → EC-N. Với các bản tác giả, đối chiếu DOI và nơi công bố. Mỗi dòng có một mã loại chính, hoặc một mã kèm dấu hỏi khi đã đọc nhưng chưa xác minh được tiêu chí.
- **48 INCLUDE**, **4 EXCLUDE**, **1 Unsure** sau khi đọc toàn văn. **12 hồ sơ không truy xuất được toàn văn** được loại ở bước truy xuất. Số bài gán EC-A là 0. [CSV vòng 2](03_final_included.csv)
- 53 bài đã được kiểm tra bằng toàn văn. Với R0062, đánh giá trên PDF CCS 2026 có nội dung thực nghiệm khác bản arXiv v5 trong Papers. Bản CCS chỉ đánh giá phát hiện trong tập thử Java, PHP và JavaScript. Phần C/C++ đo khả năng sinh truy vấn, nên mã chính là IC-P. [Bản CCS](https://peng-hui.github.io/data/paper/ccs26:mocq.pdf)
- R0063 giữ Unsure (IC-P?). Bài mô tả đầu vào đa ngôn ngữ nhưng không xác định mẫu C/C++ nào được dùng trong phép đánh giá phát hiện ở §5.1. Ví dụ sửa lỗi C không xác minh thành phần tập thử đó.
- Đã tra cứu bổ sung 12 hồ sơ theo tiêu đề. Nguồn truy cập được chủ yếu là metadata, abstract, chương trình hội nghị hoặc artifact. Kết quả ghi trong danh sách truy xuất ở Bước 5.

| Mã loại chính vòng 2 | Số bài |
| --- | ---: |
| IC-E | 2 |
| IC-P | 2 |
| **Tổng EXCLUDE** | **4** |

### Độ gần với câu hỏi nghiên cứu

- P là dữ liệu Big-Vul trực tiếp dùng trong đánh giá C/C++. I là Flawfinder tham gia đánh giá hoặc làm đầu vào thực nghiệm. C là Cppcheck được đánh giá đối chiếu với Flawfinder. O là kết quả Accuracy hoặc thước đo phân loại nhị phân gần với RQ. Khi đơn vị đo khác, ghi rõ trong bằng chứng. Đánh dấu Không khi chưa thấy yếu tố nào trùng thực chất. Chỉ ghi near_rq cho INCLUDE.
- **R0204** đạt 3/4 yếu tố (I C O) và là ứng viên đọc để chọn seed. Bài so sánh trực tiếp Flawfinder và Cppcheck, có kết quả nhị phân ở cấp tệp trên dữ liệu khác Big-Vul. [Bài ESEM 2021](https://doi.org/10.1145/3475716.3475781)
- Chưa có preprint chỉ đăng arXiv đạt ngưỡng 3/4 để ghi ứng viên phản chứng Bước 12. Bản thảo có bản công bố đối chiếu được xét theo bản công bố.

## Bước 7 · Chọn seed và snowball một lượt · 14/12/2026

- Chọn **R0204**, *An Empirical Study of Rule-Based and Learning-Based Approaches for Static Application Security Testing*, ESEM 2021. Bài đã INCLUDE ở Vòng 2, khớp I, C và O, so sánh Flawfinder và Cppcheck trên mã C/C++ ở cấp tệp. Danh mục tham khảo có 68 mục trong PDF. Semantic Scholar Graph có 67 mục tham khảo và 84 trích dẫn, phù hợp khoảng 10–200 trích dẫn. Tính đến mốc kiểm tra có 14 trích dẫn/năm (84 chia 6 năm, tính cả năm xuất bản). Cả 48 bài phễu chính chỉ có R0204 đạt ít nhất 3/4 yếu tố nên không cần phá hòa. [Trang seed](https://www.semanticscholar.org/paper/4a32300bcb56923943512d7d667c68f8be97ca5e)
- Lấy đúng một trang cho mỗi hướng từ Graph API (`/references` và `/citations`, `limit=100`). Cả hai phản hồi đã trả hết dữ liệu sau khi chờ và thử lại khi gặp HTTP 429. Lướt 151 mục có phản hồi. Giữ 97 mục có năm ≥ 2020 để kiểm tiêu đề, gồm 13 hướng lùi và 84 hướng tiến. Sáu mục lùi thiếu năm là tài nguyên web hoặc tên công cụ. Seed có dưới 200 lượt trích dẫn nên không áp bộ lọc từ khóa P/I. [Bảng lướt tiêu đề và quá trình lọc](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/search-data/snowball-R0204.csv)
- Bỏ 7 lượt trùng EC-D theo DOI, tiêu đề hoặc đối chiếu bản thảo và bản công bố. Giữ các hồ sơ đã có ở tìm kiếm từ khóa. Hồ sơ bổ sung trong CSV 01 có `source` là `snowball-back` hoặc `snowball-fwd`, và `seed` ghi DOI R0204. Có trích dẫn xuất bản năm 2026, gồm SGRL (R0473). [CSV 01](01_all_records.csv)

| Seed (DOI) | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số INCLUDE cuối |
| --- | ---: | --- | ---: | ---: | ---: |
| 10.1145/3475716.3475781 | 1 | lùi | 67 | 4 | 0 |
| 10.1145/3475716.3475781 | 1 | tiến | 84 | 43 | 8 |

## Bước 8 · Lọc snowball và đối chiếu PRISMA · 14/12/2026

- Đối chiếu quan hệ trích dẫn với Semantic Scholar và nhận diện lại theo DOI hoặc tiêu đề trước khi dùng quyết định sàng lọc của cùng bài. 47 hồ sơ qua Vòng 1, loại 16, chuyển 31 sang Vòng 2. Có 20 hồ sơ đã đánh giá toàn văn, gồm 10 EXCLUDE, 2 Unsure và 8 INCLUDE. Loại khỏi tập tổng hợp 11 hồ sơ vì không truy xuất được toàn văn. [CSV Vòng 2](03_final_included.csv) · [PRISMA](prisma-flow.md)
- R0500 đạt 3/4 yếu tố P, I, C. Bài đánh giá Flawfinder và Cppcheck trên Big-Vul ở cấp dòng, báo precision và recall. [Bài IEEE ASE](https://doi.org/10.1109/ase56229.2023.00045)

## Chốt các hồ sơ không truy xuất được toàn văn · 14/12/2026

- Loại khỏi tập tổng hợp **23 hồ sơ** (12 từ tìm kiếm từ khóa, 11 từ snowball). CSV 03 ghi `v2_decision = Không truy xuất được toàn văn` và `synthesis_decision = EXCLUDE` cho cả 23 hồ sơ. PRISMA đếm tại bước truy xuất để đối chiếu với các vòng sàng lọc. [CSV vòng 2](03_final_included.csv) · [PRISMA](prisma-flow.md)

## Bước 9 · Evidence Table và khoảng trống nghiên cứu · 14/12/2026

- Đối chiếu 56 mã INCLUDE trong CSV 03 với 56 dòng Evidence Table và đường dẫn PDF. Các giá trị chưa xác minh giữ ký hiệu N/A. Đối chiếu R0204, R0500, R0005, R0208, R0016 và R0478 với RQ về tập dữ liệu, công cụ, đơn vị phân loại và chỉ số. [Evidence Table](evidence-table.md)
- Kiểm chéo độc lập vẫn chờ người đánh giá thứ hai. Có 61 hồ sơ trong mẫu kiểm chéo Vòng 1. Phạm vi kết luận là tập tài liệu thu được đến mốc rà soát, với truy vấn Semantic Scholar có trạng thái PARTIAL.
