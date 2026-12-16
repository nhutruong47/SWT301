# Kiểm chứng RQ cá nhân của Tong Vy Thuan

**MSSV** SE194643  
**Nguồn phụ trách** Semantic Scholar  
**Ngày rà soát** 15/12/2026  
**Lớp tìm bổ sung đã thực hiện** L1, tìm trực tiếp theo RQ và kết quả âm

Bản cá nhân này đối chiếu **56 bài INCLUDE**, gồm **48 bài tìm kiếm từ khóa và 8 bài snowballing**. Tập tìm kiếm từ khóa có trạng thái PARTIAL do HTTP 429 trong hồ sơ gốc. Phạm vi phản chứng gồm 56 bài này và 3 bài năm 2026 đọc bổ sung ở mục 2. Nhãn tính mới bên dưới là kết luận của người rà soát để PL tổng hợp.

## 1. Bảng đối chiếu paper với RQ

### 1.1. RQ đang kiểm chứng

> Trong một mẫu cố định 100 hàm C/C++ dễ bị tổn thương từ Big-Vul, tỷ lệ từng nhóm CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo khác thế nào so với tỷ lệ của nhóm đó trên toàn bộ cùng mẫu, theo nhãn CWE công bố?

Câu hỏi này theo RQ đang ghi trong `C:/SLR/rq-validation.md`, đồng thời phù hợp với câu hỏi hiện tại của các thành viên Nhu và Dần. Cỡ mẫu 100 là thiết kế dự kiến. Việc chấm P dựa trên nguồn dữ liệu và đơn vị hàm, vì đổi riêng cỡ mẫu chưa tạo căn cứ về tính mới.

| Yếu tố | Điều kiện ghi Có |
|---|---|
| P | Có thí nghiệm trên hàm C/C++ lấy từ Big-Vul. Nêu rõ split, phần dữ liệu và cách chọn nhãn ở phần căn cứ. |
| I | Có chạy Flawfinder trên mã nguồn trong thí nghiệm được trích. Dùng cảnh báo làm đặc trưng vẫn ghi rõ vai trò đó. |
| C | Lấy phân bố CWE của toàn bộ cùng mẫu hàm làm tỷ lệ tham chiếu cho tập hàm không cảnh báo. |
| O | Báo số đếm hoặc tỷ lệ các CWE trong tập hàm Flawfinder chạy hợp lệ nhưng không cảnh báo, đủ để xét chênh lệch với mốc C. |

**Một phần** ghi khi dữ liệu hỗn hợp, nguồn gốc dữ liệu cần truy thêm hoặc bài chỉ kiểm độ phủ checker. Chỉ đếm ô Có. Mỗi hàng dùng bằng chứng của một paper, cùng phép đánh giá. Dấu Không ở C/O thể hiện phép đo được mô tả trong hồ sơ trích xuất và các phần đã kiểm, kèm phạm vi ở mục 1.3.

### 1.2. Ứng viên gần nhất và khác biệt với RQ

| Paper | P | I | C | O | Khớp | Phép đánh giá và khác biệt cần giữ |
|---|---|---|---|---|---:|---|
| R0500, VulTeller, Zhang et al. (2023) | Có | Có | Không | Không | 2/4 | BigVul, 10.811 hàm lỗi trước khi chia 8:1:1, dùng phần test. Bảng II báo precision/recall/F1 cấp dòng của Flawfinder. Chưa thấy đối chiếu phân bố CWE của tập hàm 0 cảnh báo với toàn mẫu. |
| R0182, Charoenwet et al. (2024) | Không | Có | Không | Không | 1/4 | 815 VCC thuộc 92 dự án. Bảng 5 phân nhóm CWE và tính commit nhận cảnh báo theo S6/S8. Đơn vị commit và mẫu số khác phép đếm hàm của RQ. |
| R0005, Lipp et al. (2022) | Không | Có | Không | Không | 1/4 | 192 CVE trong 27 chương trình C. Hình 5–8 đo phát hiện theo vị trí/CWE và số hàm bị gắn cờ. Mẫu Magma/Binutils/FFmpeg khác Big-Vul. |
| R0208, Kaur và Nayyar (2020) | Không | Có | Không | Không | 1/4 | Bảng 2 dùng các ca Juliet C/C++; kết luận nêu loại lỗi bị các tool bỏ sót. Có căn cứ về lỗi bị bỏ sót, còn thiếu phép so phân bố của RQ. |
| R0204, Croft et al. (2021) | Không | Có | Không | Không | 1/4 | Ba dự án C/C++ và SARD, so SAST với mô hình dự đoán ở cấp tệp. Mẫu số của precision/recall/MCC khác tỷ lệ CWE trong tập hàm 0 cảnh báo. |
| R0015, Pereira et al. (2022) | Không | Có | Không | Không | 1/4 | Flawfinder tạo đặc trưng cho mô hình phân loại hàm trên bộ dữ liệu 5 dự án. Bảng VIII là kết quả mô hình, chưa đo phân bố CWE của tập Flawfinder 0 cảnh báo. |
| R0076, BGNN4VD (2021) | Không | Có | Không | Không | 1/4 | Các hàm Linux/FFmpeg/Wireshark/Libav; Bảng 3 báo kết quả phân loại và trung bình 20 lần chạy. |
| R0301, Pereira et al. (2021) | Không | Có | Không | Không | 1/4 | Cảnh báo Flawfinder làm đặc trưng cho mô hình cấp tệp Mozilla. Vai trò baseline thuộc mô hình ML, khác mốc phân bố CWE của RQ. |
| R0270, Mind the Gap (2026) | Không | Một phần | Không | Không | 0/4 chắc chắn | Bảng 6 xét độ phủ Top CWE theo checker. Bài xây mốc tần suất CVE theo ngôn ngữ, còn RQ lấy cùng mẫu hàm Big-Vul làm mốc. |
| R0478, DeepVulMatch (2025) | Có | Không | Không | Không | 1/4 | Big-Vul/D2A, kết quả P/R/F1 cấp hàm và dòng. Các mô hình học là đối chứng trong phép thử được trích. |
| R0506, LineVD (2022) | Có | Không | Không | Không | 1/4 | Big-Vul, phép đo chính ở cấp câu lệnh và baseline IVDetect. |
| R0016, Tri-Color Guard (2026) | Có | Không | Không | Không | 1/4 | Bảng 3 báo Accuracy của mô hình CodeBERT và các biến thể trên BigVul. Hạn chế tác giả nêu chưa xác minh được trong hồ sơ. |

