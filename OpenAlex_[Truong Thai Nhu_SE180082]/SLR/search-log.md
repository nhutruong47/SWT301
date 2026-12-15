# Search Log cá nhân

**Câu hỏi hiện tại:** Trong 100 hàm C/C++ dễ bị tổn thương đã chọn cố định từ Big-Vul, tỷ lệ xuất hiện (%) của từng nhóm CWE trong tập hàm mà Flawfinder không phát cảnh báo có khác với tỷ lệ của nhóm đó trong toàn bộ 100 hàm theo nhãn CWE công bố hay không?

## Phễu chính: OpenAlex

- **Thời điểm export:** 2026-12-07T09:26:32Z. **Số bản ghi trong export:** 153; không khẳng định đây là tổng hit của toàn bộ chỉ mục.
- **Cú pháp lưu trong nguồn:**

```text
("vulnerability detection" OR "software vulnerability" OR "vulnerable functions" OR "security vulnerabilities") AND ("static analysis" OR "static code analysis" OR "Flawfinder" OR "Cppcheck") AND ("accuracy" OR "precision" OR "recall" OR "evaluation" OR "benchmark" OR "comparison") AND ("C/C++" OR "C++" OR "C code" OR "C language" OR "C programming")
```

- Giữ chuỗi lịch sử để tái lập, không coi Cppcheck là đối chứng của RQ hiện tại. Không suy ra bộ lọc ở thời điểm truy xuất ngoài nội dung có trong export. IC-Y khi sàng lọc: 2015–2026.
- Trước phễu đếm được **2 bản trùng đã xác nhận** trong nhật ký: dòng nguồn **22 → 21** (SSRN/arXiv) và **88 → 92** (preprint/bản kỷ yếu AdaTaint). Tập làm việc còn **151**. Đây không phải tuyên bố đã loại hết mọi phiên bản trùng khác DOI; ba cặp cùng tiêu đề khác DOI còn lại cần xác minh. Không xóa dữ liệu gốc.
- R1 chính là nhãn đã ghi ở thời điểm lịch sử, với các tiêu chí sơ bộ lúc đó. Chưa tái duyệt độc lập toàn bộ theo PICOS mới. R2 giữ nhãn và lý do gốc sau khi đưa 2 EC-D về trước R1. Không đếm 70 bản OA bổ sung hoặc 9 seed của workbook nhóm vào phễu chính cá nhân.

## Seed cá nhân đề xuất

Chọn **P07 — [An Empirical Study of Static Analysis Tools for Secure Code Review](https://doi.org/10.1145/3650212.3680313)**, DOI `10.1145/3650212.3680313`. Bài **INCLUDE** vòng 2 (dòng gốc 53; V2 dòng 22), ISSTA 2024 và khớp **3/4 theo mức gần RQ**: **P** mã C/C++ có lỗ hổng và kết quả cấp hàm; **I** có Flawfinder; **O** báo cáo cảnh báo theo nhóm CWE (Bảng 5). **C** không khớp: không có mốc tỷ lệ CWE trên đúng toàn bộ mẫu 100 hàm Big-Vul. Đây là điểm gần, không phải bài đã trả lời RQ.

| Ứng viên INCLUDE | Gần RQ | Năm, loại | Citation trong export OpenAlex | Citation/năm (2026 − năm + 1) | Kết luận |
|---|---:|---|---:|---:|---|
| P07 | 3/4 (P, I, O) | 2024, hội nghị | 118 | 39,3 | Chọn; có I + O, gần RQ, trong khoảng 10–200 ở OpenAlex và thuộc ba năm 2024–2026. |
| P02 | 3/4 (P, I, O) | 2022, hội nghị | 248 | 49,6 | Dự phòng; trên khoảng ưu tiên 10–200 và cũ hơn. |
| P13 | 2/4 (P, I) | 2022, tạp chí | 26 | 5,2 | Không chọn; phép đo TinyOS không cung cấp kết quả đủ gần O. |

Citation ở trên là **OpenAlex** tại lúc export; truy vấn Semantic Scholar cho P07 trả HTTP 429. Chưa xác nhận citation trên Semantic Scholar/Google Scholar nếu giảng viên yêu cầu đúng nguồn đó. Chưa xác nhận lựa chọn độc lập của thành viên hay seed của người khác.

## Snowball một lượt từ P07

Dùng lại **snapshot cạnh OpenAlex ngày 10/12/2026**, chỉ lấy các cạnh của P07 (`W4402457571`). Backward: `referenced_works` của seed. Forward: `works?filter=cites:W4402457571`. Đây là lượt rà lại theo một seed từ dữ liệu đã lưu, **không phải lần tra cứu mới trên Semantic Scholar**. Không chạy Snowball S2 và không dùng paper mới làm seed. “S2” trong bảng kiểm PRISMA là tên biến số hồ sơ sang vòng full-text, không phải Snowball vòng 2.

| Seed (DOI) | Vòng | Hướng | ID snapshot | Số đã lướt sau lọc năm 2015–2026 | Khớp nguồn gốc, bỏ trước khi thêm | Số thêm vào 01 | Số INCLUDE |
|---|---:|---|---:|---:|---:|---:|---:|
| 10.1145/3650212.3680313 | 1 | Lùi (`snowball-back`) | 45 | 35 | 2 | 7 | 2 |
| 10.1145/3650212.3680313 | 1 | Tiến (`snowball-fwd`) | 116 | 116 | 2 | 13 | 1 |
| | | **Tổng** | 161 | 151 | 4 | **20** | **3** |

Lướt tiêu đề và chỉ thêm ứng viên có tín hiệu về SAST, cảnh báo bảo mật hoặc lỗ hổng mã nguồn; chưa rõ C/C++ thì giữ để xem abstract. Bỏ tiêu đề rõ ngoài chủ đề hoặc đã có ở phễu chính (bốn dòng nguồn 4, 6, 59, 80). Sau khi thêm mới dùng title/abstract và metadata để sàng lọc V1; V2 dựa bằng chứng toàn văn đã có, giữ `UNSURE` nếu thiếu. Nhãn loại và lý do nằm trong 02/03; không loại chỉ vì một nguồn trả lỗi. Có **3 INCLUDE** với bằng chứng lần lượt tại E14 trong [Evidence Table](evidence-table.md) (lùi), E16 (lùi), E19 (tiến). E14 và E16 dùng chương luận án tác giả tương ứng, không phải PDF bài nhà xuất bản.

## Kiểm chéo cá nhân

Đã tạo [phiếu vòng 1 không lộ quyết định cũ](crosscheck-r1-blind.csv): 34/171 hồ sơ (19,9%), gồm 30 từ phễu chính và 4 từ P07. Lấy mẫu ngẫu nhiên phân tầng không hoàn lại, seed ghi trong nhật ký cá nhân trên máy; mỗi tầng xếp theo `record_id` trước khi lấy mẫu. Phân tầng theo nguồn và nhãn V1 (INCLUDE/UNSURE hoặc EXCLUDE). Đây là **số được chọn**, không phải số đã kiểm. Theo xác nhận của Như, hai bên đã kiểm xong; chưa có số hồ sơ đã kiểm, số bất đồng hoặc tỷ lệ đồng thuận để ghi vào [biên bản kiểm chéo](crosscheck.md).

Bản phiếu trên GitHub không sao chép tóm tắt nguồn. Người kiểm dùng bản cá nhân gửi riêng nếu cần tóm tắt, hoặc tra DOI/URL.
