# Kiểm chứng RQ — phần của Nguyễn Hoàng Kha (SE192375)

**Nguồn phụ trách:** ACM Digital Library (ACM DL) và snowballing · **Lớp bổ sung:** Không · **Ngày:** 2026-12-15

## 1. Bảng đối chiếu paper (ứng viên từ nguồn của tôi)

**RQ dùng để đối chiếu** theo [bản của nhóm trên GitHub](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/tran-tien-dung/SLR/rq-check.md). Chưa đối chiếu được nguyên văn với thẻ đăng ký.

> Trong một mẫu cố định gồm 100 hàm C/C++ có lỗ hổng từ Big-Vul, tỷ lệ của từng nhóm CWE trong các hàm mà Flawfinder chạy hợp lệ và không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trong toàn bộ cùng mẫu?

**Cách chấm.** ✓ là khớp, — là chưa khớp hoặc chưa có bằng chứng. Mỗi dòng chỉ tính những yếu tố cùng xuất hiện trong nghiên cứu đó. Điểm ở đây phản ánh nội dung tác giả đã báo cáo.

- **P** — hàm C/C++ có lỗ hổng từ Big-Vul. Chấp nhận tập lớn hơn khi tìm nghiên cứu gần nhất, ghi riêng cỡ mẫu và đơn vị phân tích.
- **I** — có kết quả chạy Flawfinder. Việc liệt kê công cụ hoặc kiểm kê tập luật chưa đủ.
- **C** — tỷ lệ từng nhóm CWE trên toàn bộ chính mẫu hàm có lỗ hổng làm mốc so sánh.
- **O** — tỷ lệ từng nhóm CWE trong các hàm chạy hợp lệ có 0 cảnh báo, kèm chênh lệch so với mốc hoặc đủ số đếm để tính trực tiếp.

### Nguồn cá nhân