DOI, đường dẫn PDF, phần kết quả và hạn chế của từng ứng viên nằm ở bảng đầy đủ 56 bài cuối mục 1. Mẫu số 56 chỉ gồm hồ sơ cá nhân có quyết định INCLUDE.

### 1.3. Kết luận phần của tôi và nhãn tính mới

Trong 56 bài cá nhân, mức khớp xác minh cao nhất là **2/4**, ở R0500. Trong 3 bài bổ sung, S01 và S02 cũng khớp tối đa 2/4 theo cách chấm ở trên. Chưa tìm thấy paper có đủ C và O của câu hỏi hiện tại trong phạm vi đã đối chiếu.

**Đề xuất nhãn theo bảng quy tắc RBL-2 là new trong phạm vi tài liệu đã tìm.** R0500 và S01 cùng P/I, còn khác C/O. Kết luận này phụ thuộc định nghĩa PICO đã công khai và cần PL đối chiếu với các nguồn còn lại. Khi tìm được paper khớp 3/4 thì cập nhật nhãn extension, còn 4/4 thì ghi replication và trình bày đúng thiết kế tái hiện.

Cột `near_rq` trong CSV Semantic Scholar được lập theo RQ trước đây về Accuracy của Flawfinder và Cppcheck. Chữ C ở đó chỉ Cppcheck. Bản rà này chấm lại C theo phân bố CWE của toàn mẫu. Vì thế điểm 3/4 của R0500 trong hồ sơ trước đổi thành 2/4 cho RQ hiện tại. Các điểm của người trích khác cũng cần đi qua cùng định nghĩa trước khi PL chốt nhãn nhóm.

**Paper gần nhất về cách diễn giải CWE là S02**, dùng nhánh Big-Vul của MADE-WIC, chạy Flawfinder và đối chiếu CWE từ công cụ với chú thích SATD. S02 làm rõ rằng loại CWE do cảnh báo gán có thể khác loại lỗi tham chiếu. **Paper gần nhất trong phần INCLUDE của tôi là R0500**, có P/I khớp và kết quả Flawfinder trực tiếp trên dữ liệu BigVul. Cả hai đều cần được giữ khi PL tổng hợp.

### 1.4. Câu hạn chế đã đối chiếu trực tiếp

Những đoạn dưới là trích ngắn nguyên văn từ PDF hiện có, kèm trang PDF tính từ trang đầu tệp. Mỗi đoạn đi cùng một hạn chế cụ thể. Những hạn chế khác ở bảng 56 bài được giữ theo Evidence Table và có ghi trạng thái kiểm tra.

