# RBL‑2 — Kiểm chứng RQ cá nhân

**Trương Thái Như — SE180082** · Nguồn cá nhân chính: OpenAlex.

**Trạng thái:** đã đối chiếu các bài gần RQ và chạy một lượt tìm bổ sung có mục tiêu trên OpenAlex. Có bài đã chạy Flawfinder trên Big‑Vul; trong bằng chứng đã đối chiếu, chưa thấy bài báo cáo đúng phép so phân bố CWE của đề tài. Lượt này giới hạn ở trang đầu của mỗi truy vấn; chưa chạy Flawfinder, chưa làm pilot và chưa kết luận cho toàn bộ tài liệu.

## Câu hỏi đang kiểm

Trong một mẫu cố định 100 hàm C/C++ dễ bị tổn thương từ Big‑Vul, tỷ lệ từng nhóm CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo khác thế nào so với tỷ lệ của nhóm đó trên toàn bộ cùng mẫu, theo nhãn CWE công bố?

Để trả lời trực tiếp RQ, một nghiên cứu cần đồng thời có dữ liệu hàm Big‑Vul gán nhãn CWE, chạy Flawfinder, lấy toàn bộ cùng mẫu làm mốc, và báo số đếm hoặc tỷ lệ từng nhóm CWE trong tập hàm không cảnh báo. Số lần phát hiện, F1 hoặc số commit nhận cảnh báo không tự thay thế các tỷ lệ đó.

## Đối chiếu ứng viên từ nguồn cá nhân