Từ [87 bài đã chọn](03_final_included.csv), đối chiếu 5 trong 6 ứng viên ưu tiên trong [bản đồ bằng chứng của nhóm](https://github.com/nhutruong47/SWT301/blob/324b7d5283106e270b3462473e8cecda3b5feebb/team-synthesis/rq-evidence-map.md), thêm LineVul do có kết quả theo CWE và R0270 do có phân tích mới về tập luật. Mã sau dấu “/” là mã trong bảng gộp. Số trang tính theo bản PDF được dẫn.

| Paper | P | I | C | O | Hạn chế paper nêu | Chi tiết |
| --- | :---: | :---: | :---: | :---: | --- | --- |
| SB-0129 / R0500 · Zhang và cs. (2023), [Learning to Locate and Describe Vulnerabilities](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7) | ✓ | ✓ | — | — | “We only collected vulnerabilities from C/C++ projects to construct the dataset.” (§V, tr. 10) | **2/4.** VulTeller dùng 10.811 hàm có lỗ hổng. Bảng II, tr. 7 báo precision 3,9%, recall 2,8% và F1 2,2% cho Flawfinder ở cấp dòng. Không suy ra số hàm có 0 cảnh báo. |
| ACM-000014 / E01, R0005 · Lipp và cs. (2022), [An Empirical Study on the Effectiveness of Static C Code Analyzers for Vulnerability Detection](https://mediatum.ub.tum.de/doc/1659728/1659728.pdf#page=9) | — | ✓ | — | — | “One concern relates to the correctness of the CWE mapping for the static analyzers Infer and CodeChecker.” (§6, tr. 9) | **1/4.** 192 CVE trên 27 chương trình C. Flawfinder nằm trong sáu công cụ. Hình 5–8 xét khả năng phát hiện theo vị trí và CWE. Mẫu số là các đối tượng cần phát hiện. |
| ACM-000361 / E07, R0182 · Charoenwet và cs. (2024), [An Empirical Study of Static Analysis Tools for Secure Code Review](https://arxiv.org/pdf/2407.12241#page=11) | — | ✓ | — | — | Khi ánh xạ thủ công sang nhóm CWE, “human biases can potentially occur.” (§6, tr. 11) | **1/4.** 815 commit gây lỗ hổng, 319 CVE, 92 dự án. Bảng 5, tr. 7 thống kê commit theo điều kiện phát hiện. Không có hai phân bố ở cấp hàm. |
| ACM-000369 / R0204 · Croft và cs. (2021), [An Empirical Study of Rule-Based and Learning-Based Approaches for Static Application Security Testing](https://rolandcroft.github.io/assets/publications/ESEM_21.pdf#page=10) | — | ✓ | — | — | “We acknowledge that our findings may not generalize to other projects or programming languages.” (§6, tr. 10) | **1/4.** Flawfinder trên OpenSSL có recall 0,732 và precision 0,455 (Bảng 2, tr. 6). Đơn vị là tệp. So sánh các công cụ với nhau. |
| ACM-000043 / R269 · Steenhoek và cs. (2024), [Dataflow Analysis-Inspired Deep Learning for Efficient Vulnerability Detection](https://arxiv.org/pdf/2212.08108#page=10) | ✓ | — | — | — | “label noise and selection bias” khi lấy nhãn từ bản sửa lỗi (§6, tr. 10). | **1/4.** 188.636 hàm Big-Vul, 10.900 hàm có lỗ hổng (§5.2, tr. 6). Bảng 3, tr. 8 đối chiếu DeepDFA với các mô hình qua precision, recall và F1. |
| SB-0202 · Fu và Tantithamthavorn (2022), [LineVul: A Transformer-based Line-Level Vulnerability Prediction](https://michaelfu1998-create.github.io/papers/linevul.pdf#page=11) | ✓ | — | — | — | “other line-level vulnerability datasets can be explored in future work.” (§8, tr. 11) | **1/4.** Bảng 2, tr. 10 báo 367/424 (87%) cho tập con thuộc danh sách Top 25 CWE. Đó là tỷ lệ phát hiện trong tập con, không cho biết thành phần CWE của nhóm bỏ sót. |
| ACM-000177 / R0270 · Li và cs. (2026), [Mind the Gap: Do Widely-Used SAST Tools Really Cover the Language-Specific Top CWEs?](https://hanada31.github.io/pdf/ASE26-CWE.pdf#page=10) | — | — | — | — | “the language labels for the CVE dataset are incomplete and might be biased.” (§4, tr. 10) | **0/4.** Phân tích 37.887 CVE C/C++ và độ bao phủ của luật (Bảng 6, tr. 9). Có xét luật Flawfinder nhưng chưa có kết quả chạy trên từng hàm của mẫu. |

### Đối chiếu từ nguồn khác và tìm kiếm gần đây

E05 là ứng viên thứ sáu của nhóm, từ OpenAlex và Google Scholar. PRI01 lấy từ nguồn IEEE của Lê Đức Đan. W7-1 và W7-2 là hai bài tìm thêm trong 12 tháng gần nhất. Các bài này được ghi riêng để tránh tính trùng vào [Evidence Table cá nhân](evidence-table.md).

| Paper | P | I | C | O | Hạn chế paper nêu | Chi tiết |
| --- | :---: | :---: | :---: | :---: | --- | --- |
| PRI01 · Hinrichs, Diercks và Scandariato (2025), [Impact of Identifier Normalization on Vulnerability Detection Techniques](https://github.com/nhutruong47/SWT301/blob/919047190fa43d8781dce9016d2b670bf5796026/IEEE%20Xplore%20%5BSE180750%20-%20Le%20Duc%20Dan%5D/paper/paper/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques.pdf) | ✓ | ✓ | — | — | “the reduced data set can limit the generalizability of the results” (§VI, tr. 7). | **2/4.** Bảng III, tr. 5 đối chiếu tên định danh gốc với tên đã chuẩn hóa. Trên bản gốc, Flawfinder nhận ra 328 và bỏ sót 1.873 hàm có lỗ hổng. Bảng không tách theo CWE. |
| E05 / R030 · Khare và cs. (2025), [Understanding the Effectiveness of Large Language Models in Detecting Security Vulnerabilities](https://www.cis.upenn.edu/~alur/ICST25.pdf#page=10) | ✓ | — | — | — | “The choice of LLMs and datasets may bias our evaluation and insights.” (§V, tr. 10) | **1/4.** Bảng IX, tr. 10 báo recall của DeepDFA và LineVul trên Big-Vul lần lượt là 0,92 và 0,88. Flawfinder chỉ xuất hiện trong thảo luận công trình liên quan. |
| W7-1 · Belozerov và cs. (2026), [Secure coding with AI – from detection to repair](https://link.springer.com/content/pdf/10.1007/s10664-026-10812-8.pdf#page=33) | — | ✓ | — | — | “One threat concerns incomplete vulnerability detection.” (§7.1, tr. 33) | **1/4.** Bảng 6–7, tr. 12 ghi 679 vấn đề tiềm ẩn do Flawfinder báo trên 1.315 tệp C/C++ từ DevGPT. Một tệp có thể có nhiều cảnh báo. |
| W7-2 · Zhao và cs. (2026), [Retrieval-Augmented Semantic Mapping for Vulnerability Detection via Multi-View Code Similarity](https://doi.org/10.3390/electronics15030612) | — | ✓ | — | — | “Our experiments are currently limited to C/C++.” (§6.2, tr. 22) | **1/4.** 435 cặp kiểm thử PrimeVul. Bảng 3, tr. 15 báo recall 0,2897 và F1 0,3679 của Flawfinder. Thiếu số đếm theo CWE trên hai tập cần so sánh. |

**Kết luận phần của tôi:** Chưa có phản chứng trực tiếp trong 11 bài đã đối chiếu. Từ nguồn cá nhân, **VulTeller (SB-0129)** khớp 2/4 yếu tố (P, I). Từ nguồn IEEE của nhóm, **Hinrichs và cộng sự (PRI01)** cũng khớp 2/4 (P, I). Cả hai đều thiếu phép so sánh tỷ lệ CWE mà nhóm đang hỏi. VulTeller báo kết quả theo dòng. PRI01 có dữ liệu để ước tính chênh lệch theo nhãn âm tính, nhưng thiếu xác nhận lượt chạy hợp lệ với 0 cảnh báo (xem mục 3).

**Nhận định về tính mới.** Theo quy tắc lấy số yếu tố khớp cao nhất trong từng bài, mức 2/4 gợi ý `new` trong phạm vi 11 bài đã đối chiếu. Nhận định cá nhân này phù hợp với [bản rà soát của Tống Vỹ Thuận](https://github.com/nhutruong47/SWT301/blob/324b7d5283106e270b3462473e8cecda3b5feebb/SenmaticScholar_%5BTong%20Vy%20Thuan_SE194643%5D/rq_check.md), còn chờ đối chiếu thẻ RQ và các nguồn khác. C và O khác nhau vì phép đo thành phần CWE trong nhóm không cảnh báo cần mốc là toàn bộ cùng mẫu. Điểm “Gần RQ” ở RBL-1 dùng tiêu chí khác. Dữ liệu của PRI01 cho phép tái tính một phiên bản gần với RQ, nên riêng việc đổi cỡ mẫu thành 100 hàm chưa đủ để khẳng định tính mới.

## 2. Lớp tìm kiếm bổ sung (nếu được phân công)

Bản đồ bằng chứng của nhóm có 29 bài và còn để trống người phụ trách các ứng viên. Chưa thấy phân công L1/L2/L3 cho Kha. Phần dưới ghi riêng lượt tìm bài gần đây và kiểm tra phản chứng ngày 15/12/2026. [Search log](search-log.md) lưu đủ 13 truy vấn. Số mục trả về chỉ tính trong từng lượt tìm trên web, chưa loại trùng giữa các lượt.

| Lượt | Truy vấn nguyên văn | Số mục | Kết quả đối chiếu |
| --- | --- | ---: | --- |
| T1 | `"Flawfinder" "Big-Vul" "CWE" "false negatives" after:2025-12-14 before:2026-12-16` | 12 | Zhao và cs. (2026) dùng PrimeVul, khớp I. |
| T2 | `"Flawfinder" "CWE" C C++ static analysis tools empirical evaluation vulnerability detection after:2025-12-14 before:2026-12-16` | 18 | Li và cs. (2026) đã có trong bảng gộp, không đếm thêm. |
| T8 | `"Flawfinder" "CWE" "2026" empirical study C/C++ static code analysis security false negatives vulnerability detection benchmark 2026 FSE ISSTA ICSE ASE arxiv` | 18 | Belozerov và cs. (2026) đo trên tệp, khớp I. |
| T11 | `"Flawfinder" "Big-Vul" "CWE" "missed" OR "false negatives" OR "did not improve" distribution C/C++` | 13 | Chưa thấy kết quả âm trả lời trực tiếp RQ trong các bài giữ lại. |
| T12 | `"Impact of Identifier Normalization on Vulnerability Detection Techniques" "Flawfinder" threats Big-Vul PDF` | 7 | Kiểm tra lại PRI01 và dữ liệu gốc, khớp P và I. |
| T13 | `"Flawfinder" "CWE distribution" "BigVul" "functions" "no warnings"` | 0 | Chưa có kết quả từ truy vấn hẹp này. |

**Kết quả tìm bổ sung:** Chưa thấy phản chứng trực tiếp trong các bài giữ lại. Chọn hai bài mới có số liệu thực nghiệm về cùng công cụ trên C/C++, một bài trên mã từ DevGPT và một bài trên các cặp hàm PrimeVul. Không bài nào trong hai bài đạt 3/4. Phạm vi tìm kiếm này chưa đủ để loại trừ mọi phản chứng ngoài tập đã đọc.

## 3. Ghi chú khả thi từ các paper tôi đọc

| Vấn đề | Bằng chứng và việc cần chốt với nhóm |
| --- | --- |
| Dữ liệu và mã có sẵn | [VulTeller](https://github.com/zhangj111/VulTeller/tree/6737e1b021e3f0938449a0569e5b91a50cfa8dbb) cho phép kiểm tra nhãn CWE trên tập kiểm thử. [Kho PRI01](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/tree/b03006eae5c5862798334155330170f9980a9b17) có kết quả phân loại từng bản ghi. [Gói tái lập của Lipp và cs.](https://doi.org/10.5281/zenodo.6515687) có thể dùng để đối chiếu quy ước đánh giá. Cần lưu phiên bản Big-Vul, mã hàm, phiên bản công cụ và cấu hình đã dùng cho mẫu của nhóm. |
| Cỡ mẫu các bài đã dùng | VulTeller có 10.811 hàm, trong đó 1.082 hàm thuộc tập kiểm thử. PRI01 có 2.201 hàm mang nhãn có lỗ hổng từ ba dự án trong bảng Flawfinder bản gốc. Các hàm có thể trùng giữa hai nghiên cứu do cùng lấy từ Big-Vul, nên giữ riêng hai mẫu số. |
| Khó khăn tác giả báo cáo | Steenhoek và cs. (§6, tr. 10) nêu nguy cơ sai nhãn và thiên lệch chọn mẫu. Hinrichs và cs. (§VI, tr. 7) lưu ý việc thu nhỏ dữ liệu có thể hạn chế khả năng khái quát. Cần lưu cả tiêu chí chọn hàm và số nhãn thiếu để đánh giá hai rủi ro này. |
| Mẫu 100 hàm | Chốt danh sách hàm và quy tắc gộp mã CWE trước khi đếm. Định nghĩa cách xử lý nhãn thiếu hoặc nhiều nhãn. Với N = 100, mỗi hàm tương ứng 1 điểm phần trăm trên toàn mẫu. Trong nhóm không cảnh báo, mỗi hàm tương ứng 100/M điểm phần trăm. Báo cả số đếm và mẫu số để người đọc thấy độ nhạy của nhóm nhỏ. |
| Chất lượng phép đo | Tách trạng thái chạy lỗi, chạy hợp lệ có cảnh báo và chạy hợp lệ không cảnh báo. Giữ mốc là toàn bộ 100 hàm đã chốt, báo riêng số lượt lỗi và loại chúng khỏi nhóm 0 cảnh báo. Không dùng kiểm định hai mẫu độc lập vì nhóm 0 cảnh báo nằm trong toàn mẫu. |
| Chi phí và giới hạn | Phép đếm từ CSV không cần API LLM. Chưa có số liệu đáng tin cậy về thời gian và chi phí chạy trên đúng 100 hàm của nhóm. Cần dự trù thời gian chuẩn hóa nhãn, xử lý lỗi và kiểm tra lại các mã hiếm. Cần đánh giá riêng cỡ mẫu nếu muốn kiểm định theo từng mã. |

### So sánh tỷ lệ CWE trong hai bộ dữ liệu công khai

Các số dưới đây được tính lại từ dữ liệu tác giả chia sẻ, có hỗ trợ của AI trong việc đối chiếu và tổng hợp. Mỗi bảng dùng mẫu số của chính nghiên cứu đó. Nhóm chưa có kết quả chạy trên mẫu 100 hàm trong tài liệu này.

Với một nhóm CWE *g*, gọi **N** là số hàm có lỗ hổng trong toàn mẫu, **M** là số hàm chạy hợp lệ và không có cảnh báo. **n<sub>g</sub>** và **m<sub>g</sub>** là số hàm mang nhãn *g* trong hai tập tương ứng.

**Δ<sub>g</sub> = 100 × (m<sub>g</sub> / M − n<sub>g</sub> / N)** điểm phần trăm. Δ dương nghĩa là nhóm CWE chiếm tỷ trọng lớn hơn trong tập không cảnh báo. Tỷ lệ bỏ sót riêng của CWE đó dùng mẫu số n<sub>g</sub>, trả lời một câu hỏi khác. Khi M bằng 0 hoặc thiếu dữ liệu xác định M, để trống tỷ lệ thứ hai và Δ.

Trong hai bảng, mỗi bản ghi được đếm một lần theo mã CWE gốc, chưa gộp thành họ CWE. Giữ cả bản ghi thiếu mã trong mẫu số và trình bày riêng. Tỷ lệ làm tròn đến hai chữ số sau dấu phẩy. Δ được tính trước khi làm tròn. Sáu mã xuất hiện nhiều nhất trong từng toàn mẫu được hiển thị trước.

#### Hinrichs và cộng sự (PRI01) · tính được chênh lệch theo nhãn âm tính

Từ [ba tệp kết quả Flawfinder](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/tree/b03006eae5c5862798334155330170f9980a9b17/sast) lấy các bản ghi `vul=True` trong bản gốc. Bỏ qua tệp có hậu tố `_normalized` để tránh đếm lặp. Đếm theo cặp (dự án, `num`) và cột `cwe`. Trong lần tính này, M dùng **nhãn thay thế** `classification=False`. CSV không ghi riêng trạng thái chạy và số cảnh báo, nên chưa thể xác nhận đủ hai điều kiện của RQ.

| Dữ liệu gốc | Có lỗ hổng | Phân loại dương tính | Phân loại âm tính |
| --- | ---: | ---: | ---: |
| [FFmpeg](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/blob/b03006eae5c5862798334155330170f9980a9b17/sast/flawfinder_eval_FFmpeg.csv) | 115 | 34 | 81 |
| [QEMU](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/blob/b03006eae5c5862798334155330170f9980a9b17/sast/flawfinder_eval_qemu.csv) | 125 | 14 | 111 |
| [Linux](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/blob/b03006eae5c5862798334155330170f9980a9b17/sast/flawfinder_eval_linux.csv) | 1.961 | 280 | 1.681 |
| **Tổng** | **2.201** | **328** | **1.873** |

Tổng theo hai nhãn khớp [Bảng III, tr. 5](https://doi.org/10.1109/SANER-C66551.2025.00017). Phân bố dưới đây là kết quả tính lại từ CSV.

| Mã CWE | Toàn mẫu có lỗ hổng (N = 2.201) | Phân loại âm tính (M = 1.873) | Δ (điểm phần trăm) |
| --- | ---: | ---: | ---: |
| CWE-119 | 287 (13,04%) | 216 (11,53%) | −1,51 |
| CWE-399 | 219 (9,95%) | 205 (10,95%) | +0,99 |
| CWE-20 | 209 (9,50%) | 172 (9,18%) | −0,31 |
| CWE-264 | 199 (9,04%) | 178 (9,50%) | +0,46 |
| CWE-362 | 164 (7,45%) | 138 (7,37%) | −0,08 |
| CWE-200 | 144 (6,54%) | 116 (6,19%) | −0,35 |
| Thiếu mã CWE | 246 (11,18%) | 218 (11,64%) | +0,46 |

**Đọc kết quả.** CWE-119 giảm từ 287/2.201 xuống 216/1.873, tương ứng **−1,51 điểm phần trăm**. CWE-399 tăng **+0,99 điểm phần trăm**. Hai tập lồng nhau và thành phần dự án có thể ảnh hưởng kết quả. Chưa thể suy rộng các mức chênh này sang mẫu của nhóm.

<details>
<summary>41 mã còn lại của PRI01, xếp theo tần số trong toàn mẫu</summary>

| Mã CWE | Toàn mẫu có lỗ hổng (N = 2.201) | Phân loại âm tính (M = 1.873) | Δ (điểm phần trăm) |
| --- | ---: | ---: | ---: |
| CWE-416 | 122 (5,54%) | 110 (5,87%) | +0,33 |
| CWE-189 | 100 (4,54%) | 87 (4,64%) | +0,10 |
| CWE-476 | 88 (4,00%) | 69 (3,68%) | −0,31 |
| CWE-404 | 62 (2,82%) | 60 (3,20%) | +0,39 |
| CWE-125 | 61 (2,77%) | 47 (2,51%) | −0,26 |
| CWE-19 | 42 (1,91%) | 33 (1,76%) | −0,15 |
| CWE-17 | 32 (1,45%) | 26 (1,39%) | −0,07 |
| CWE-190 | 28 (1,27%) | 27 (1,44%) | +0,17 |
| CWE-400 | 23 (1,04%) | 21 (1,12%) | +0,08 |
| CWE-310 | 19 (0,86%) | 16 (0,85%) | −0,01 |
| CWE-787 | 18 (0,82%) | 16 (0,85%) | +0,04 |
| CWE-284 | 16 (0,73%) | 13 (0,69%) | −0,03 |
| CWE-285 | 14 (0,64%) | 14 (0,75%) | +0,11 |
| CWE-772 | 12 (0,55%) | 10 (0,53%) | −0,01 |
| CWE-415 | 10 (0,45%) | 9 (0,48%) | +0,03 |
| CWE-835 | 9 (0,41%) | 6 (0,32%) | −0,09 |
| CWE-254 | 8 (0,36%) | 8 (0,43%) | +0,06 |
| CWE-388 | 8 (0,36%) | 8 (0,43%) | +0,06 |
| CWE-834 | 8 (0,36%) | 7 (0,37%) | +0,01 |
| CWE-369 | 7 (0,32%) | 6 (0,32%) | +0,00 |
| CWE-617 | 7 (0,32%) | 6 (0,32%) | +0,00 |
| CWE-129 | 4 (0,18%) | 3 (0,16%) | −0,02 |
| CWE-732 | 4 (0,18%) | 3 (0,16%) | −0,02 |
| CWE-120 | 3 (0,14%) | 0 (0,00%) | −0,14 |
| CWE-287 | 3 (0,14%) | 2 (0,11%) | −0,03 |
| CWE-94 | 3 (0,14%) | 3 (0,16%) | +0,02 |
| CWE-22 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-358 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-665 | 2 (0,09%) | 1 (0,05%) | −0,04 |
| CWE-704 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-755 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-763 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-862 | 2 (0,09%) | 2 (0,11%) | +0,02 |
| CWE-16 | 1 (0,05%) | 0 (0,00%) | −0,05 |
| CWE-191 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-269 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-532 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-59 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-74 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-754 | 1 (0,05%) | 1 (0,05%) | +0,01 |
| CWE-77 | 1 (0,05%) | 1 (0,05%) | +0,01 |

</details>

#### VulTeller (SB-0129) · tính được tỷ lệ nền

[Dữ liệu VulTeller](https://github.com/zhangj111/VulTeller/tree/6737e1b021e3f0938449a0569e5b91a50cfa8dbb) có 8.648 hàm huấn luyện, 1.081 hàm xác thực và 1.082 hàm kiểm thử. Chỉ dùng `test.csv` trong `bv_loc.zip` để tính tỷ lệ nền. Tệp có nhãn `cwe` nhưng thiếu kết quả Flawfinder từng hàm. Dấu **—** là chưa xác định được, không phải 0%. Không dùng recall cấp dòng của Bảng II để suy ra M.

| Mã CWE | Tập kiểm thử (N = 1.082) | Nhóm 0 cảnh báo | Δ (điểm phần trăm) |
| --- | ---: | ---: | ---: |
| CWE-119 | 183 (16,91%) | — | — |
| CWE-20 | 107 (9,89%) | — | — |
| CWE-125 | 67 (6,19%) | — | — |
| CWE-399 | 61 (5,64%) | — | — |
| CWE-200 | 39 (3,60%) | — | — |
| CWE-416 | 37 (3,42%) | — | — |
| Không có mã CWE cụ thể | 210 (19,41%) | — | — |

Ví dụ, **183/1.082** hàm kiểm thử mang mã CWE-119. Muốn tính Δ cần biết bao nhiêu trong 1.082 hàm có lượt chạy hợp lệ với 0 cảnh báo và bao nhiêu trong số đó mang mã CWE-119. Không lấy số đếm từ PRI01 để điền cho VulTeller.

<details>
<summary>57 mã còn lại của VulTeller và cách xử lý nhãn thiếu</summary>

| Mã CWE | Tập kiểm thử (N = 1.082) |
| --- | ---: |
| CWE-189 | 36 (3,33%) |
| CWE-476 | 36 (3,33%) |
| CWE-362 | 35 (3,23%) |
| CWE-264 | 33 (3,05%) |
| CWE-787 | 33 (3,05%) |
| CWE-190 | 28 (2,59%) |
| CWE-284 | 18 (1,66%) |
| CWE-19 | 9 (0,83%) |
| CWE-254 | 9 (0,83%) |
| CWE-310 | 9 (0,83%) |
| CWE-415 | 9 (0,83%) |
| CWE-269 | 7 (0,65%) |
| CWE-835 | 7 (0,65%) |
| CWE-22 | 6 (0,55%) |
| CWE-369 | 6 (0,55%) |
| CWE-59 | 6 (0,55%) |
| CWE-79 | 6 (0,55%) |
| CWE-617 | 5 (0,46%) |
| CWE-704 | 5 (0,46%) |
| CWE-287 | 4 (0,37%) |
| CWE-674 | 4 (0,37%) |
| CWE-754 | 4 (0,37%) |
| CWE-772 | 4 (0,37%) |
| CWE-120 | 3 (0,28%) |
| CWE-17 | 3 (0,28%) |
| CWE-18 | 3 (0,28%) |
| CWE-347 | 3 (0,28%) |
| CWE-367 | 3 (0,28%) |
| CWE-400 | 3 (0,28%) |
| CWE-404 | 3 (0,28%) |
| CWE-834 | 3 (0,28%) |
| CWE-134 | 2 (0,18%) |
| CWE-255 | 2 (0,18%) |
| CWE-285 | 2 (0,18%) |
| CWE-295 | 2 (0,18%) |
| CWE-388 | 2 (0,18%) |
| CWE-401 | 2 (0,18%) |
| CWE-681 | 2 (0,18%) |
| CWE-77 | 2 (0,18%) |
| CWE-78 | 2 (0,18%) |
| CWE-252 | 1 (0,09%) |
| CWE-320 | 1 (0,09%) |
| CWE-327 | 1 (0,09%) |
| CWE-354 | 1 (0,09%) |
| CWE-358 | 1 (0,09%) |
| CWE-434 | 1 (0,09%) |
| CWE-444 | 1 (0,09%) |
| CWE-494 | 1 (0,09%) |
| CWE-668 | 1 (0,09%) |
| CWE-732 | 1 (0,09%) |
| CWE-74 | 1 (0,09%) |
| CWE-763 | 1 (0,09%) |
| CWE-824 | 1 (0,09%) |
| CWE-862 | 1 (0,09%) |
| CWE-89 | 1 (0,09%) |
| CWE-90 | 1 (0,09%) |
| CWE-94 | 1 (0,09%) |

Nhóm 210 bản ghi không có mã cụ thể gồm 83 ô trống, 70 nhãn `CWE ID NOT FOUND`, 46 nhãn `<NA>`, 9 nhãn `NVD-CWE-OTHER` và 2 nhãn `NVD-CWE-NOINFO`. Cũng như với 63 mã cụ thể, không có thông tin để xác định nhóm 0 cảnh báo.

</details>