| Paper | Trích nguyên văn | Vị trí và bản đọc |
|---|---|---|
| R0005 | “results can be generalized to and across programs and static analysis tools outside of our benchmark” | §6, External Validity, PDF tr. 9. [PDF](Papers/An%20Empirical%20Study%20on%20the%20Effectiveness%20of%20Static%20C%20CodeAnalyzers%20for%20Vulnerability%20Detection.pdf#page=9) |
| R0182 | “human biases can potentially occur” | §6, Internal Validity, ánh xạ cảnh báo sang CWE pillar, PDF tr. 11. [PDF](Papers/An%20Empirical%20Study%20of%20Static%20Analysis%20Tools%20forSecure%20Code%20Review.pdf#page=11) |
| R0204 | “We only investigated 3 open source projects and SARD test cases” | §6, External Validity, PDF tr. 10. [PDF](Papers/An%20Empirical%20Study%20of%20Rule-Based%20and%20Learning-Based%20Approaches%20for%20Static%20Application%20Security%20Testing.pdf#page=10) |
| R0208 | “not detected by either of the tools that we have selected” | §5, Conclusions, PDF tr. 7. [PDF](Papers/A%20Comparative%20Study%20of%20Static%20Code%20Analysis%20tools%20for%20Vulnerability%20Detection%20in%20C-Cplusplus%20and%20JAVA%20Source%20Code.pdf#page=7) |
| R0015 | “the number of vulnerabilities per category is not large” | §VI, Threats to Validity, PDF tr. 10. [PDF](Papers/A%20Software%20Vulnerability%20Dataset%20of%20Large%20Open%20Source%20C-C%2B%2B%20Projects.pdf#page=10) |
| R0076 | “these data may have some wrong items and are unbalanced in different projects” | §6, External threats, PDF tr. 9. [PDF](Papers/BGNN4VD%20Constructing%20Bidirectional%20Graph%20Neural-Network%20for%20Vulnerability%20Detection.pdf#page=9) |
| R0301 | “The number of vulnerable samples per category is also a threat.” | §VII, Threats to Validity, PDF tr. 7. [PDF](Papers/Machine%20Learning%20to%20Combine%20Static%20Analysis%20Alerts%20with%20Software%20Metrics%20to%20Detect%20Security%20Vulnerabilities%20An%20Empirical%20Study.pdf#page=7) |
| R0059 | “the imbalance of samples across the classes” | §7, thảo luận kết quả theo lớp, PDF tr. 12. [PDF](Papers/Multi-class%20vulnerability%20prediction%20using%20value%20flow%20and%20graph%20neural%20networks.pdf#page=12) |
| R0478 | “the presence of noisy labels within the dataset may introduce bias” | Threats to Validity, chất lượng nhãn Big-Vul, PDF tr. 13. [PDF](Papers/Fu_2025_DeepVulMatch.pdf#page=13) |
| R0500 | “we treat lines that have control/data dependencies on the added lines as vulnerable, which may not always be the truth.” | §V, Internal Validity, PDF tr. 10. [PDF](Papers/Zhang_2023_VulTeller.pdf#page=10) |
| R0506 | “it is not trained on C/C++” | §6.2, Limitations and Future Work, về CodeBERT, PDF tr. 10. [PDF](Papers/Hin_2022_LineVD.pdf#page=10) |

R0015 và R0301 cùng tác giả chính Pereira và có Vieira cùng nhóm. Khi nhóm đếm số paper cùng nêu hạn chế ít mẫu mỗi CWE, hai bài này tính chung một nhóm tác giả. R0059 là một nhóm khác. Vì thế ba paper này tạo hai nhóm bằng chứng theo quy ước RBL-2. Hạn chế của R0500 nhắc đến nhãn dòng suy từ bản vá, cần giữ phạm vi cấp dòng khi sử dụng cho lập luận về nhãn cấp hàm.

### 1.5. Đối chiếu đầy đủ 56 bài nguồn cá nhân

Cột Hạn chế giữ nội dung của Evidence Table cá nhân. Riêng vị trí đoạn ít mẫu mỗi loại trong R0301 đã kiểm lại tại §VII, PDF tr. 7. Các dòng N/A ghi chưa xác minh được đoạn hạn chế tác giả nêu. Câu trích trực tiếp của 11 bài nằm tại mục 1.4. Những bài còn lại dùng bản trích xuất hiện có để người tổng hợp truy lại khi chọn làm bằng chứng gap chính.

| Paper | P | I | C | O | Khớp | Hạn chế và vị trí theo hồ sơ cá nhân |
|---|---|---|---|---|---:|---|
| [R0003](https://doi.org/10.1109/tse.2025.3548168) SecureFalcon: Are We There Yet in Automated Software Vulnerability Detection With LLMs? | Một phần | Không | Không | Không | 0/4 | Mã C sinh bởi AI có thể chưa phản ánh độ phức tạp và đặc trưng theo miền của mã thực (tr. 7). |
| [R0005](https://doi.org/10.1145/3533767.3534380) An empirical study on the effectiveness of static C code analyzers for vulnerability detection | Không | Có | Không | Không | 1/4 | Tính khái quát bị giới hạn bởi tập chương trình, CVE và công cụ đã chọn (tr. 9). |
| [R0007](https://doi.org/10.1109/tifs.2020.3047756) VulDetector: Detecting Vulnerabilities Using Weighted Feature Graph Comparison | Không | Không | Không | Không | 0/4 | Khả năng nhận diện phụ thuộc từ khóa nhạy cảm và khác nhau giữa các nhóm CWE (tr. 9, 12). |
| [R0015](https://doi.org/10.1109/prdc55274.2022.00029) A Software Vulnerability Dataset of Large Open Source C/C++ Projects | Không | Có | Không | Không | 1/4 | Bộ dữ liệu chỉ gồm 5 dự án C/C++ nguồn mở, số lỗ hổng ở từng nhóm còn ít. Thuộc tính thu thập cho mỗi lỗ hổng giới hạn ở chỉ số mã và cảnh báo SAST (PDF tr. 10, phần hạn chế). |
| [R0016](https://doi.org/10.1145/3819765.3819778) Tri-Color Guard: Securing Large-Scale Network Infrastructures via Semantics-Enhanced Incremental Vulnerability Detection | Có | Không | Không | Không | 1/4 | N/A |
| [R0019](https://doi.org/10.1109/eurosp57164.2023.00018) An Unbiased Transformer Source Code Learning with Semantic Vulnerability Graph | Không | Không | Không | Không | 0/4 | VulF mất cân bằng giữa một số nhãn CWE, có lớp dưới 300 mẫu (tr. 10). |
| [R0025](https://doi.org/10.1145/3671016.3671385) Accelerating Static Null Pointer Dereference Detection with Parallel Computing | Không | Không | Không | Không | 0/4 | N/A |
| [R0036](https://doi.org/10.1145/3841474) InterFuse: Scalable Detection of Memory Safety Violations via Differential Reasoning and Hierarchical Context Fusion | Không | Không | Không | Không | 0/4 | Kết quả có thể thay đổi theo khởi tạo và lấy mẫu. D2A/MVD chủ yếu là mã hệ thống C/C++, Juliet là dữ liệu tổng hợp (tr. 33). |
| [R0038](https://doi.org/10.3390/electronics12051197) Detection of Vulnerabilities by Incorrect Use of Variable Using Machine Learning | Không | Không | Không | Không | 0/4 | N/A |
| [R0044](https://doi.org/10.1109/access.2026.3700477) SCOUT: LLM-Driven Vulnerability Detection via Interactive Repository Exploration | Không | Không | Không | Không | 0/4 | Đầu ra JSON có thể sai cấu trúc trong vòng tương tác với mô hình (tr. 11). |
| [R0045](https://doi.org/10.1109/trustcom56396.2022.00046) CPGBERT: An Effective Model for Defect Detection by Learning Program Semantics via Code Property Graph | Không | Không | Không | Không | 0/4 | N/A |
| [R0051](https://doi.org/10.1109/ispa-bdcloud-socialcom-sustaincom57177.2022.00015) An Efficient Metric-Based Approach for Static Use-After-Free Detection | Không | Không | Không | Không | 0/4 | Joern phân tích cú pháp chưa hiệu quả với một số macro và con trỏ hàm phức tạp, nên phương pháp có thể không định vị được một số lỗi (PDF tr. 6). |
| [R0059](https://doi.org/10.1007/s00521-024-09819-3) Multi-class vulnerability prediction using value flow and graph neural networks | Không | Không | Không | Không | 0/4 | Số mẫu chênh lệch giữa lớp CWE có thể ảnh hưởng kết quả phân loại từng lớp (tr. 12). |
| [R0069](https://doi.org/10.5220/0015007300004103) Hybrid Vulnerability Detection: Combining Latent Semantic Analysis with LLM-Assisted Fuzzing via Context Distillation | Không | Không | Không | Không | 0/4 | Biểu diễn hỗn hợp có thể làm tín hiệu yếu đi trên mã thực. Hướng vector của SVD có thể khác theo điều kiện số học (tr. 6–7). |
| [R0076](https://doi.org/10.1016/j.infsof.2021.106576) BGNN4VD: Constructing Bidirectional Graph Neural-Network for Vulnerability Detection | Không | Có | Không | Không | 1/4 | Dữ liệu có thể chứa mục sai, mất cân bằng theo dự án và chỉ bao phủ C/C++ (tr. 9). |
| [R0079](https://doi.org/10.48550/arxiv.2601.19239) LLM-based Vulnerability Detection at Project Scale: An Empirical Study | Không | Không | Không | Không | 0/4 | Mỗi cấu hình LLM chỉ chạy một lần và kết quả có thể thay đổi. Cảnh báo đúng ngoài nhãn đã biết có thể bị tính là FP (tr. 18). |
| [R0083](https://doi.org/10.1145/3803525.3804978) DNA: Automated Vulnerability Variant Detection through AI-Synthesized Queries | Không | Không | Không | Không | 0/4 | Nhãn ban đầu dựa trên bản vá upstream và ứng viên biến thể cần xác minh độc lập (tr. 3, 5). |
| [R0092](https://doi.org/10.1109/ase56229.2023.00098) VALAR: Streamlining Alarm Ranking in Static Analysis with Value-Flow Assisted Active Learning | Không | Không | Không | Không | 0/4 | Tác giả ghi nhận hiệu quả chọn đặc trưng giảm trong một số ca của bộ kiểm tra OFB. Thời gian con người xem xét cảnh báo cũng thay đổi giữa từng người đánh giá (PDF tr. 9). |
| [R0094](https://doi.org/10.23919/icact68090.2026.11431352) Assessing Software Weakness Detection Capabilities: An Empirical Study of IKOS | Không | Không | Không | Không | 0/4 | IKOS bỏ sót một số ca dùng hàm xử lý ký tự rộng và một số ca phụ thuộc biến toàn cục (PDF tr. 4). |
| [R0096](https://doi.org/10.1145/3846196) VulWeaver: Weaving Broken Semantics for Grounded Vulnerability Detection | Không | Không | Không | Không | 0/4 | Suy luận LLM có tính ngẫu nhiên và có thể gặp rò rỉ dữ liệu từ tập huấn luyện của mô hình (tr. 27). |
| [R0109](https://doi.org/10.48550/arxiv.2111.08217) NatiDroid: Cross-Language Android Permission Specification | Không | Không | Không | Không | 0/4 | Thiếu ground truth đầy đủ cho ánh xạ bảo vệ quyền, nên độ chính xác toàn bộ chỉ được kiểm qua rà mẫu (tr. 9). |
| [R0112](https://doi.org/10.1016/j.measurement.2019.107139) A deep learning based static taint analysis approach for IoT software vulnerability location | Không | Không | Không | Không | 0/4 | N/A |
| [R0116](https://doi.org/10.1145/3474624.3474633) Towards a Technique to Detect Weaknesses in C Programs | Không | Có | Không | Không | 1/4 | Sáu dự án có thể thiếu tính đại diện. Việc viết ca kiểm thử và gán nhãn bằng rà mã phụ thuộc người đánh giá (tr. 8). |
| [R0117](https://doi.org/10.1109/access.2025.3650540) Type Region Model and Its Application in Program Static Detection | Không | Không | Không | Không | 0/4 | Juliet chủ yếu chứa ca nhỏ và tập trung vào mẫu lỗi riêng. Cần đánh giá bổ sung trên phần mềm hệ thống lớn (tr. 17). |
| [R0131](https://doi.org/10.48175/ijarsct-40460) Chakraview: A Hybrid Static-Analysis and Local-Llm Prototype for Vulnerability Detection and Mitigation Guidance in Open-Source Software | Không | Không | Không | Không | 0/4 | Ví dụ chuẩn bị sẵn với quy mô nhỏ. Phần hợp nhất LLM chỉ kiểm logic bằng đầu ra mô phỏng, điểm rủi ro chưa hiệu chuẩn (tr. 7–8, 11). |
| [R0134](https://doi.org/10.1109/dsit67006.2025.11389898) AST-GIN Graph Neural Network for Intelligent Cross-Language Vulnerability Detection | Không | Không | Không | Không | 0/4 | N/A |
| [R0145](https://doi.org/10.1145/3832100) Sifting the Noise: A Comparative Study of LLM Agents in Vulnerability False Positive Filtering | Không | Không | Không | Không | 0/4 | Kết quả tác tử có thể thay đổi giữa các lần dù đặt nhiệt độ bằng 0. Kích thước mẫu và gán nhãn ảnh hưởng độ chắc chắn (tr. 19). |
| [R0150](https://doi.org/10.1145/3597926.3598043) Green Fuzzing: A Saturation-Based Stopping Criterion using Vulnerability Prediction | Không | Có | Không | Không | 1/4 | Dừng sớm có thể bỏ sót lỗi khi việc tìm kiếm bị trì trệ quá lâu tại cùng vùng mã (tr. 9–10). |
| [R0160](https://doi.org/10.1145/3565287.3617617) Exploring the Potential of Frama-C in IoT Static Analysis | Không | Không | Không | Không | 0/4 | Chỉ trình bày kết quả trên codebase Sunfounder. Với plugin WP, tác giả nêu cần thêm chú thích và cần hiểu rõ mã để viết chúng (PDF tr. 6). |
| [R0163](https://doi.org/10.1109/tdsc.2024.3354789) Evaluating C/C++ Vulnerability Detectability of Query-Based Static Application Security Testing Tools | Không | Không | Không | Không | 0/4 | Thiếu hiểu biết miền của mã mục tiêu khiến việc tùy chỉnh truy vấn và xác minh nguyên nhân của CVE khó hơn (tr. 11). |
| [R0174](https://doi.org/10.3390/s21041133) Efficient Feature Selection for Static Analysis Vulnerability Prediction | Không | Không | Không | Không | 0/4 | N/A |
| [R0182](https://doi.org/10.1145/3650212.3680313) An Empirical Study of Static Analysis Tools for Secure Code Review | Không | Có | Không | Không | 1/4 | Kết quả phụ thuộc độ chính xác nhãn VCC và phạm vi năm SAST được chọn (tr. 10–11). |
| [R0193](https://doi.org/10.48550/arxiv.2503.09433) CASTLE: Benchmarking Dataset for Static Code Analyzers and LLMs towards CWE Detection | Không | Không | Không | Không | 0/4 | Microbenchmark thường cô lập từng lỗi và có thể bỏ qua lỗi phức tạp liên tệp trong phần mềm thực (tr. 14). Bảng 3 ghi các số đếm của Cppcheck cộng thành 259, trong khi benchmark mô tả 250 mẫu. Các số được giữ theo từng nguồn trong bài. |
| [R0204](https://doi.org/10.1145/3475716.3475781) An Empirical Study of Rule-Based and Learning-Based Approaches for Static Application Security Testing | Không | Có | Không | Không | 1/4 | Chỉ xét ba dự án và các ca SARD cho C/C++. Mô hình khó suy rộng tới nhóm CWE chưa thấy (tr. 8, 10). |
| [R0208](https://doi.org/10.1016/j.procs.2020.04.217) A Comparative Study of Static Code Analysis tools for Vulnerability Detection in C/C++ and JAVA Source Code | Không | Có | Không | Không | 1/4 | Tác giả ghi nhận các loại lỗi mà cả nhóm công cụ được chọn đều bỏ sót; việc thu hẹp khoảng trống đó được để lại cho nghiên cứu tiếp theo (PDF tr. 7). |
| [R0222](https://doi.org/10.18535/ijsrm/v13i07.ec06) BayesPDGImVD: Bayesian Hyperparameter-Optimized Image-Based Vulnerability Detection via Program Dependency Graph Representation | Không | Không | Không | Không | 0/4 | Mẫu SARD chủ yếu là tổng hợp, khác lỗi trong dự án công nghiệp thực (tr. 10). |
| [R0260](https://doi.org/10.1145/3798272) Reframing Paths as Logic: Semantic Segmentation for Vulnerability Detection | Không | Không | Không | Không | 0/4 | Lỗi ở một bước có thể lan qua chuỗi phân tích. Mô hình vòng lặp hữu hạn hoặc ranh giới phân đoạn có thể bỏ qua đường hợp lệ (tr. 24). |
| [R0270](https://doi.org/10.1145/3832783.3837435) Mind the Gap: Do Widely-Used SAST Tools Really Cover the Language-Specific Top CWEs? | Không | Một phần | Không | Không | 0/4 | Cách gán nhãn ngôn ngữ chỉ gán được khoảng một nửa CVE, có thể tạo thiên lệch độ bao phủ (tr. 10). |
| [R0271](https://doi.org/10.59822/ijeber.2025.5504) ALGORITHM FOR PREDICTING VULNERABILITIES IN SOFTWARE CODE USING TRANSFORMERS | Không | Không | Không | Không | 0/4 | Dữ liệu Devign thiên về các hàm ngắn; phân bố cấu trúc khác mã ứng dụng sản xuất (tr. 2). |
| [R0292](https://doi.org/10.1145/3548606.3560664) TRACER: Signature-based Static Analysis for Detecting Recurring Vulnerabilities | Không | Không | Không | Không | 0/4 | Bộ phân tích chỉ mô hình hóa một phần hành vi thư viện ngoài xuất hiện trong dữ liệu nghiên cứu, nên có thể bỏ sót lỗi mà CodeQL tìm được (PDF tr. 12). |
| [R0294](https://doi.org/10.1109/ase63991.2025.00039) Towards More Accurate Static Analysis for Taint-Style Bug Detection in Linux Kernel | Không | Không | Không | Không | 0/4 | Chỉ khảo sát một số loại điểm yếu và bộ phân tích; kết quả có thể khác với lỗi tranh chấp đồng thời hoặc mô hình khác (tr. 11). |
| [R0301](https://doi.org/10.1109/edcc53658.2021.00008) Machine Learning to Combine Static Analysis Alerts with Software Metrics to Detect Security Vulnerabilities: An Empirical Study | Không | Có | Không | Không | 1/4 | Một số nhóm lỗ hổng có rất ít mẫu, tệp lỗi và tệp lành có nhiều chỉ số trùng nhau. Đoạn ít mẫu ở §VII, PDF tr. 7. [PDF](Papers/Machine%20Learning%20to%20Combine%20Static%20Analysis%20Alerts%20with%20Software%20Metrics%20to%20Detect%20Security%20Vulnerabilities%20An%20Empirical%20Study.pdf#page=7) |
| [R0304](https://doi.org/10.1007/s13389-023-00310-8) Combining static analysis and dynamic symbolic execution in a toolchain to detect fault injection vulnerabilities | Không | Không | Không | Không | 0/4 | Việc cố định đầu vào khi thực thi ký hiệu có thể gây cảnh báo sai hoặc bỏ sót đường thực thi (tr. 6). |
| [R0307](https://doi.org/10.1007/s44163-026-01009-5) Helping LLMs Improve Code Generation Using Feedback from Testing and Static Analysis | Không | Không | Không | Không | 0/4 | Các lớp ít hoặc không có mẫu dương tính khiến precision hay F1 không xác định trong một số phép so sánh (tr. 9). |
| [R0311](https://doi.org/10.1145/3691620.3695543) STASE: Static Analysis Guided Symbolic Execution for UEFI Vulnerability Signature Generation* | Không | Không | Không | Không | 0/4 | Kết quả phụ thuộc quy tắc phát hiện, xác định điểm đầu vào và giới hạn độ sâu/vòng lặp (tr. 11). |
| [R0321](https://doi.org/10.1109/eurosp63326.2025.00018) CHARON: Polyglot Code Analysis for Detecting Vulnerabilities in Scripting Languages Native Extensions | Không | Không | Không | Không | 0/4 | Khả năng phân tích phần mở rộng native duy trì trạng thái còn hạn chế (tr. 12). |
| [R0323](https://doi.org/10.1145/3341105.3373930) OVER: overhauling vulnerability detection for iot through an adaptable and automated static analysis framework | Không | Có | Không | Không | 1/4 | N/A |
| [R0344](https://doi.org/10.1109/dsn-w58399.2023.00025) IVSign: Interpretable Vulnerability Signature via Code Embedding and Static Analysis | Không | Không | Không | Không | 0/4 | Số lượng theo nhóm lỗi chênh lệch lớn, gây mất cân bằng huấn luyện (tr. 5). |
| [R0478](https://doi.org/10.1109/tr.2025.3605871) DeepVulMatch: Learning and Matching Latent Vulnerability Representations for Dual-Granularity Vulnerability Detection | Có | Không | Không | Không | 1/4 | Nhãn nhiễu và lựa chọn số centroid có thể ảnh hưởng kết quả (tr. 13). |
| [R0480](https://doi.org/10.1109/pst65910.2025.11268853) A Static Analysis of Popular C Packages in Linux | Không | Không | Không | Không | 0/4 | Cảnh báo GCC chưa được xác minh để phân biệt đúng/sai; ánh xạ từ cảnh báo sang CWE có thể thiếu ổn định (tr. 7). |
| [R0492](https://doi.org/10.1007/978-3-031-70879-4_14) Outside the Comfort Zone: Analysing LLM Capabilities in Software Vulnerability Detection | Một phần | Không | Không | Không | 0/4 | Khả năng suy rộng của LLM phụ thuộc tập huấn luyện và mẫu lỗi xuất hiện trong dữ liệu (tr. 10). |
| [R0475](https://doi.org/10.1109/tse.2025.3649250) Evaluating Large Language Models for Line-Level Vulnerability Localization | Có | Không | Không | Không | 1/4 | Nhãn dòng dựa trên heuristic từ bản vá, đặc biệt với các hàm có bản vá chỉ thêm dòng (tr. 11). |
| [R0500](https://doi.org/10.1109/ase56229.2023.00045) Learning to Locate and Describe Vulnerabilities | Có | Có | Không | Không | 2/4 | Chất lượng hàm và nhãn vị trí/mô tả có thể ảnh hưởng phép đánh giá (tr. 10). |
| [R0506](https://doi.org/10.1145/3524842.3527949) LineVD: Statement-level Vulnerability Detection using Graph Neural Networks | Có | Không | Không | Không | 1/4 | Tìm siêu tham số dùng lấy mẫu, chưa duyệt mọi tổ hợp. Dữ liệu gắn với dự án C/C++ (tr. 10). |
| [R0497](https://doi.org/) Predicting Source Code Vulnerabilities Using Deep Learning: A Fair Comparison on Real Data | Không | Không | Không | Không | 0/4 | Tập mất cân bằng mạnh; Accuracy riêng lẻ có thể đánh giá quá cao hiệu quả với lớp lỗ hổng (tr. 8). |
| [R0473](https://doi.org/10.14569/ijacsa.2026.0170941) SGRL: A Hybrid Semantic-Graph Representation Learning Framework for Software Vulnerability Detection | Không | Không | Không | Không | 0/4 | Tác giả nêu chất lượng CPG phụ thuộc khả năng phân tích của Joern với cú pháp phức tạp. Kiến trúc kết hợp Transformer và GCN cũng cần thêm tài nguyên tính toán và bộ nhớ (PDF tr. 12). |

## 2. Lớp tìm bổ sung L1 và paper trong 12 tháng gần nhất

Ngày tìm 15/12/2026. Khoảng rà gần nhất từ 15/12/2025 đến 15/12/2026. Đã chạy các truy vấn sau qua công cụ web search, rồi đọc phần phương pháp, kết quả và hạn chế trên bản tác giả/arXiv của các ứng viên liên quan.

| Truy vấn nguyên văn | Cách dùng kết quả |
|---|---|
| `Flawfinder BigVul CWE distribution false negative 2026 missed functions` | Rà giao nhau giữa đúng dữ liệu, tool và phân loại CWE. |
| `BigVul Flawfinder undetected vulnerability types negative result 2026 CWE distribution` | Rà kết quả âm và các dạng lỗi bị bỏ sót. |
| `TaCCS-DFA BigVul Flawfinder 2026 Bian Table 6 CWE` | Kiểm tra sâu S01, có đồng thời BigVul và Flawfinder. |
| `"Broken by Default" "FlawFinder" "CWE" missed distribution` | Kiểm tra S03, có thực nghiệm Flawfinder và phạm vi CWE hữu hạn. |
| `"Flawfinder" "BigVul" "CWE" "false negative" distribution function` | Kiểm tra chéo paper gần bài toán và các hồ sơ đánh giá theo loại lỗi. |

Ba ứng viên dưới đây có thực nghiệm liên quan trực tiếp hơn các kết quả khảo sát chung. S01 được ưu tiên vì cùng BigVul và Flawfinder. S02 được ưu tiên vì cùng nguồn Big-Vul và đối chiếu CWE. S03 kiểm tra kết quả bỏ sót trên các nhóm lỗi cụ thể. Danh sách ghi các hồ sơ đã mở đọc, còn công cụ tìm kiếm trả danh sách tuyển chọn nên chưa có tổng số kết quả ổn định để báo.

| Mã và paper | Phiên bản đã kiểm | P | I | C | O | Khớp | Bằng chứng và hạn chế tác giả nêu |
|---|---|---|---|---|---|---:|---|
| S01, Focus on What Matters: Fisher-Guided Adaptive Multimodal Fusion for Vulnerability Detection, Bian et al. | arXiv:2601.02438v4, 13/09/2026. Bản đầu 05/01/2026. | Có | Có | Không | Không | 2/4 | Phụ lục A, Bảng 6 có Flawfinder trên BigVul. Phụ lục C phân bố CWE của dataset, chưa tách phân bố CWE của tập Flawfinder 0 cảnh báo. §6 nêu “parsing failures or incomplete graphs may therefore affect performance.” Đây là hạn chế của phương pháp dựa trên Joern của paper. [Toàn văn](https://arxiv.org/html/2601.02438v4) |
| S02, Reading Between the Code Lines: On the Use of Self-Admitted Technical Debt for Security Analysis, Díaz Ferreyra et al. | arXiv:2602.03470v2, 22/08/2026. Bản đầu 03/02/2026. | Có về nguồn Big-Vul | Có | Không | Không | Tối đa 2/4 | §3.1 chọn nhánh Big-Vul của MADE-WIC và lọc SATD, sau đó còn 135 ca SSATD. §3.1.4–3.1.5 dùng Semgrep, Flawfinder và CWE Heuristics, so CWE từ tool với chú thích. Cách chọn và xác minh nhãn khác tập `vul=1` của RQ. §6 nêu “configuration parameters that can substantially affect the number and type of the identified CWEs.” [Toàn văn](https://arxiv.org/html/2602.03470v2) |
| S03, Broken by Default: A Formal Verification Study of Security Vulnerabilities in AI-Generated Code, Blain và Noiseux | arXiv:2604.05292v2, 08/04/2026. Bản đầu 07/04/2026. | Không | Có | Không | Không | 1/4 | §4.5, Bảng 5 có FlawFinder risk ≥3 trên 87 artifact C do LLM sinh. Mốc so là các phát hiện qua xác minh của tác giả. §5.5 nêu “Our benchmark of 500 prompts covers five CWE categories”. Phần so SAST dùng corpus phụ, cần giữ đúng mẫu số khi trích. [Toàn văn](https://arxiv.org/html/2604.05292v2) |

S01–S03 phục vụ kiểm chứng tính mới của RQ và được ghi dưới dạng nguồn bổ sung. S02 là preprint gửi Computers & Security theo hồ sơ arXiv. Chưa xác minh ấn bản phản biện tương ứng cho cả ba bản đọc. Tổng INCLUDE cá nhân vẫn lấy 56 hồ sơ hiện có.

**Kết quả tìm kết quả âm.** S03 có kết quả tool bỏ sót trong benchmark của tác giả, còn S02 nêu hạn chế độ đầy đủ khi đối chiếu CWE. Trong các mục đã đọc, chưa xác minh nghiên cứu đã thử đúng phép so phân bố CWE của tập Flawfinder 0 cảnh báo với toàn mẫu Big-Vul rồi báo thất bại. Chưa có căn cứ xác định nguyên nhân khoảng trống nghiên cứu này còn tồn tại.

## 3. Ghi chú thực tiễn để PL rà khả thi

### 3.1. Đầu vào và quy tắc đo cần thống nhất

Nguồn dữ liệu dự kiến là Big-Vul với `func_before`, `vul=1`, `CWE ID`, project, CVE và commit. Kho công khai mô tả nhãn và các trường này. Lưu bản dữ liệu, commit phiên bản và SHA-256 của từng hàm khi chốt mẫu. [Kho Big-Vul gốc](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset) · [Bản dữ liệu được dùng trong pilot](https://huggingface.co/datasets/bstee615/bigvul)

Lệnh đã kiểm tại máy là Flawfinder **2.0.20** với `--csv --minlevel=1`. Trợ giúp của phiên bản này ghi mức lọc mặc định là 1. Nhóm cần chốt phiên bản và mức lọc khi gộp RQ, vì đổi risk level làm đổi tập hàm 0 cảnh báo. Với mỗi hàm, lưu trạng thái chạy, tổng cảnh báo và CWE của cảnh báo. Lỗi chạy hoặc CSV hỏng cần ghi là chưa đánh giá được.

Nhãn CWE tham chiếu lấy từ dữ liệu công bố. CWE gắn trên cảnh báo Flawfinder được lưu để phân tích bổ trợ. Một cảnh báo xuất hiện trong hàm có thể gắn với lỗi khác lỗi tham chiếu, nên biến kết quả chính của RQ hiện tại là **có/không cảnh báo tại hàm**. Cần thẩm tra vị trí và loại lỗi trước khi diễn giải thành khả năng tìm đúng lỗi đích. [Flawfinder, mô tả cách hoạt động](https://dwheeler.com/flawfinder/)

### 3.2. Mini-pilot kiểm tra quy trình

Đã chạy ngày 15/12/2026 trên 10 hàm `func_before`, `vul=1`, có CWE công bố và SHA-256 khác nhau, lấy theo thứ tự từ hai cửa sổ row 0–99 và 100–199 của bản Hugging Face. Các dòng API trả về không đánh dấu cắt ngắn trường. Lượt tải chưa ghi được revision của dataset nên bảng dưới kèm row index, CVE và SHA-256. Đây là mẫu thuận tiện để kiểm tra quy trình.

| Row index | CVE | CWE gốc | Trạng thái | Cảnh báo | SHA-256 của mã hàm |
|---:|---|---|---|---:|---|
| 5 | CVE-2017-11462 | CWE-415 | Hợp lệ | 0 | `fcca8bf9fc64bace300ac60d223b46cba57e3739a642babd39b080e1ed474f44` |
| 13 | CVE-2018-6063 | CWE-787 | Hợp lệ | 0 | `2f42555ba3f448cbaef72e8730e89b4d962aad828aec3124c6db0c321eee926c` |
| 37 | CVE-2017-13031 | CWE-125 | Hợp lệ | 0 | `75847b61f32d72fc32582e1bae4c3ee09da052f8519d5fb0ca0d8c6baf426855` |
| 69 | CVE-2013-0917 | CWE-119 | Hợp lệ | 0 | `e5b12380d8e7d665e9cf99acdf1c42e107faffbb1733d73cec019c9e082f5914` |
| 70 | CVE-2015-1215 | CWE-119 | Hợp lệ | 0 | `002bb06e794bb2d890db4567c3248922f53bef3b356faba580df7a7a90698ec7` |
| 91 | CVE-2018-12896 | CWE-190 | Hợp lệ | 0 | `54f262af55230775598127dc046dfcfa80f1d2183dc2e3c57b352ea4cff2afce` |
| 114 | CVE-2012-0036 | CWE-89 | Hợp lệ | 2 | `0cd639c393639ca67a1134214d12764ec31097e2637d7eca4200bc1ea1e3d031` |
| 120 | CVE-2019-12973 | CWE-400 | Hợp lệ | 7 | `3fb9f167c4de628ea7718fbd5eac87d6486494b20ada6f74dcbd56bc0cb55e78` |
| 125 | CVE-2016-1621 | CWE-119 | Hợp lệ | 0 | `b24066c970b31d08940ece15ca49b32e56e2948e0cd0fb3d1ea6b105a21542c9` |
| 192 | CVE-2017-7895 | CWE-119 | Hợp lệ | 0 | `3b14354e1072f410581ad8f3aee3cb9c2c80e19acfcd2fb6f82c2af352920e70` |

**Kết quả kiểm tra quy trình.** Cả 10 lượt trả mã 0 và có CSV đọc được. Có **8/10 hàm không cảnh báo** và **2/10 hàm có cảnh báo**. Tổng thời gian các tiến trình Flawfinder xấp xỉ **1.64 giây**, gồm khởi tạo từng tiến trình. Chi phí gọi API model trong lượt pilot là **0**. Chưa đo thời gian rà nhãn thủ công.

CWE-119 có 4/10 hàm trong toàn pilot và 4/8 hàm trong tập 0 cảnh báo. Vì vậy tỷ lệ của CWE-119 đổi từ **40% lên 50%**, chênh **+10 điểm phần trăm**. Đây là số mô tả của mẫu thuận tiện. Kết quả chưa cung cấp ngưỡng quan trọng thực tiễn hoặc power cho mẫu chính 100 hàm.

### 3.3. Rủi ro dữ liệu và thống kê cần đưa cho PL

- **Thiếu nhãn CWE và nhiều nhãn.** Đếm số hàm thiếu nhãn, giữ nguyên các CWE công bố và thống nhất cách gom nhóm trước khi xem kết quả chính. Nếu dùng đa nhãn, mỗi hàm được tính tối đa một lần trong mỗi CWE, tổng tỷ lệ các CWE có thể vượt 100%.
- **Quan hệ tập con với toàn mẫu.** Gọi N là số hàm hợp lệ, M là số hàm 0 cảnh báo, n_g là số hàm thuộc CWE g trong toàn mẫu và a_g là số hàm thuộc CWE g trong tập 0 cảnh báo. Kết quả chính là Δ_g = 100 × (a_g/M − n_g/N), đơn vị điểm phần trăm. Khi M=0 thì phân bố của tập 0 cảnh báo chưa xác định. Khi M=N thì Δ_g=0 ở mọi nhóm và dữ liệu thiếu biến thiên về trạng thái cảnh báo.
- **Phép kiểm định đề xuất.** Với một CWE g, lập bảng 2×2 theo hai trạng thái có/không cảnh báo và có/không thuộc CWE g. Dùng Fisher exact hai phía cho liên hệ giữa hai biến khi các hàm có thể xem là đơn vị độc lập, báo odds ratio và khoảng tin cậy 95%. PL cần xử lý phụ thuộc khi nhiều hàm cùng CVE/commit, có thể dùng lấy mẫu một hàm mỗi CVE hoặc phân tích theo cụm đã đăng ký. Nếu kiểm nhiều CWE, chốt họ kiểm định và hiệu chỉnh Holm. [Định nghĩa Fisher exact](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html) · [Khoảng tin cậy odds ratio](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.contingency.odds_ratio.html)
- **Cỡ mẫu.** Với pilot 10 hàm, chỉ hai hàm có cảnh báo và hầu hết CWE xuất hiện một lần. Mẫu dự kiến 100 hàm cần tính power theo số nhóm, tỷ lệ mỗi nhóm và mức chênh quan tâm trước khi chốt phân tích xác nhận. Khi chưa đủ căn cứ, phân tích mô tả cùng khoảng bất định vẫn trả lời được câu hỏi ở phạm vi mẫu.
- **Công sức thực hiện.** Pilot đã xác nhận tool cục bộ chạy được trên các hàm đã thử. Công việc còn cần đo là tải và cố định toàn bộ dữ liệu, kiểm trùng theo hàm/CVE, rà nhãn CWE và ghi biên bản kiểm tra chéo. Chưa có cơ sở ghi số giờ của cả nhóm đã hoàn thành cho các việc này.

### 3.4. Phần chuyển cho PL

Giữ câu hỏi về phân bố CWE trong tập Flawfinder 0 cảnh báo để tổng hợp. Kết luận cá nhân là **tối đa 2/4 theo PICO đã định nghĩa**, với đề xuất nhãn **new trong phạm vi tài liệu đã tìm**. S02 cần được đọc cùng R0500 và S01 khi đối chiếu phản chứng, vì S02 thực sự dùng nhánh Big-Vul của MADE-WIC.

Các hạn chế có căn cứ trực tiếp từ phần cá nhân gồm chất lượng nhãn ở R0076/R0478/R0500, ít mẫu theo loại lỗi ở R0015/R0301/R0059, và nguy cơ ánh xạ CWE ở R0005/R0182. PL cần gộp theo cùng ý nghĩa, kiểm mức trùng nhóm tác giả và ghi riêng bằng chứng trực tiếp cho khoảng trống C/O của RQ.

Các mục cần chốt khi nhận đủ `rq-check` của nhóm là câu RQ nguyên văn, định nghĩa PICO dùng chung, mức lọc Flawfinder, quy tắc chọn 100 hàm, cách xử lý nhiều nhãn CWE, phương pháp kiểm định và ngưỡng chênh lệch quan tâm. Bản cá nhân cung cấp đầu vào để nhóm quyết định các mục này.

## Hồ sơ nguồn cá nhân

- [CSV vòng 2, 56 INCLUDE](.repo-swt301/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/03_final_included.csv)
- [Evidence Table cá nhân](.repo-swt301/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/evidence-table.md)
- [Search Log cá nhân và snowballing R0204](.repo-swt301/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/search-log.md)
- [PRISMA cá nhân](.repo-swt301/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/prisma-flow.md)
