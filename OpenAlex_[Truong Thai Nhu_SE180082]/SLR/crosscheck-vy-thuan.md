# Rà soát chéo bài SLR của Vỹ Thuận

**Trạng thái: hai bên đã kiểm xong, theo xác nhận của Như.** Các bảng và số liệu dưới đây ghi lại lượt rà có AI hỗ trợ trước đó. Ngày kiểm, số nhãn trùng/khác và các chỉnh sửa mà hai sinh viên chốt chưa được cung cấp; không lấy số rà sơ bộ thay cho kết quả chốt.

**Bản được rà:** [nhánh của Vỹ Thuận tại commit `94db789`](https://github.com/nhutruong47/SWT301/tree/94db7896daf4d28bfea13f16f7cd47313e8923dd/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D), đúng nhánh trong ảnh. Đây là bài về **Accuracy cấp hàm của Flawfinder và Cppcheck trên 50 cặp trước/sau vá**, khác RQ phân bố CWE của người rà. Vòng 1 áp dụng IC/EC của **bài được rà** (mốc năm 2020), không dùng tiêu chí năm 2015 của bài Như.

## 1. Rà mẫu sàng lọc vòng 1

- Bài gốc ghi đã chọn 61/306 hồ sơ phễu chính, seed `20261210`, nhưng không thấy phiếu mẫu trên nhánh được rà. Không tuyên bố đã kiểm đúng 61 ID cũ.
- Lấy **mẫu mới 71/353 (20,1%)**, gồm 61 hồ sơ tìm từ khóa và 10 hồ sơ snowball. Seed `20261215`; phân tầng theo nguồn và ba nhãn V1, chia tỷ lệ theo phần dư lớn nhất, xếp ID trước khi lấy ngẫu nhiên không hoàn lại, rồi trộn thứ tự. Khi ra nhãn sơ bộ, phiếu không có nhãn và lý do của tác giả. Hai hồ sơ trong mẫu thiếu tóm tắt.
- [CSV đối chiếu 71 hồ sơ](crosscheck-vy-thuan-r1.csv) đã ghép nhãn **sau khi chấm sơ bộ**. Không dùng nó làm phiếu mù cho người kiểm mới. `Unsure` và `UNSURE` được coi là cùng nhãn.

| Nhãn V1 của tác giả ↓ / Nhãn rà sơ bộ → | INCLUDE | EXCLUDE | UNSURE |
|---|---:|---:|---:|
| INCLUDE | 11 | 0 | 3 |
| EXCLUDE | 1 | 42 | 8 |
| UNSURE | 0 | 2 | 4 |

**Trùng nhãn: 57/71 (80,3%); khác: 14/71 (19,7%).** Đây là tỷ lệ trùng với **nhãn rà có AI hỗ trợ**, không phải độ đồng thuận giữa hai sinh viên. Không sửa quyết định của tác giả. Phần lớn khác biệt liên quan tới xử lý thông tin chưa đủ.

| Ưu tiên | Ví dụ | Cách đối chiếu trước khi thống nhất |
|---|---|---|
| Ngôn ngữ thân bài | R0033: tác giả loại IC-L; tóm tắt tiếng Anh khiến lượt rà R1 giữ lại. | Kiểm ngôn ngữ toàn văn thực tế; tóm tắt tiếng Anh không chứng minh thân bài tiếng Anh. |
| Loại và năm ấn phẩm | R0149, R0208, R0628, R0641. | Dùng DOI/hồ sơ nhà xuất bản. Thống nhất khi nào preprint chỉ là bản ghi chưa xác minh (`UNSURE`), khi nào đã đủ bằng chứng để loại IC-T. |
| Phạm vi C/C++ và vai trò SAST | R0229, R0304, R0333, R0456, R0467. | Không suy từ Android, IoT hoặc chữ SAST rằng thí nghiệm có nhánh mã nguồn C/C++. Giữ `UNSURE` nếu bằng chứng không đủ; thiếu tóm tắt không tự động là EXCLUDE. |

## 2. Đối chiếu trích xuất với toàn văn

Đã đối chiếu **12/56 bài (21,4%)**, ưu tiên R0204 và R0500 vì đạt 3/4 Gần RQ trong bài Vỹ Thuận. **Phạm vi thực tế: 12 ô Kết quả**, kiểm số liệu, đơn vị và vị trí trong PDF; **chưa kiểm toàn bộ cột của 12 bài**. Trang dưới đây là trang của bản PDF dùng đối chiếu. Không dùng một nguồn thay cho bản khác nếu chưa khớp tiêu đề và kết quả. Không gộp các metric khác nhau.

| Paper / ô | Giá trị tác giả ghi | Giá trị đối chiếu với PDF | Nhận xét / cách thống nhất đề xuất |
|---|---|---|---|
| R0204 — Kết quả | OpenSSL: Flawfinder P 0,455, R 0,732; Cppcheck P 0,735, R 0,703. | [Bản tác giả](https://arxiv.org/abs/2107.01921v2), Bảng 2, PDF tr. 6: khớp cả bốn số; đây là đánh giá **cấp tệp**. | Giữ số và ghi rõ cấp tệp; không diễn giải thành Accuracy cấp hàm. |
| R0500 — Kết quả | Cppcheck P/R 11,9%/2,3%; Flawfinder P/R 3,9%/2,8%. | [PDF tác giả](https://zhangj111.github.io/files/ASE23_VulTeller.pdf), Bảng II, PDF tr. 7: khớp bốn số; đây là **định vị dòng/câu lệnh**. | Giữ; khác đơn vị và chỉ số so với RQ của Vỹ Thuận. |
| R0005 — Kết quả | CommSCA bỏ sót 47%, 70%, 64%, 80% theo bốn kịch bản. | Bản đọc có DOI [10.1145/3533767.3534380](https://doi.org/10.1145/3533767.3534380), §5.1, PDF tr. 7: khớp tỷ lệ theo thứ tự S1‑1, S1‑2, S2‑1 và S2‑2; mẫu 192 lỗ hổng. | Giữ; không gán bốn tỷ lệ này cho Flawfinder. |
| R0079 — Kết quả | Hai tác tử tổng quát có recall 59,55% và precision 32,19% trên C/C++ kiểm soát. | Bản tác giả, [DOI bài báo](https://doi.org/10.1109/tse.2026.3742453), PDF tr. 7: đoạn dẫn Bảng IV ghi 131/220 và 131/407. | Giữ; đây là số gộp của hai tác tử trong bài, không phải số của một công cụ SAST. |
| R0096 — Kết quả | PrimeVul C/C++: P 0,75; R 0,80; F1 0,78. | [DOI bài báo](https://doi.org/10.1145/3846196), Bảng 5, PDF tr. 23: khớp hàng VulWeaver + DeepSeek V3.2. | Giữ; nêu cấu hình nếu tách hàng theo mô hình. |
| R0182 — Kết quả | Một SAST cảnh báo tại hàm lỗi trong 52% VCC. | [DOI bài báo](https://doi.org/10.1145/3650212.3680313), Hình 3 và diễn giải, PDF tr. 6: khớp 52% ở kịch bản S5, cảnh báo trong **ít nhất một** hàm dễ tổn thương. | Giữ số; ghi rõ mẫu số là VCC và thêm tên kịch bản S5. |
| R0193 — Kết quả | Cppcheck precision 68%, recall 13%, Accuracy 46%. | [Bản tác giả](https://arxiv.org/abs/2503.09433v2), Bảng 3, PDF tr. 11: khớp hàng Cppcheck 2.13.0 trên benchmark 250 ca C. | Giữ nguyên chỉ số tác giả báo, không tính lại theo thiết kế khác. |
| R0321 — Kết quả | 17.268 luồng bị gắn cờ trên 269 gói; 5.813 luồng TP trên 116 gói. | [DOI bài báo](https://doi.org/10.1109/eurosp63326.2025.00018), Bảng 4, PDF tr. 8 và §4.2.2, PDF tr. 9: khớp số luồng và số gói. | Giữ; số luồng không phải số lỗ hổng phân biệt. |
| R0475 — Kết quả | BV‑LOC: VulTeller P/R/F1 38,9%/55,6%/45,8%; có 1.082 hàm test, lệch 1 giữa tổng cột và mô tả. | [Bản tác giả](https://arxiv.org/abs/2404.00287), Bảng III, PDF tr. 8: khớp P/R/F1; Bảng II, tr. 6: 8.648 + 1.082 + 1.082 = 10.812, còn văn xuôi tr. 5 ghi 10.811. | Giữ chú thích chênh lệch của nguồn; không tự sửa số của tác giả. |
| R0478 — Kết quả | Big‑Vul cấp hàm: P 97,75%, R 88,52%, F1 92,77%, trung vị 5 lần chạy. | [PDF tác giả](https://michaelfu1998-create.github.io/papers/deepvulmatch.pdf), § phương pháp tr. 10 và Bảng II tr. 11: khớp số, đơn vị và cách báo trung vị. | Giữ; không suy ra Accuracy từ P/R/F1. |
| R0480 — Kết quả | 89% gói biên dịch thành công không có cảnh báo ánh xạ CWE; trung vị 0; p = 0,4807. | [Bản tác giả](https://arxiv.org/abs/2409.18530v2), PDF tr. 4 và Bảng II tr. 6: khớp; đơn vị là **gói** trong tập đã biên dịch. | Giữ; không so trực tiếp với hàm Big‑Vul. |
| R0506 — Kết quả | LineVD F1 0,360, recall 0,533, precision 0,271; IVDetect F1 0,176. | [Bản tác giả](https://arxiv.org/abs/2203.05181), Bảng 2, PDF tr. 8: khớp số ở phép phân loại **câu lệnh**. | Giữ; không coi là kết quả cấp hàm. |

**Kết quả trong phạm vi 12 ô:** chưa thấy số liệu báo khác PDF; R0182 nên làm rõ kịch bản và mẫu số. R0208 được thử truy xuất nhưng đường dẫn PDF không tải được trong lần rà này, nên **không** tính vào 12 bài đã đối chiếu. Đây chưa phải tỷ lệ lệch của toàn bộ bảng; chưa có biên bản thống nhất giữa hai sinh viên. Khi hai người kiểm đủ các cột theo mẫu, đếm số ô lệch trên tổng ô đã kiểm và áp dụng ngưỡng 10% theo hướng dẫn lớp.

## 3. Checklist và ghi chú cho RBL‑2

- PRISMA khớp CSV: 306 bản tìm từ khóa + 47 snowball; vòng 1 loại 257, còn 96 sang truy xuất; 23 chưa truy xuất, 14 EXCLUDE sau đánh giá, 3 UNSURE và **56 INCLUDE (48 + 8)**. Số 23 là tình trạng truy xuất, không tự đổi thành mã EC-A.
- Evidence Table có đúng 56 ID INCLUDE; 10 cột đều có nội dung. Có 56/56 ô Gần RQ, Tin cậy và Đối chứng; cột Kết quả có số thực ở hơn nửa số dòng. Điểm Tin cậy mới kiểm sự hiện diện, chưa chấm lại từng bài. Search Log ghi truy vấn Semantic Scholar và một lượt snowball từ R0204; truy vấn từ khóa được đánh dấu PARTIAL.
- **RBL‑2 của Vỹ Thuận:** R0204 là bằng chứng cấp tệp, R0500 là bằng chứng cấp dòng. Chưa thấy hai bài này trả lời trực tiếp Accuracy cấp hàm theo cặp trước/sau vá. Không kết luận toàn bộ tài liệu không có phản chứng; chưa chạy lớp tìm bổ sung.
- **RBL‑2 của người rà:** R0500 là ứng viên ngoài tập 16 bài cá nhân vì có Big‑Vul và Flawfinder, nhưng đo định vị dòng chứ không so tỷ lệ nhóm CWE giữa tập hàm không cảnh báo và toàn bộ mẫu. Nguồn phát hiện là bản rà bài Semantic Scholar của Vỹ Thuận. Không cộng bài này vào tập INCLUDE của người rà khi chưa qua IC/EC.
- **Cần bổ sung vào hồ sơ:** ngày kiểm, số hồ sơ đã kiểm và số nhãn trùng/khác, các ô trích xuất đã đối chiếu hoặc chỉnh cùng kết quả thống nhất của từng lượt. Xem [biên bản bài của Như](crosscheck.md) cho lượt Vỹ Thuận kiểm.
