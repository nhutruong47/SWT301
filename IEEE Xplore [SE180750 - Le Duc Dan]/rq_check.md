# RQ Check – Research Question Validation

**Cập nhật:** 15/12/2026

## 1. Registered Research Question

### 1.1. Research Question (Vietnamese)

**Flawfinder bỏ sót lỗ hổng thuộc nhóm CWE nào trên Big-Vul?**

Câu hỏi nghiên cứu cụ thể:

Trong 100 hàm C/C++ lỗ hổng cố định từ Big-Vul, tỷ lệ xuất hiện (%) của từng nhóm CWE trong số hàm Flawfinder không cảnh báo có lệch so với tỷ lệ của nhóm đó trên toàn bộ 100 hàm theo nhãn CWE công bố không?

### 1.2. Research Question (English)

**Which CWE groups does Flawfinder miss on Big-Vul?**

In 100 fixed vulnerable C/C++ functions from Big-Vul, does the prevalence (%) of each CWE group among the functions on which Flawfinder raises no warning differ from its prevalence across all 100 functions under the published CWE labels?

### 1.3. Research Type

**Extension**

Nghiên cứu mở rộng các công trình trước bằng cách phân tích sâu các nhóm CWE xuất hiện trong những hàm mà Flawfinder không đưa ra cảnh báo, thay vì chỉ đánh giá hiệu quả phát hiện lỗ hổng tổng thể.

---

## 2. PICO Validation

| Element | Registered Definition | Validation |
|---|---|---|
| P – Population | 100 hàm C/C++ có lỗ hổng từ Big-Vul, sử dụng `func_before`, `vul = 1` và CWE ID công bố. | Có nền tảng |
| I – Intervention | Flawfinder ở risk-level mặc định (0). Hàm không có cảnh báo được xem là bị bỏ sót. | Có nền tảng |
| C – Comparison | Phân bố nhóm CWE của toàn bộ 100 hàm làm tỷ lệ tham chiếu. | Chưa có bằng chứng trực tiếp |
| O – Outcome | Prevalence (%) của từng nhóm CWE trong tập hàm Flawfinder không cảnh báo. | Có nền tảng gián tiếp |

### 2.1. Population (P)

**Evidence:**

- PRI01 – Impact of Identifier Normalization on Vulnerability Detection Techniques.
- PRI02 – A Software Vulnerability Dataset of Large Open Source C/C++ Projects.
- PRI03 – Enhancement in Buffer Overflow (BOF) Detection Capability of Cppcheck Static Analysis Tool.
- PRI08 – Spatio-Temporal Context Reduction: A Pointer-Analysis-Based Static Approach for Detecting Use-After-Free Vulnerabilities.

**Assessment:**

Các nghiên cứu đã sử dụng dữ liệu lỗ hổng C/C++, Big-Vul hoặc các bộ dữ liệu kiểm thử như Juliet.

PRI01 là bằng chứng gần nhất với Population của RQ vì có sử dụng Big-Vul.

Tuy nhiên, chưa có nghiên cứu trong tập evidence xác nhận đúng thiết kế sử dụng 100 hàm cố định từ Big-Vul theo các trường `func_before`, `vul` và CWE ID.

**Conclusion:** P có nền tảng nghiên cứu.

### 2.2. Intervention (I)

**Evidence:**

- PRI01 – Impact of Identifier Normalization on Vulnerability Detection Techniques.
- PRI03 – Enhancement in Buffer Overflow (BOF) Detection Capability of Cppcheck Static Analysis Tool.
- PRI04 – An Efficient Metric-Based Approach for Static Use-After-Free Detection.
- PRI08 – Spatio-Temporal Context Reduction: A Pointer-Analysis-Based Static Approach for Detecting Use-After-Free Vulnerabilities.
- PRI09 – Improving Accuracy and Completeness of Source Code Static Taint Analysis.

**Assessment:**

Các nghiên cứu đã đánh giá Static Analysis, SAST và những công cụ phát hiện lỗ hổng trong mã nguồn C/C++.

Đặc biệt, PRI01 có đề cập trực tiếp đến Flawfinder và Big-Vul.

Tuy nhiên, các nghiên cứu còn lại chủ yếu sử dụng Cppcheck, pointer analysis, symbolic execution hoặc static taint analysis.

Chưa thấy nghiên cứu tập trung vào việc phân tích các hàm không có cảnh báo từ Flawfinder ở risk-level mặc định.

**Conclusion:** I có nền tảng nghiên cứu, trong đó PRI01 là bằng chứng trực tiếp quan trọng nhất.