| Ứng viên | Nguồn và bằng chứng | Chỗ tương đồng | Điều còn khác | Trạng thái |
|---|---|---|---|---|
| **E01 — Lipp et al. (2022)** | OpenAlex gốc · [DOI](https://doi.org/10.1145/3533767.3534380) · Hình 5–8, PDF tr. 8–9. | 3/4 (P, I, O): có benchmark mã C, chạy Flawfinder và đối chiếu cảnh báo ở cấp hàm. | Các tỷ lệ liên quan tới phát hiện lỗ hổng và hàm có cảnh báo trên benchmark khác; không so phân bố CWE của tập hàm Big‑Vul không cảnh báo với toàn mẫu cố định. | Chưa thấy trả lời trực tiếp RQ. |
| **E07 — Charoenwet et al. (2024)** | OpenAlex gốc · [DOI](https://doi.org/10.1145/3650212.3680313) · Bảng 5, PDF tr. 7. | 3/4 (P, I, O): chạy Flawfinder trên mã C/C++, nhóm theo CWE và xem cảnh báo tại hàm có lỗ hổng. | Số ở S8/S6 là số **commit** có cảnh báo ở tất cả hoặc ít nhất một hàm có lỗ hổng. Đó không phải phân bố CWE theo **hàm** trong tập không cảnh báo của cùng mẫu Big‑Vul. | Chưa thấy trả lời trực tiếp RQ. |

**Ứng viên ngoài tập 16 bài, phát hiện khi rà bài của Vỹ Thuận:** R0500 — [Learning to Locate and Describe Vulnerabilities](https://doi.org/10.1109/ase56229.2023.00045). Bảng II, PDF tr. 7, báo kết quả Flawfinder và Cppcheck ở cấp dòng/câu lệnh. Bài có dữ liệu gần phạm vi Big‑Vul và dùng Flawfinder, nhưng không đo tỷ lệ nhóm CWE trong tập hàm không cảnh báo so với toàn mẫu. Chưa có căn cứ coi là phản chứng hoặc tính vào 16 bài INCLUDE cá nhân. Nguồn phát hiện: [bản rà SLR của Vỹ Thuận](crosscheck-vy-thuan.md#3-checklist-và-ghi-chú-cho-rbl2); đây không phải lượt tìm L1/L2/L3.

Xem [Evidence Table](evidence-table.md) và [ma trận P/I/C/O cá nhân](rq-evidence-map.md#ma-trận-pico-cá-nhân) để truy vết điểm Gần RQ. Các bài ngoài tập INCLUDE, gồm preprint và hồ sơ UNSURE, chưa được rà đủ để lập danh sách phản chứng hoàn chỉnh.

## Lượt tìm bổ sung cá nhân — 15/12/2026

**Nguồn:** OpenAlex Works API, tìm theo từ khóa có mục tiêu. Giới hạn năm theo ngày công bố `2015-01-01` đến `2026-12-15`; đọc trang đầu theo thứ tự mặc định (`per_page=15`). Chưa có thông tin lớp L1/L2/L3 được phân công, nên ghi đúng hoạt động đã làm thay vì tự gán mã lớp.

| Mã | Chuỗi tìm nguyên văn | Tổng số OpenAlex báo | Số bản ghi lấy để lướt tiêu đề |
|---|---|---:|---:|
| Q1 | `Flawfinder Big-Vul CWE false negatives` | 66 | 15 |
| Q2 | `Flawfinder C C++ CWE coverage false negatives` | 125 | 15 |
| Q3 | `Big-Vul function-level static analysis Flawfinder CWE` | 80 | 15 |

**Phạm vi đã rà:** 45 lượt bản ghi ở ba trang đầu, gộp còn **30 ID OpenAlex khác nhau**. Tổng số hệ thống báo theo từng truy vấn không phải số bài đã đọc. Lượt gọi bổ sung để lấy tóm tắt hàng loạt bị giới hạn HTTP 429; vì thế chỉ đối chiếu sâu các ứng viên dưới đây bằng PDF địa phương, abstract truy cập được hoặc nguồn thứ cấp có ghi rõ. Không coi 30 bản ghi là 30 bài đã sàng lọc toàn văn, và không nhập lượt phản chứng này vào CSV hoặc PRISMA đã có.

### Ma trận phản chứng cho RQ cá nhân

**Quy ước:** ✓ = thấy đúng thành phần; `~` = có bằng chứng gần nhưng khác dữ liệu, đơn vị hoặc đầu ra; `—` = không khớp theo bằng chứng đã xem; `?` = chưa đủ căn cứ. **P:** hàm C/C++ dễ bị tổn thương từ Big‑Vul có nhãn CWE; **I:** chạy Flawfinder; **C:** tỷ lệ nhóm CWE trên toàn bộ cùng mẫu làm mốc; **O:** tỷ lệ nhóm CWE trong tập hàm Flawfinder chạy hợp lệ nhưng không cảnh báo. Đây là kiểm **khớp trực tiếp** với RQ, không phải điểm **Gần RQ** trong Evidence Table.

| Ứng viên · nguồn tìm | P | I | C | O | Bằng chứng và đánh giá phản chứng |
|---|:---:|:---:|:---:|:---:|---|
| **E01 — Lipp et al.**, OpenAlex gốc và Q2 | ~ | ✓ | — | ~ | [DOI](https://doi.org/10.1145/3533767.3534380), Hình 5–8: cảnh báo cấp hàm và phát hiện lỗ hổng trên benchmark khác. Không có phép so hai phân bố trên cùng mẫu Big‑Vul. |
| **E07 — Charoenwet et al.**, OpenAlex gốc | ~ | ✓ | — | ~ | [DOI](https://doi.org/10.1145/3650212.3680313), Bảng 5: nhóm CWE nhưng kết quả tính theo commit. Không thay được tỷ lệ trên tập hàm không cảnh báo. |
| **R0500 — VulTeller**, lượt rà SLR của Vỹ Thuận | ~ | ✓ | — | ~ | [DOI](https://doi.org/10.1109/ase56229.2023.00045), Bảng II: precision và recall của cảnh báo ở cấp dòng/câu lệnh. Chưa thấy phép đo tỷ lệ CWE của RQ. |
| **Yılmaz & Baydoğan (2026)**, Q1/Q3 · [OpenAlex W7218261049](https://openalex.org/W7218261049) | ✓ | ✓ | — | ~ | Đối chiếu PDF địa phương tr. 6–7, 11–12. Big‑Vul có **120 mẫu cân bằng (60 dễ bị tổn thương, 60 an toàn)**. Flawfinder có **14 TP, 8 FP, 52 TN, 46 FN** và **strict F1 = 0,342**. Phân tích theo CWE ở mục *Performance by CWE Type* và Hình 6 dành cho **Claude Sonnet 4.6 CoT**, không phải Flawfinder. Bài xác nhận phép chạy Flawfinder trên Big‑Vul đã có, nhưng chưa thấy báo cáo phân bố theo CWE trong tập Flawfinder không cảnh báo và mốc toàn mẫu. Chưa xác minh DOI; không thêm vào 16 INCLUDE đang giữ. |
| **Mind the Gap (P07-165)**, Q2 và snowball P07 · [DOI](https://doi.org/10.1145/3832783.3837435) | ? | ~ | ? | ~ | Bảng của Vỹ Thuận (R0270, Bảng 6, PDF tr. 9) ghi Flawfinder bao phủ **40 Top CWE C/C++** và Cppcheck **34**. Đây là bằng chứng thứ cấp về **độ phủ loại CWE**, không phải tỷ lệ theo hàm không cảnh báo; chưa xác nhận chạy trên Big‑Vul. Chưa mở trực tiếp đúng toàn văn trong lượt này, giữ `UNSURE`, không kết luận đã loại phản chứng. |
| **DiverseVul**, Q1/Q3 · [DOI](https://doi.org/10.1145/3607199.3607242) | ~ | ? | ? | ? | [Abstract tác giả](https://arxiv.org/abs/2304.00409) nêu dữ liệu hàm có nhãn CWE và đánh giá các kiến trúc học máy. Abstract không xác nhận phép chạy Flawfinder hay phép so của RQ; đây là bằng chứng nền về dữ liệu và phân nhóm. |
| **How Far Have We Gone… (VulBench)**, Q3 · [Abstract tác giả](https://arxiv.org/abs/2311.12420) | ~ | ? | ? | ? | Abstract nêu VulBench có hàm gán loại lỗi và có đối chứng phân tích tĩnh; không xác nhận phép chạy Flawfinder trên Big‑Vul hay hai phân bố trong RQ. Đối chiếu ở mức abstract, không kết luận từ toàn văn. |
| **IRIS**, Q1/Q2/Q3 · [Abstract tác giả](https://arxiv.org/abs/2405.17238) | — | ? | ? | ? | Benchmark chính trong abstract là **CWE‑Bench‑Java**, không phải tập hàm Big‑Vul C/C++. Không phải ứng viên phản chứng trực tiếp dựa trên abstract. |

## Kết luận cá nhân và phần còn phải xác nhận

- **Tính mới — giữ RQ, nhưng thu hẹp cách phát biểu GAP.** Không nói “chưa có nghiên cứu chạy Flawfinder trên Big‑Vul”: Yılmaz & Baydoğan đã làm ở mức baseline phân loại. Cách viết có căn cứ hơn: *Trong tài liệu đã kiểm tra, chưa thấy báo cáo đối chiếu tỷ lệ từng nhóm CWE trong tập hàm Big‑Vul mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo với tỷ lệ tương ứng trong toàn bộ cùng mẫu*. Khác biệt chính là **mốc C và kết quả O**, không chỉ vì đề tài chọn 100 thay vì 120 mẫu. Chưa xác nhận toàn văn *Mind the Gap*, nên kết luận vẫn tạm thời.
- **Khả thi — có thiết kế, chưa xác minh bằng chạy thử.** Cần khóa phiên bản Big‑Vul và Flawfinder, danh sách 100 hàm, quy tắc gộp CWE, cách xử lý nhãn không rõ và lỗi chạy. Mức `risk 0` là cấu hình công cụ, không phải ngưỡng hiệu ứng. Không tự đặt ngưỡng điểm phần trăm khi chưa có nguồn hoặc pilot được phép.
- **Đầu ra và phép kiểm dự kiến:** báo số đếm, mẫu số và chênh lệch điểm phần trăm; nếu không có hàm nào chạy hợp lệ mà không phát cảnh báo, không tính tỷ lệ tập con. Với phép kiểm Fisher hai phía theo nhóm, dùng bảng **thuộc nhóm/ngoài nhóm × có/không cảnh báo** trên các lượt chạy hợp lệ, không so tập con với toàn bộ mẫu như hai mẫu độc lập; hiệu chỉnh Holm cho các nhóm được kiểm. Ngưỡng nhóm đủ cỡ và kế hoạch chạy sẽ được chốt trong Proposal trước khi phân tích.
- **Việc tiếp theo:** xác nhận mã lớp tìm được giao nếu môn yêu cầu; thử truy xuất đúng toàn văn *Mind the Gap* qua nguồn phù hợp. Nếu tìm được bài thực sự khớp cả P/I/C/O, ghi nguồn và trao đổi với giảng viên trước khi sửa RQ. Chưa có phê duyệt Proposal hoặc dữ liệu thực nghiệm trong hồ sơ này.
