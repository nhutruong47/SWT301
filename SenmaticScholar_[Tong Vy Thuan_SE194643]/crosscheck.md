# RBL-1 · Kiểm chéo trích xuất của Trương Thái Như

**Ngày kiểm:** 15/12/2026. **Người lập:** Codex, hỗ trợ Tống Vỹ Thuận. **Trạng thái:** Đã đối chiếu mẫu với toàn văn. Các đề xuất chỉnh ô đang chờ Thuận và Như xác nhận.

Nguồn đối chiếu là [Evidence Table của Như](https://github.com/nhutruong47/SWT301/blob/9706cd3726716f51c5a0b5ddf7973ade77ccc9ad/OpenAlex_%5BTruong%20Thai%20Nhu_SE180082%5D/SLR/evidence-table.md) và [phiếu lấy mẫu](https://github.com/nhutruong47/SWT301/blob/9706cd3726716f51c5a0b5ddf7973ade77ccc9ad/OpenAlex_%5BTruong%20Thai%20Nhu_SE180082%5D/SLR/crosscheck.md) ở commit `9706cd3`.

## Mẫu và kết quả

Kiểm **4/16 bài (25%)** theo mẫu đã ghi trong phiếu. Làm tròn lên 20% của 16 cho ra 4 bài. E01 và E07 là hai bài được xếp Gần RQ 3/4 trong bản của Như. Phạm vi biên bản này là kiểm trích xuất. Kiểm sàng lọc vòng 1 theo phiếu riêng.

| Paper | Record ID | Toàn văn dùng để kiểm |
|---|---|---|
| E01 · Lipp et al. (2022) | OA-005 | PDF ISSTA 12 trang từ kho bài của Thuận. Đọc §2.2–§6, nhất là Bảng 1, 4 và Hình 5–6. [Bài công bố](https://doi.org/10.1145/3533767.3534380) |
| E07 · Charoenwet et al. (2024) | OA-052 | PDF ISSTA và bản tác giả arXiv v1. Đối chiếu Bảng 1–5, §3–4 và §6. [Bản tác giả](https://arxiv.org/pdf/2407.12241v1) |
| E11 · Al-Boghdady et al. (2022) | OA-072 | Bản công bố Scientific Reports. Đối chiếu phần đánh giá, Bảng 2–3, Discussion, Conclusion và Data Availability. [Toàn văn](https://pmc.ncbi.nlm.nih.gov/articles/PMC9556558/) · [PDF tr. 9](https://www.nature.com/articles/s41598-022-21325-x.pdf#page=9) |
| E14 · Aloraini et al. (2019) | P07-157 | Chương 3 trong luận án của tác giả. Bảng 3.3 nằm ở tr. 20 khi đếm riêng chương, tương ứng trang PDF 69 của cả luận án và trang in 51. [Chương 3](https://uwspace.uwaterloo.ca/bitstream/handle/10012/16359/Aloraini_Bushra.pdf#page=50) |

**Kết quả đối chiếu:** 6/36 ô lệch (**16,7%**). Mẫu số gồm 9 trường trích xuất trên mỗi bài, từ Tool/LLM đến Tin cậy. Cột Paper dùng để định danh. Mỗi ô chỉ tính một lần. Tỷ lệ trên 10%, nên theo quy định RBL-1, Như cần rà lại toàn bộ 16 dòng Evidence Table. Các số liệu chính được trích cho cả bốn bài đều khớp với toàn văn.

## Giá trị đối chiếu từ toàn văn

| Trường | E01 | E07 | E11 | E14 |
|---|---|---|---|---|
| Tool/LLM | Cppcheck, Flawfinder, Infer, CodeChecker, CodeQL và CommSCA. §2.2. | CodeChecker, CodeQL, Cppcheck, Flawfinder và Infer. §3.3. | iDetect dùng Random Forest. Ba công cụ SAST là Cppcheck, Flawfinder và RATS. Bảng 2–3. | RATS 2.4, Flawfinder 1.31, Cppcheck 1.76.1, PVS-Studio 6.13, Parasoft C/C++test 9.6.1 và Clang Static Analyzer 3.8. Bảng 3.1, PDF luận án tr. 57. |
| Dataset | 27 chương trình và 192 CVE. Mã chủ yếu là C, có Poppler là C++. Bảng 1, §3.1 và §5.1, PDF tr. 3–4, 7. | 92 dự án C/C++, 319 CVE và 815 commit gây lỗ hổng (VCC). Trong đó 697 commit có hàm dễ bị tổn thương. Bảng 1 và 3, PDF tr. 3–4. | TinyOS v2.1.2, 322 đoạn mã C/C++ trong tập kiểm thử, gồm 274 mẫu dễ bị tổn thương và 48 mẫu lành tính. PDF tr. 6, Bảng 3 tr. 9. | 116 dự án C++, lấy bản phát hành đầu tiên ở mỗi mốc 2012 và 2017. §3.4.1–3.4.3, PDF luận án tr. 55–57. |
| Metric | Tỷ lệ CVE được phát hiện có mẫu số 192 CVE. Tỷ lệ hàm bị đánh dấu dùng toàn bộ hàm làm mẫu số. S2-2 yêu cầu cảnh báo ở tất cả hàm liên quan và khớp lớp lỗ hổng. §4.2 và Bảng 4, PDF tr. 6. | S8/S6 đếm VCC có cảnh báo **cùng trụ CWE với lỗ hổng** tại tất cả/ít nhất một hàm dễ bị tổn thương. Tỷ lệ tính trên số VCC của trụ tương ứng. §4.1, Bảng 2, 4, 5. | Đếm nhãn dự đoán đa lớp và nhị phân. Có định nghĩa F1, precision, recall, FPR và các chỉ số của ma trận nhầm lẫn. Bảng 2–3 và Evaluation metrics. | Đếm cảnh báo còn, đổi, biến mất qua hai mốc và tính odds ratio theo nhóm SPK. §3.5.2 và Bảng 3.3. |
| Đối chứng | Sáu công cụ trên cùng benchmark. Có so từng công cụ và tổ hợp. §5.1–5.2. | Năm công cụ trên cùng các VCC. §4.2 so thêm cách sắp thứ tự hàm khi review. | So iDetect với Cppcheck, Flawfinder và RATS trên TinyOS. Bảng 2–3. | Sáu công cụ ở hai mốc. TP/FP được suy từ diễn biến cảnh báo và tác giả đọc thủ công một mẫu. §3.8. |
| Kết quả | CommSCA bỏ sót **80% của 192 CVE** ở S2-2. §5.1, PDF tr. 7 và Hình 6, tr. 8. | Với CWE-664, Flawfinder có **205/538 VCC (38%)** ở S8 và **249/538 VCC (46%)** ở S6. Bảng 5, PDF tr. 7. Mẫu số 538 tra ở Bảng 2, tr. 4. | Flawfinder gắn nhãn dễ bị tổn thương cho **107/322 đầu ra**. Tập gốc có **274 mẫu dương**. Bảng 3 báo tổng theo nhãn, nên chưa đủ để suy ra TP hoặc recall của Flawfinder. | Flawfinder có **2.801/3.250 (86,18%)** cảnh báo Code Quality (CQ) ở trạng thái còn lại. Bảng 3.3, PDF luận án tr. 69. |
| Code | Bài dẫn gói tái lập gồm kịch bản đánh giá và dữ liệu. PDF tr. 2. [Zenodo](https://doi.org/10.5281/zenodo.6515687) | Hai DOI trong tài liệu tham khảo [35–36] của arXiv v1 lần lượt chỉ khung benchmark và bộ dữ liệu của bài. [Benchmark](https://doi.org/10.5281/zenodo.10259921) · [Bộ dữ liệu](https://doi.org/10.5281/zenodo.10364119) | Data Availability dẫn kho iDetect. Thư mục RF-iDetect có hai notebook và các CSV TinyOS. Bài ghi có thể liên hệ tác giả khi cần. [Kho iDetect](https://github.com/idetect2022/iDetect/tree/main/RF-iDetect) | §3.8 và tài liệu [43] của luận án dẫn kho tái lập. URL cũ chuyển sang kho SAST_Warnings, có thư mục `RQ1`, `RQ2`, `RQ3` và `scripts`. [Kho tái lập](https://github.com/BushraAloraini/SAST_Warnings) |
| Hạn chế tác giả nêu | Khả năng khái quát sang chương trình và công cụ ngoài benchmark còn hạn chế. §6, PDF tr. 9. | Kết quả phụ thuộc vào bộ quy tắc mặc định và việc nhóm thủ công cảnh báo theo trụ CWE. §6, PDF tr. 11. | Các công cụ dùng hỗ trợ gán nhãn có thể bỏ sót CWE. Nghiên cứu giới hạn ở mã C/C++ của IoT OS cho thiết bị cấu hình thấp. Discussion và Conclusion, PDF tr. 9–10. | Diễn biến cảnh báo chỉ là chỉ dấu cho TP/FP. Chưa biết lý do lập trình viên sửa mã hoặc họ có chạy các công cụ đó hay không. §3.8, PDF luận án tr. 78. |
| Gần RQ | P, I, O theo cách chấm độ gần trong bảng của Như. Có cảnh báo theo hàm, thiếu phép so phân bố CWE trên cùng mẫu Big-Vul. | P, I, O theo cách chấm độ gần. S8/S6 đo trên commit có cảnh báo ở hàm. Mốc toàn mẫu Big-Vul còn thiếu. | P, I. Đơn vị là đoạn mã. Bảng 3 cung cấp tổng theo nhãn dự đoán. | P, I theo cách hiểu P bao gồm dữ liệu cảnh báo bảo mật C++. Dữ liệu theo tệp/dòng và dùng nhóm SPK. |
| Tin cậy | Bằng chứng rõ cho Q2–Q4. Q1 cần thống nhất cách tính số lượt chạy. §4–5 mô tả bốn kịch bản và các lần thử lại CodeQL, chưa xác minh số lượt lặp chung. | 3/4. Có cỡ mẫu, đối chứng và định nghĩa đo. Số lượt lặp riêng chưa được xác minh. | 3/4. Có cỡ mẫu, đối chứng và định nghĩa đo. Số lượt lặp phép so trên TinyOS chưa được xác minh. | 4/4 nếu Q1 tính thiết kế chạy từng công cụ trên hai bản phát hành đã chỉ rõ. Cỡ mẫu, đối chứng và cách đo có nguồn. |

## Biên bản các ô lệch

| Paper · Ô | Như ghi | Giá trị kiểm từ toàn văn | Đề xuất thống nhất |
|---|---|---|---|
| E01 · Dataset | Benchmark mã C, 27 chương trình, 192 CVE. | 27 chương trình và 192 CVE khớp. Poppler là chương trình C++ duy nhất trong benchmark. §5.1, PDF tr. 7. | Ghi “192 CVE trong 27 chương trình, chủ yếu viết bằng C và có Poppler viết bằng C++”. |
| E01 · Kết quả | CommSCA bỏ sót 80% ở S2-2. Dẫn §5.1 và Hình 5. | Con số 80% nằm ở §5.1. Hình 5 phân tách theo chương trình. Hình 6 biểu diễn kết quả trên toàn benchmark. PDF tr. 7–8. | Giữ 80% và mẫu số 192 CVE. Đổi dẫn hình tổng hợp sang Hình 6. |
| E07 · Metric | Tỷ lệ commit có cảnh báo ở tất cả hoặc ít nhất một hàm dễ bị tổn thương, theo nhóm CWE. | S8/S6 yêu cầu cảnh báo có trụ CWE khớp trụ của lỗ hổng. Trường hợp cảnh báo bất kỳ thuộc S7/S5. Bảng 4–5, PDF tr. 6–7. | Ghi điều kiện cùng trụ CWE, đơn vị VCC và mẫu số của trụ. Giữ hai kết quả của Flawfinder và ghi rõ mẫu số 538. |
| E11 · Code | N/A, mã và dữ liệu có thể yêu cầu từ tác giả. | Data Availability có URL kho iDetect. Đã xác minh thư mục RF-iDetect có notebook và CSV TinyOS_Evaluation. [Kho iDetect](https://github.com/idetect2022/iDetect/tree/main/RF-iDetect) | Thêm URL kho tác giả và giữ ghi chú về điều kiện tiếp cận mã/dữ liệu theo bài. |
| E11 · Hạn chế | N/A, chưa xác minh đoạn nêu hạn chế phép so TinyOS. | Discussion nêu các công cụ hỗ trợ gán nhãn có thể bỏ sót lỗ hổng. Conclusion giới hạn kết quả vào bối cảnh IoT OS cho thiết bị cấu hình thấp. PDF tr. 9–10. | Bổ sung hai giới hạn này và dẫn đúng mục trong toàn văn. |
| E14 · Code | N/A. | §3.8 dẫn tài liệu [43]. URL kho cũ chuyển tới SAST_Warnings, có kịch bản và thư mục phân tích theo câu hỏi nghiên cứu. [Kho tái lập](https://github.com/BushraAloraini/SAST_Warnings) | Thêm URL hiện tại của kho và dẫn §3.8, tài liệu [43] trong luận án. |

**Điểm còn mở.** Cách chấm Q1 của E01 và E14 và phạm vi P đối với dữ liệu chỉ có cảnh báo ở E14 cần Thuận và Như thống nhất thêm. Hỏi PL nếu hai bên còn bất đồng về cách dùng tiêu chí. Các điểm này chưa tính vào 6 ô lệch. Chờ Như xác nhận từng đề xuất và kết quả rà lại toàn bộ bảng.