### 2.3. Comparison (C)

**Registered Comparison:**

Phân bố nhóm CWE của toàn bộ 100 hàm được sử dụng làm tỷ lệ tham chiếu.

**Evidence:**

Các nghiên cứu trong Evidence Table có sử dụng những hình thức so sánh như:

- So sánh nhiều công cụ Static Analysis.
- So sánh phương pháp phát hiện lỗ hổng.
- So sánh kết quả trên các bộ dữ liệu kiểm thử.
- So sánh khả năng phát hiện và tỷ lệ cảnh báo sai.

Tuy nhiên, chưa thấy nghiên cứu thực hiện đúng phép so sánh giữa phân bố CWE của tập hàm Flawfinder không cảnh báo và phân bố CWE trên toàn bộ 100 hàm Big-Vul.

**Conclusion:** C chưa có bằng chứng trực tiếp đáp ứng thiết kế nghiên cứu hiện tại.

### 2.4. Outcome (O)

**Registered Outcome:**

Prevalence (%) của từng nhóm CWE trong tập hàm Flawfinder không đưa ra cảnh báo.

**Evidence:**

- PRI04 – An Efficient Metric-Based Approach for Static Use-After-Free Detection.
- PRI05 – A Statement-Block Relational Architecture for Three-Layer Static Analysis of C Memory-Safety Defects.
- PRI06 – Efficient Identification of Race Condition Vulnerability in C code by Abstract Interpretation and Value Analysis.
- PRI08 – Spatio-Temporal Context Reduction.
- PRI10 – Concretely Mapped Symbolic Memory Locations for Memory Error Detection.

**Assessment:**

Các nghiên cứu đã sử dụng những metric như:

- Detection Rate.
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Number of detected vulnerabilities.
- False Positives và False Negatives.

Tuy nhiên, chưa thấy nghiên cứu đo prevalence (%) của từng nhóm CWE trong tập hàm không có cảnh báo từ Flawfinder và so sánh với phân bố CWE của toàn bộ tập dữ liệu.

**Conclusion:** O có nền tảng về đánh giá phát hiện lỗ hổng nhưng chưa có bằng chứng trực tiếp về metric của RQ.

---

## 3. PICO Evidence Coverage Summary

| PICO | Có bài báo làm nền? | Bằng chứng tiêu biểu | Mức độ |
|---|---|---|---|
| P | Có | PRI01, PRI02, PRI08 | Có nền tảng |
| I | Có | PRI01, PRI03, PRI08 | Có nền tảng |
| C | Chưa có bằng chứng trực tiếp | Các nghiên cứu có baseline khác nhưng không cùng thiết kế | Gap |
| O | Có bằng chứng gián tiếp | PRI04, PRI05, PRI06, PRI08 | Gap về metric |

**Kết luận:** Cả bốn yếu tố PICO đều có nền tảng nghiên cứu ở mức độ khác nhau. Tuy nhiên, C và O chưa có nghiên cứu đáp ứng chính xác thiết kế đã đăng ký.

---

## 4. Has This RQ Already Been Answered?

### 4.1. Strongest Related Study

**PRI01 – Impact of Identifier Normalization on Vulnerability Detection Techniques (2025)**

Đây là nghiên cứu gần nhất với RQ vì có sử dụng Big-Vul và đánh giá Flawfinder/SAST.

Tuy nhiên, trọng tâm của nghiên cứu là ảnh hưởng của identifier normalization đến các phương pháp phát hiện lỗ hổng và kết quả đánh giá.

Nghiên cứu không trả lời trực tiếp câu hỏi:

- Những nhóm CWE nào xuất hiện trong các hàm Flawfinder không cảnh báo?
- Prevalence của từng nhóm CWE trong tập bị bỏ sót là bao nhiêu?
- Phân bố này khác như thế nào so với toàn bộ 100 hàm Big-Vul?

### 4.2. Other Related Studies

Các nghiên cứu còn lại chủ yếu tập trung vào:

- Phát hiện lỗi Use-After-Free.
- Buffer Overflow Detection.
- Integer Overflow Detection.
- Memory Safety Analysis.
- Static Taint Analysis.
- Symbolic Execution.
- Race Condition Detection.

Các công trình này cung cấp nền tảng về Population, Intervention và Outcome nhưng không thực hiện đầy đủ thiết kế nghiên cứu hiện tại.

### 4.3. Conclusion

