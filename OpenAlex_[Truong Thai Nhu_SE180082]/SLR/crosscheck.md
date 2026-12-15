# Phiếu kiểm chéo cá nhân

**Trạng thái: hai bên đã kiểm xong, theo xác nhận của Như.** Có hai lượt riêng: Vỹ Thuận kiểm bài của Như và Như kiểm bài của Vỹ Thuận. Ngày kiểm và kết quả đối chiếu chi tiết của từng lượt chưa được cung cấp để ghi vào biên bản.

**Lượt Vỹ Thuận kiểm bài của Như** được ghi dưới đây. **Lượt Như kiểm bài của Vỹ Thuận** xem [biên bản riêng](crosscheck-vy-thuan.md); số liệu rà có AI hỗ trợ trong đó không thay cho kết quả chốt của hai sinh viên.

## 1. Kiểm sàng lọc vòng 1

Gửi **chỉ** [phiếu 34 hồ sơ](crosscheck-r1-blind.csv) và tiêu chí IC/EC trong Proposal, không gửi quyết định/lý do cũ trước khi người kiểm nộp kết quả. Bản công khai có tiêu đề, DOI/URL và cột trống cho quyết định độc lập (`INCLUDE`, `EXCLUDE`, `UNSURE`) và lý do. Gửi riêng bản có tóm tắt hoặc để người kiểm tra DOI/URL. Có 13/34 hồ sơ thiếu tóm tắt trong bản lưu; tóm tắt trống không tự động là EXCLUDE.

Sau khi nhận phiếu, ghép với CSV 02 theo `record_id`. Ghi số đã kiểm, số khác nhau và tỷ lệ đồng thuận = số trùng nhãn / số hồ sơ có hai quyết định. Giữ nhãn trước đối chiếu; ghi cách giải quyết bất đồng riêng. Vì phễu chính giữ nhãn R1 lịch sử, nếu người kiểm áp dụng RQ hiện tại thì phải ghi rõ khác biệt giao thức khi diễn giải tỷ lệ.

| Đã kiểm | Trùng nhãn | Bất đồng | Tỷ lệ | Ghi chú |
|---:|---:|---:|---:|---|
| Chưa có số xác nhận | Chưa báo | Chưa báo | Chưa tính | Phiếu có 34 hồ sơ chọn trước; không mặc định cả 34 đã được kiểm. |

## 2. Kiểm trích xuất Evidence Table

Mẫu chuẩn bị trước là 4/16 bài (25%, làm tròn lên từ 20%). Chưa được cung cấp danh sách bài người kiểm thực sự đã đối chiếu hoặc các ô lệch. Gửi PDF và tên các trường cần trích; chưa cho xem số đã trích. Trích thử E01, E07, E11 để thống nhất mẫu số, đơn vị và cách dẫn bảng/hình; sau đó kiểm độc lập đủ 4 bài và ghi từng ô lệch. E01, E07 ưu tiên vì đạt 3/4 Gần RQ; E14 đối chiếu trên chương luận án, không dùng số trang của bản tạp chí. Nếu hơn 10% ô được kiểm bị lệch, người trích rà lại toàn bộ bảng.

| Mã | Record ID | Paper | PDF | Kết quả từng bài |
|---|---|---|---|---|
| E01 | OA-005 | [An empirical study on the effectiveness of static C code analyzers for vulnerability detection](https://doi.org/10.1145/3533767.3534380) | Dùng bản đọc gửi riêng | Chưa báo |
| E07 | OA-052 | [An Empirical Study of Static Analysis Tools for Secure Code Review](https://doi.org/10.1145/3650212.3680313) | Dùng bản đọc gửi riêng | Chưa báo |
| E11 | OA-072 | [iDetect for vulnerability detection in internet of things operating systems using machine learning](https://doi.org/10.1038/s41598-022-21325-x) | Dùng bản đọc gửi riêng | Chưa báo |
| E14 | P07-157 | [An empirical study of security warnings from static application security testing tools](https://doi.org/10.1016/j.jss.2019.110427) | Dùng bản đọc gửi riêng | Chưa báo |

**Phiếu trích độc lập:** người kiểm điền bảng này trước khi đối chiếu Evidence Table. Ghi `N/A` nếu không xác minh được; ghi `không so` chỉ khi bài không có đối chứng. Không suy ra số lượng nếu nguồn không nêu.

| Mã | Tool/LLM | Dataset và cỡ mẫu | Metric, đơn vị và mẫu số | Đối chứng | Kết quả + bảng/hình/trang | Code | Hạn chế tác giả | Gần RQ (P/I/C/O) | Tin cậy (4 câu) |
|---|---|---|---|---|---|---|---|---|---|
| E01 | | | | | | | | | |
| E07 | | | | | | | | | |
| E11 | | | | | | | | | |
| E14 | | | | | | | | | |

**Biên bản sau đối chiếu:**

| Mã/ô | Giá trị người trích | Giá trị người kiểm | Bảng/hình và trang PDF | Cách thống nhất |
|---|---|---|---|---|
| Chưa có | | | | |
