# RBL‑2 — Kiểm chứng RQ cá nhân

Nguồn cá nhân chính: OpenAlex.

**Trạng thái:** đã đối chiếu RQ với hai ứng viên gần nhất trong 16 bài INCLUDE hiện tại. Chưa làm lớp tìm bổ sung L1/L2/L3 và chưa chốt phản chứng. Tệp này không báo cáo kết quả chạy Flawfinder.

## Câu hỏi đang kiểm

Trong một mẫu cố định 100 hàm C/C++ dễ bị tổn thương từ Big‑Vul, tỷ lệ từng nhóm CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo khác thế nào so với tỷ lệ của nhóm đó trên toàn bộ cùng mẫu, theo nhãn CWE công bố?

Để trả lời trực tiếp RQ, một nghiên cứu cần đồng thời có dữ liệu hàm Big‑Vul gán nhãn CWE, chạy Flawfinder, lấy toàn bộ cùng mẫu làm mốc, và báo số đếm hoặc tỷ lệ từng nhóm CWE trong tập hàm không cảnh báo. Số lần phát hiện, F1 hoặc số commit nhận cảnh báo không tự thay thế các tỷ lệ đó.

## Đối chiếu ứng viên từ nguồn cá nhân

| Ứng viên | Nguồn và bằng chứng | Chỗ tương đồng | Điều còn khác | Trạng thái |
|---|---|---|---|---|
| **E01 — Lipp et al. (2022)** | OpenAlex gốc · [DOI](https://doi.org/10.1145/3533767.3534380) · Hình 5–8, PDF tr. 8–9. | 3/4 (P, I, O): có benchmark mã C, chạy Flawfinder và đối chiếu cảnh báo ở cấp hàm. | Các tỷ lệ liên quan tới phát hiện lỗ hổng và hàm có cảnh báo trên benchmark khác; không so phân bố CWE của tập hàm Big‑Vul không cảnh báo với toàn mẫu cố định. | Chưa thấy trả lời trực tiếp RQ. |
| **E07 — Charoenwet et al. (2024)** | OpenAlex gốc · [DOI](https://doi.org/10.1145/3650212.3680313) · Bảng 5, PDF tr. 7. | 3/4 (P, I, O): chạy Flawfinder trên mã C/C++, nhóm theo CWE và xem cảnh báo tại hàm có lỗ hổng. | Số ở S8/S6 là số **commit** có cảnh báo ở tất cả hoặc ít nhất một hàm có lỗ hổng. Đó không phải phân bố CWE theo **hàm** trong tập không cảnh báo của cùng mẫu Big‑Vul. | Chưa thấy trả lời trực tiếp RQ. |

Xem [Evidence Table](evidence-table.md) và [ma trận P/I/C/O cá nhân](rq-evidence-map.md#ma-trận-pico-cá-nhân) để truy vết điểm Gần RQ. Các bài ngoài tập INCLUDE, gồm preprint và hồ sơ UNSURE, chưa được rà đủ để lập danh sách phản chứng hoàn chỉnh.

## Bước tiếp theo và kết luận tạm

- **Chưa thực hiện:** chọn và chạy một lớp tìm bổ sung L1, L2 hoặc L3 theo hướng dẫn của lớp. Khi chạy, ghi ngày, cơ sở dữ liệu/công cụ, câu truy vấn nguyên văn, số kết quả và từng ứng viên cùng lý do có hoặc không trả lời RQ. Không suy ra “không có kết quả” từ việc chưa tìm.
- **Kết luận tạm:** E01 và E07 hỗ trợ cách đo cảnh báo cấp hàm nhưng chưa trả lời phép so trên cùng mẫu Big‑Vul. Giữ nguyên RQ hiện tại; chưa tuyên bố GAP cho toàn bộ tài liệu. Nếu tìm được bài có cả cùng công cụ, kiểu dữ liệu, mốc và phép đo, ghi bằng chứng rồi báo giảng viên trước khi đổi RQ.