Trong phạm vi 17 bài INCLUDE hiện tại, chưa tìm thấy nghiên cứu nào trả lời đầy đủ RQ với cả bốn yếu tố PICO.

Đặc biệt, chưa thấy nghiên cứu kết hợp Flawfinder, Big-Vul và phân tích prevalence CWE của các hàm không có cảnh báo theo thiết kế đã đăng ký.

**Result: No exact-match study identified in the current evidence set.**

---

## 5. Identified Research Gaps

| Gap | Description | PICO |
|---|---|---|
| Dataset Gap | Chưa thấy nghiên cứu sử dụng đúng tập 100 hàm Big-Vul cố định theo thiết kế hiện tại. | P |
| Tool Gap | Chưa thấy nghiên cứu tập trung phân tích các nhóm CWE bị Flawfinder bỏ sót ở risk-level mặc định. | I |
| Comparison Gap | Chưa thấy nghiên cứu so sánh phân bố CWE của tập không cảnh báo với toàn bộ 100 hàm. | C |
| Measurement Gap | Chưa thấy nghiên cứu đo prevalence (%) của từng nhóm CWE trong tập hàm Flawfinder không cảnh báo. | O |

### Main Research Gap

Khoảng trống quan trọng nhất nằm ở Comparison và Outcome.

Các nghiên cứu trước đã đánh giá hiệu quả của công cụ phát hiện lỗ hổng bằng những metric tổng quát như Accuracy, Recall, F1-score và Detection Rate.

Tuy nhiên, việc phân tích sự phân bố của các nhóm CWE trong những trường hợp Flawfinder không đưa ra cảnh báo vẫn chưa được giải quyết trong tập tài liệu đã sàng lọc.

Nghiên cứu hiện tại hướng đến việc bổ sung góc nhìn này thông qua phân tích prevalence của từng nhóm CWE và so sánh với phân bố tham chiếu trên toàn bộ tập dữ liệu.

---

## 6. Research Novelty Assessment

### Classification: EXTENSION

| Tiêu chí | Đánh giá |
|---|---|
| Có nghiên cứu về Big-Vul | Có |
| Có nghiên cứu về Flawfinder | Có |
| Có nghiên cứu về Static Analysis | Có |
| Có nghiên cứu về False Negatives | Có |
| Có nghiên cứu phân tích CWE | Có |
| Có nghiên cứu trả lời chính xác RQ | Chưa tìm thấy |
| Có khoảng trống để mở rộng | Có |

### Proposed Contribution

Nghiên cứu mở rộng các công trình trước theo ba hướng:

1. **Dataset-specific analysis:** Sử dụng 100 hàm C/C++ có lỗ hổng được cố định từ Big-Vul.
2. **Missed-vulnerability analysis:** Tập trung vào các hàm không có cảnh báo từ Flawfinder ở risk-level mặc định.
3. **CWE prevalence analysis:** Phân tích tỷ lệ xuất hiện của từng nhóm CWE trong tập bị bỏ sót và so sánh với phân bố tham chiếu.

Nghiên cứu không đề xuất một công cụ Static Analysis mới mà tập trung vào phân tích đặc điểm của các trường hợp công cụ không cảnh báo.

---

## 7. Feasibility Assessment

### Gate 1 – Is the Research Worth Doing?

| Tiêu chí | Kết quả |
|---|---|
| Có vấn đề nghiên cứu cụ thể | PASS |
| Có nghiên cứu nền về Big-Vul | PASS |
| Có nghiên cứu nền về Flawfinder | PASS |
| Có khoảng trống nghiên cứu | PASS |
| Chưa tìm thấy nghiên cứu trả lời đầy đủ RQ | PASS trong phạm vi 17 bài |

**Assessment: PASS**

RQ có cơ sở để tiếp tục nghiên cứu dưới hướng Extension.

### Gate 2 – Is the Research Feasible?

| Tiêu chí | Kết quả |
|---|---|
| Có dataset Big-Vul | PASS |
| Có mã nguồn hàm C/C++ trong `func_before` | PASS theo mô tả dataset |
| Có nhãn `vul` và CWE ID | PASS theo mô tả dataset |
| Có công cụ Flawfinder | Có thể triển khai |
| Có thể xác định hàm không có cảnh báo | Có thể triển khai |
| Đã xác định cách chọn cố định 100 hàm | Cần hoàn thiện |
| Đã hoàn thành mini-pilot 5–10 hàm | NOT YET |
| Đã chốt ngưỡng thống kê | NOT YET |

**Assessment: CONDITIONAL PASS**

