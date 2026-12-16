# SLR gap check — Trần Tiến Dũng

**Ngày rà:** 15/12/2026. **Nguồn cá nhân:** Google Scholar và snowballing từ R030. Bảng này đối chiếu ba bài của mình có trong [Evidence Table nhóm](team-synthesis/evidence-table-merged.md) và ba bài gần đây được chọn cho lượt rà bổ sung. [Nhật ký truy vấn và lý do chọn](search-log.md#rà-tính-mới-ngày-15122026) · [Bản tổng hợp nhóm](team-synthesis/rq-validation.md)

## RQ và quy tắc chấm

Trong một mẫu cố định gồm 100 hàm C/C++ có lỗ hổng từ Big-Vul, tỷ lệ từng nhóm CWE trong các hàm mà Flawfinder quét thành công và không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ trong toàn bộ cùng mẫu?

- **P** khớp nếu bài có thực nghiệm trên hàm C/C++ của Big-Vul. Chấp nhận mẫu khác 100 để tránh bỏ sót bài thực hiện cùng thiết kế đo.
- **I** khớp nếu bài thực sự chạy Flawfinder trên đối tượng được đánh giá.
- **C** khớp nếu lấy phân bố CWE của toàn bộ cùng mẫu làm mốc cho tập hàm không có cảnh báo.
- **O** khớp nếu báo phân bố theo nhãn CWE của tập hàm quét thành công và không có cảnh báo. Dấu ✓ tính một điểm, dấu — là chưa có bằng chứng khớp trong phần đã đối chiếu. Mỗi điểm thuộc cùng một paper.

## Đối chiếu phản chứng và hạn chế

| Bài, nguồn và thí nghiệm gần nhất | P | I | C | O | Tổng | Hạn chế cụ thể do tác giả nêu |
| --- | :-: | :-: | :-: | :-: | :-: | --- |
| **R030 / E05 — Khare và cộng sự, ICST 2025.** Google Scholar. Bảng IX có DeepDFA và LineVul trên Big-Vul. Flawfinder chỉ ở công trình liên quan. | ✓ | — | — | — | **1/4** | Lựa chọn bộ dữ liệu và LLM hạn chế suy rộng. “However, our insights may not generalize to other languages or datasets.” [Bản tác giả, §V](https://arxiv.org/html/2311.16169v3#S5) |
| **R269 — Steenhoek và cộng sự, ICSE 2024.** Snowball backward. Bảng 3b đo precision, recall và F1 của DeepDFA kết hợp UniXcoder trên Big-Vul. | ✓ | — | — | — | **1/4** | Cách dựng Big-Vul từ commit sửa lỗi có nguy cơ nhiễu nhãn và thiên lệch chọn mẫu. “Big-Vul’s data collection process based on bug-fixing commits can introduce label noise and selection bias”. [Bản tác giả, §6](https://arxiv.org/html/2212.08108v3#S6) |
| **R315 / R0294 — BugLens, ASE 2025.** Snowball forward. Bảng I đánh giá lọc cảnh báo Suture và CodeQL-OOB trên trình điều khiển Android/Linux. | — | — | — | — | **0/4** | Chỉ dùng checker taint-style, tập trung memory safety và DoS trên Linux kernel. “the performance we report may not carry over to other bugs (e.g., data races) or analysis frameworks.” [Bản tác giả, §VI-F, tr. PDF 11](https://www.cs.ucr.edu/~zhiyunq/pub/ase25_buglens.pdf#page=11) |
| **Bổ sung A — Fixed Detectors, Moving Code, arXiv v2 11/2026.** 20.000 ca C/C++ từ 1.116 dự án. Dùng CodeQL, Infer và Semgrep. Báo hiệu năng và lỗi chạy theo thời gian, trên corpus NVD/PrimeVul/OSS-Fuzz–OSV. | — | — | — | — | **0/4** | Cách tính nhận một cảnh báo trong phạm vi là phát hiện dù chưa đối chiếu CWE hoặc vùng sửa. “an in-scope alert counts as a detection without CWE agreement or repair overlap”. [Toàn văn, §9.5](https://arxiv.org/html/2611.03742v2#S9.SS5) |
| **Bổ sung B — Data and Context Matter, IJIS 2026.** VulGate có 236.663 mẫu cấp hàm. Có báo F1 của CodeBERT và UniXcoder trên Big-Vul, với trọng tâm khả năng tổng quát hóa mô hình. | ✓ | — | — | — | **1/4** | Chưa kiểm chứng phương pháp ngoài C/C++ và chưa kiểm soát tham số khi so kiến trúc. “Our methodology is extensible but not yet empirically validated beyond C/C++.” [Toàn văn, §6–7, DOI 10.1007/s10207-026-01282-6](https://link.springer.com/article/10.1007/s10207-026-01282-6) |
| **Bổ sung C — Beyond Accuracy, Symmetry 2026.** Kiểm toán nhãn và đánh giá các mô hình trên bốn benchmark, trong đó có Big-Vul. Phép thử mức ảnh hưởng của nhãn mâu thuẫn báo accuracy theo benchmark. | ✓ | — | — | — | **1/4** | Hoàn lại 827 hàm mâu thuẫn làm kích thước tập huấn luyện thay đổi, nên chưa tách tác động của nhiễu nhãn ở cùng cỡ mẫu. “a size-matched control, in which consistently labeled functions are replaced rather than added” được để cho nghiên cứu sau. [Toàn văn, §6.5 và Bảng 9](https://www.mdpi.com/2073-8994/18/11/1768) |

Năm bài V2 INCLUDE tạm trong hồ sơ cá nhân không có dòng trong Evidence Table 29 bài là R007, R062, R090, R131 và R199. Chúng nằm ngoài tập gán nhãn được rubric quy định. R199 còn chờ xác minh tiêu chí xuất bản IC-T. [Danh mục cá nhân và trạng thái V2](https://github.com/nhutruong47/SWT301/tree/feature/slr-tran-tien-dung-rbl/tran-tien-dung/SLR/papers)

## Kết luận cá nhân

Mức cao nhất trong sáu bài phía trên là **1/4**. Bài gần nhất ở bảng nhóm là VulTeller (**2/4**, khớp P và I). Với ngưỡng của rubric, kết quả đề xuất là **new trong phạm vi tài liệu đã rà**. VulTeller báo precision/recall ở cấp dòng. RQ của nhóm cần định danh các **hàm** có 0 cảnh báo và dùng phân bố CWE của **toàn bộ cùng mẫu** làm mốc. [VulTeller, §IV và Bảng II](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7)

**Nhãn trên thẻ RQ:** chưa có giá trị ô “Tính mới” trong tài liệu đã nhận. Nếu thẻ ghi `extension` hoặc `replication`, ghi rõ chênh lệch ở hai yếu tố C và O của VulTeller, rồi xác nhận cách hiểu hai yếu tố với PL trước khi chốt.

**Hạn chế có thể đưa vào tổng hợp nhóm:** R269 nêu trực tiếp nguy cơ nhiễu nhãn từ quy trình dựng Big-Vul. Nghiên cứu Beyond Accuracy lượng hóa ảnh hưởng của nhãn mâu thuẫn trong bài toán học máy. Hai nguồn làm cơ sở cho phép kiểm độ nhạy theo chất lượng nhãn, nhưng chưa xác nhận riêng rằng phép so phân bố CWE của nhóm là một gap mạnh.
