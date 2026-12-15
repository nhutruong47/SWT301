# Evidence Map và GAP cá nhân

Phạm vi: 16 INCLUDE trong [03_final_included.csv](03_final_included.csv), gồm 13 từ phễu chính và 3 từ seed P07. Mã E, PICO đầy đủ và thông tin bản đọc nằm trong [Evidence Table](evidence-table.md).

| Mã | Nguồn | Bài báo | Bảng/hình · trang PDF | Kết quả và giới hạn đối với RQ | Nguồn (DOI) |
|---|---|---|---|---|---|
| E01 | search | An empirical study on the effectiveness of static C code analyzers for vulnerability detection | Hình 5–8 · 8–9 | Tỷ lệ lỗ hổng phát hiện và tỷ lệ hàm có cảnh báo; Hình 5–8. Cùng công cụ và mã C; benchmark khác Big-Vul, không có hai phân bố CWE của RQ trên cùng mẫu. | [DOI](https://doi.org/10.1145/3533767.3534380) |
| E02 | search | GLICE: Combining Graph Neural Networks and Program Slicing to Improve Software Vulnerability Detection | Bảng 4, 7 · 7–8 | Precision, recall, F1 và accuracy; Bảng 4 và 7. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1109/eurospw59978.2023.00009) |
| E03 | search | MultiGLICE: Combining Graph Neural Networks and Program Slicing for Multiclass Software Vulnerability Detection | Bảng 5, 10 · 13, 16 | Kết quả nhị phân trên FUNDED và micro/weighted F1 đa lớp; Bảng 5 và 10. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.3390/computers14030098) |
| E04 | search | CVDF: A Static Vulnerability Detection Framework for C/C++ Based on Bi-LSTM Neural Network | Bảng 2–6 · 16, 18–20 | Kết quả nhận diện trên các tập thử và hiệu năng so sánh công cụ; Bảng 3–6. Cùng công cụ, có kết quả theo loại lỗ hổng; khác dữ liệu và tiêu chí đo, không có phân bố hàm 0 cảnh báo trên Big-Vul. | [DOI](https://doi.org/10.3837/tiis.2026.05.016) |
| E05 | search | Understanding the Effectiveness of Large Language Models in Detecting Security Vulnerabilities | Hình 3–4; Bảng VIII–IX · 8–10 | Accuracy, F1 và kết quả theo CWE; Hình 3–4, Bảng VIII–IX. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1109/icst62969.2025.10988968) |
| E06 | search | TCD: Statically Detecting Type Confusion Errors in C++ Programs | Bảng IV–VI · 8 | Số lỗi phát hiện và cảnh báo sai; 5 lỗi phân biệt (4 lỗi mới, 1 lỗi đã biết); 11/39 cảnh báo sai (28,2%). Bảng III–VI, PDF tr. 8. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1109/issre.2019.00037) |
| E07 | search | An Empirical Study of Static Analysis Tools for Secure Code Review | Hình 3; Bảng 5–6 · 6–8 | Tỷ lệ commit được cảnh báo, cảnh báo tại phần mã liên quan và hiệu quả ưu tiên review; Hình 3, Bảng 5–6. Bảng 5 tách nhóm CWE và hai mức nhận cảnh báo ở cấp hàm trong commit. Gần RQ nhất về cảnh báo cấp hàm và nhóm CWE; nghiên cứu dùng commit gây lỗ hổng, không dùng mẫu 100 hàm Big-Vul. | [DOI](https://doi.org/10.1145/3650212.3680313) |
| E08 | search | LLM-based Vulnerability Detection at Project Scale: An Empirical Study | Bảng IV, VII · 7, 11 | Recall trên bộ có nhãn và cảnh báo/FDR trên dự án thực; Bảng IV và VII. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1109/tse.2026.3742453) |
| E09 | search | TACSan: Enhancing Vulnerability Detection with Graph Neural Network | Bảng 4–5 · 16–17 | Accuracy và F1 trên tập thử; accuracy TACSan 97,94% ở CWE-191 theo Bảng 4. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.3390/electronics13193813) |
| E10 | search | VulWeaver: Weaving Broken Semantics for Grounded Vulnerability Detection | Bảng 5 · 23 | Precision 0,75, recall 0,80 và F1 0,78 của VulWeaver ở nhánh C/C++; Bảng 5. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1145/3846196) |
| E11 | search | iDetect for vulnerability detection in internet of things operating systems using machine learning | Bảng 2–3 · 7–9 | Số phát hiện và chỉ số phân loại nhị phân/đa lớp; Bảng 2–3. Cùng công cụ trên TinyOS; không chuyển số lượt phát hiện thành tỷ lệ hàm 0 cảnh báo của Big-Vul. | [DOI](https://doi.org/10.1038/s41598-022-21325-x) |
| E12 | search | LLM-Driven Adaptive Source–CSink Identification and False Positive Mitigation for Static Analysis | Bảng 1–2 · 5–6 | Precision, recall, F1 và tỷ lệ cảnh báo sai theo định nghĩa của bài; Bảng 1–2 bản tác giả. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.1145/3773365.3773410) |
| E13 | search | Empirical Analysis of AI-Assisted Code Generation Tools Impact on Code Quality, Security and Developer Productivity | Bảng 3 · 7 | Kết quả cảnh báo bảo mật theo ngôn ngữ; Bảng 3. Không phải accuracy của Cppcheck. Bằng chứng bổ trợ về đánh giá SAST; không đo phân bố CWE trong nhóm 0 cảnh báo của Flawfinder trên mẫu Big-Vul này. | [DOI](https://doi.org/10.36948/ijfmr.2025.v07i06.61350) |
| E14 | snowball-back | An empirical study of security warnings from static application security testing tools | Bảng 3.3; Hình 3.5–3.10 (chương 3 luận án) · 11–22 | Số và diễn biến cảnh báo, gồm cảnh báo được suy luận là TP; Bảng 3.3 và Hình 3.5–3.10 của luận án. Cùng công cụ trên dự án C++; nhãn suy từ diễn biến cảnh báo, không phải CWE công bố trên Big-Vul. | [DOI](https://doi.org/10.1016/j.jss.2019.110427) (đối chiếu qua chương luận án) |
| E16 | snowball-back | Evaluating State-of-the-Art Free and Open Source Static Analysis Tools Against Buffer Errors in Android Apps | Bảng 4.4–4.5 (chương 4 luận án) · 14, 16 | Không công cụ nào phát hiện được chín lỗi nghiên cứu; Bảng 4.5 của luận án tác giả. Minh họa khả năng bỏ sót của SAST; chỉ 9 lỗi đệm trong Android, không đại diện cho các nhóm CWE của Big-Vul. | [DOI](https://doi.org/10.1109/icsme.2017.77) (đối chiếu qua chương luận án) |
| E19 | snowball-fwd | Analysis of Security Vulnerabilities in S-100-Based Maritime Navigation Software | Bảng 5–6 · 13–14 | Số phát hiện và kết quả theo nhóm lỗ hổng; Bảng 5–6. Cùng công cụ và nhóm lỗi trên phần mềm hàng hải; khác tập và đơn vị đánh giá. | [DOI](https://doi.org/10.3390/s26041246) |

## GAP cá nhân (nháp để xác nhận)

E01 và E07 đo cảnh báo theo hàm; E07 còn phân nhóm theo CWE nhưng dùng commit gây lỗ hổng, không phải cùng mẫu 100 hàm Big-Vul. E14 theo dõi cảnh báo trên dự án C++ mà không có nhãn độc lập cho mọi cảnh báo. E19 đối chiếu bốn SAST với kiểm tra thủ công trên phần mềm hàng hải, khác dữ liệu và đơn vị phân tích. Trong 16 bài của phễu cá nhân, chưa thấy phép so tỷ lệ CWE giữa tập hàm Flawfinder không báo và toàn bộ cùng một mẫu Big-Vul cố định. Nhận định này không bao quát các bài chưa chốt.

**Phần việc dự kiến:** cố định danh sách 100 hàm Big-Vul có nhãn CWE, quy tắc nhóm CWE và cấu hình Flawfinder trước khi chạy; tách lỗi chạy khỏi nhóm 0 cảnh báo; báo mẫu số và chênh lệch theo điểm phần trăm. Chưa chạy phép đo hoặc xác nhận kết quả.

## Ma trận P/I/C/O cá nhân

Các dấu dưới đây lấy từ `near_rq` của 16 bài INCLUDE; ✓ là có bằng chứng gần với yếu tố của RQ, không có nghĩa bài đã dùng đúng thiết kế đề xuất.

| Mã | P: dữ liệu C/C++ | I: dùng Flawfinder | C: mốc toàn mẫu | O: cảnh báo cấp hàm gần RQ | Gần RQ |
|---|:---:|:---:|:---:|:---:|---:|
| E01 | ✓ | ✓ | — | ✓ | 3/4 |
| E02 | ✓ | — | — | — | 1/4 |
| E03 | ✓ | — | — | — | 1/4 |
| E04 | ✓ | ✓ | — | — | 2/4 |
| E05 | ✓ | — | — | — | 1/4 |
| E06 | ✓ | — | — | — | 1/4 |
| E07 | ✓ | ✓ | — | ✓ | 3/4 |
| E08 | ✓ | — | — | — | 1/4 |
| E09 | ✓ | — | — | — | 1/4 |
| E10 | ✓ | — | — | — | 1/4 |
| E11 | ✓ | ✓ | — | — | 2/4 |
| E12 | ✓ | — | — | — | 1/4 |
| E13 | — | — | — | — | 0/4 |
| E14 | ✓ | ✓ | — | — | 2/4 |
| E16 | ✓ | ✓ | — | — | 2/4 |
| E19 | ✓ | ✓ | — | — | 2/4 |
| **Bài làm nền** | **15** | **7** | **0** | **2** | |

**C chưa có trong 16 bài:** chưa thấy phân bố CWE của toàn bộ cùng tập hàm được dùng làm mốc cho tập Flawfinder không cảnh báo. **O có ít bằng chứng gần:** E01 và E07 đo cảnh báo ở cấp hàm, nhưng không trả lời phép so trên mẫu Big-Vul đề xuất.

**Ứng viên kiểm phản chứng trong tập cá nhân hiện tại:** E01 và E07 (3/4, cả hai từ OpenAlex gốc). Ưu tiên kiểm lại cảnh báo cấp hàm, cách gộp CWE và mẫu số; chưa kết luận phản chứng. Chưa rà đầy đủ các preprint và hồ sơ UNSURE, nên đây không phải danh sách phản chứng hoàn chỉnh.