Nghiên cứu có tính khả thi về dữ liệu và công cụ. Tuy nhiên, cần hoàn thành mini-pilot trước khi xác nhận toàn bộ thiết kế thực nghiệm.

---

## 8. Methodological Issues to Resolve

Trước khi chuyển sang thực nghiệm, cần làm rõ các vấn đề sau:

### 8.1. Sampling Strategy

Cần xác định cách chọn 100 hàm từ Big-Vul:

- Điều kiện lọc `vul = 1`.
- CWE ID hợp lệ.
- Mã nguồn lấy từ `func_before`.
- Cách chọn mẫu và cố định danh sách 100 hàm.
- Lưu ID và phiên bản CSV để bảo đảm khả năng tái lập.

### 8.2. Flawfinder Configuration

Cần ghi rõ:

- Phiên bản Flawfinder.
- Risk-level mặc định bằng 0.
- Cách chạy trên các hàm C/C++.
- Cách xử lý code fragment.
- Quy tắc xác định hàm không có cảnh báo.

### 8.3. Statistical Analysis

RQ đã đăng ký đề cập đến:

- Fisher's exact test cho từng nhóm CWE so với phần còn lại.
- Holm correction để hiệu chỉnh nhiều phép kiểm định.

Tuy nhiên, phần giả thuyết và kiểm định gợi ý trong đăng ký RQ cũng đề cập đến one-sided exact binomial test để so sánh prevalence với ngưỡng xác định bằng mini-pilot.

Hai phương pháp này cần được phân biệt và thống nhất trước khi thực nghiệm.

Đặc biệt, tập hàm bị bỏ sót là tập con của 100 hàm ban đầu. Vì vậy, cần xác định rõ nhóm đối chứng và bảng 2×2 phù hợp để tránh diễn giải sai kết quả thống kê.

Không được lựa chọn phương pháp kiểm định sau khi đã xem kết quả thực nghiệm.

### 8.4. Minimum Group Size

Chỉ phân tích thống kê các nhóm CWE có ít nhất 5 hàm theo thiết kế đã đăng ký.

Đồng thời, cần báo cáo số lượng thực tế bên cạnh tỷ lệ phần trăm để tránh gây hiểu nhầm khi nhóm có kích thước nhỏ.

---

## 9. Seed Selection Validation

Seed được lựa chọn:

**SEED01 – Spatio-Temporal Context Reduction: A Pointer-Analysis-Based Static Approach for Detecting Use-After-Free Vulnerabilities (2018).**

| Tiêu chí | Giá trị |
|---|---|
| Record ID | PRI08 |
| Discovery | Primary Search |
| Year | 2018 |
| Citation count recorded | 33 |
| DOI | 10.1145/3180155.3180178 |
| Near-RQ | P, I, O (3/4) |
| Decision | INCLUDE |

### Seed Selection Assessment

Seed đáp ứng các điều kiện lựa chọn theo hướng dẫn:

- Được INCLUDE ở Vòng 2.
- Khớp 3/4 yếu tố PICO.
- Citation count nằm trong khoảng 10–200.
- Có liên quan đến Static Analysis và phát hiện lỗi trong mã C.

Seed được sử dụng để thực hiện cả backward và forward snowballing.

---

## 10. Final RQ Decision

### Decision: RETAIN – EXTENSION

Dựa trên Evidence Table gồm 17 bài:

- P có nghiên cứu nền.
- I có nghiên cứu nền, đặc biệt là PRI01.
- C chưa có nghiên cứu trực tiếp theo thiết kế đã đăng ký.
- O có nghiên cứu nền về các metric phát hiện lỗ hổng nhưng chưa có outcome prevalence CWE như RQ.
- Chưa tìm thấy nghiên cứu trả lời đầy đủ RQ trong tập evidence hiện tại.

Vì vậy, RQ có cơ sở để tiếp tục theo hướng Extension.

Không cần thay đổi câu hỏi nghiên cứu ở giai đoạn này. Tuy nhiên, cần hoàn thành mini-pilot, thống nhất phương pháp kiểm định và cố định 100 hàm trước khi thực hiện nghiên cứu chính thức.

### Final Conclusion

**The registered RQ is supported by the current evidence base and can be retained as an Extension.**

The proposed contribution is to investigate the CWE-group distribution among vulnerable C/C++ functions missed by Flawfinder on a fixed sample of Big-Vul, and compare that distribution with the published CWE distribution across all selected functions.

This analysis provides a more specific perspective on the limitations of static vulnerability detection tools beyond aggregate detection metrics.
