# Research Gap Analysis

Cập nhật ngày 15/12/2026.

## 1. Research Question

**RQ:** Flawfinder bỏ sót lỗ hổng thuộc nhóm CWE nào trên Big-Vul?

**English:** Which CWE groups does Flawfinder miss on Big-Vul?

Câu hỏi nghiên cứu mở rộng:

In 100 fixed vulnerable C/C++ functions from Big-Vul, does the prevalence of each CWE group among the functions on which Flawfinder raises no warning differ from its prevalence across all 100 functions under the published CWE labels?

## 2. PICO Framework

| Thành phần | Nội dung |
|---|---|
| Population (P) | 100 hàm C/C++ có lỗ hổng từ Big-Vul, sử dụng `func_before`, nhãn `vul = 1` và CWE ID được công bố. |
| Intervention (I) | Flawfinder ở risk-level mặc định (0). Hàm không nhận được cảnh báo nào được xem là bị bỏ sót. |
| Comparison (C) | Phân bố các nhóm CWE trên toàn bộ 100 hàm, sử dụng làm tỷ lệ tham chiếu. |
| Outcome (O) | Prevalence (%) của từng nhóm CWE trong tập hàm Flawfinder bỏ sót và mức độ khác biệt so với phân bố tham chiếu. |

## 3. Evidence Overview

Tập evidence hiện tại gồm 17 bài báo:

- 13 bài từ tìm kiếm chính.
- 4 bài từ forward snowballing.
- Các bài được xuất bản trong giai đoạn 2015–2026.

### 3.1. Mức độ tương đồng với RQ

| Mức độ tương đồng | Số bài |
|---|---:|
| Khớp 2/4 yếu tố PICO | 3 |
| Khớp 3/4 yếu tố PICO | 14 |
| Khớp 4/4 yếu tố PICO | 0 |
| **Tổng cộng** | **17** |

Các kết quả trên dựa vào đánh giá Near-RQ trong Evidence Table, chủ yếu từ abstract và metadata. Chưa xem đây là kết quả xác nhận toàn văn.

### 3.2. Evidence theo từng thành phần PICO

| Thành phần | Bằng chứng hiện có | Nhận xét |
|---|---|---|
| P | Big-Vul, Juliet và các bộ dữ liệu lỗ hổng C/C++ | Có nhiều nghiên cứu sử dụng dữ liệu lỗ hổng C/C++, nhưng chưa tập trung đúng tập 100 hàm Big-Vul của RQ. |
| I | Flawfinder, Cppcheck, Static Analysis, Symbolic Execution, Pointer Analysis | Có nghiên cứu về Flawfinder và SAST, nhưng phần lớn sử dụng công cụ hoặc phương pháp khác. |
| C | Các công cụ phát hiện lỗ hổng và phương pháp phân tích tĩnh | Chưa thấy nghiên cứu sử dụng phân bố CWE của toàn bộ 100 hàm làm tỷ lệ tham chiếu theo đúng thiết kế hiện tại. |
| O | Accuracy, F1-score, Detection Rate, số lỗi phát hiện hoặc bỏ sót | Chưa thấy nghiên cứu đo prevalence (%) của từng nhóm CWE trong tập Flawfinder không cảnh báo và so sánh với toàn bộ 100 hàm. |

## 4. Identified Research Gap

### GAP 1 – Population / Dataset Gap

Các nghiên cứu hiện có sử dụng nhiều bộ dữ liệu và chương trình C/C++ khác nhau, chẳng hạn Big-Vul, Juliet và các dự án mã nguồn mở.

Tuy nhiên, trong phạm vi 17 bài hiện tại, chưa thấy nghiên cứu tập trung vào một tập cố định gồm 100 hàm C/C++ có lỗ hổng từ Big-Vul để phân tích riêng các nhóm CWE bị Flawfinder bỏ sót.

### GAP 2 – Intervention Gap

Một số nghiên cứu đã đánh giá công cụ Static Analysis và có đề cập Flawfinder.

Đặc biệt, nghiên cứu *Impact of Identifier Normalization on Vulnerability Detection Techniques* (2025) có đánh giá Flawfinder trên Big-Vul.

Tuy nhiên, trọng tâm của nghiên cứu này là ảnh hưởng của identifier normalization đến hiệu quả phát hiện lỗ hổng, không phải phân tích riêng các nhóm CWE trong những hàm mà Flawfinder không đưa ra cảnh báo.

### GAP 3 – Comparison Gap

Các nghiên cứu thường đánh giá công cụ bằng cách so sánh kết quả phát hiện, độ chính xác hoặc F1-score.

Trong tập tài liệu đã sàng lọc, chưa thấy nghiên cứu thực hiện phép so sánh theo thiết kế:

- Phân bố CWE trong toàn bộ 100 hàm.
- Phân bố CWE trong tập hàm Flawfinder không đưa ra cảnh báo.
- Mức độ khác biệt giữa hai phân bố.

### GAP 4 – Outcome / Measurement Gap

Đây là khoảng trống quan trọng nhất đối với RQ hiện tại.

Các nghiên cứu đã báo cáo nhiều metric như:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Detection rate.
- Number of detected vulnerabilities.

Tuy nhiên, chưa thấy nghiên cứu trong tập evidence hiện tại phân tích prevalence (%) của từng nhóm CWE trong tập False Negative của Flawfinder và so sánh với tỷ lệ của nhóm đó trên toàn bộ tập dữ liệu.

## 5. Proposed Research Contribution

Nghiên cứu dự kiến mở rộng các công trình trước bằng cách tập trung vào phân bố nhóm CWE trong những trường hợp Flawfinder bỏ sót.

Thiết kế thực nghiệm dự kiến:

1. Chọn cố định 100 hàm C/C++ có nhãn lỗ hổng từ Big-Vul.
2. Thu thập mã nguồn từ trường `func_before` và CWE ID tương ứng.
3. Chạy Flawfinder với risk-level mặc định bằng 0.
4. Xác định các hàm không nhận được cảnh báo.
5. Tính prevalence (%) của từng nhóm CWE trong tập bị bỏ sót.
6. So sánh với prevalence của các nhóm CWE trên toàn bộ 100 hàm.
7. Chỉ phân tích thống kê các nhóm có ít nhất 5 hàm.
8. Sử dụng Fisher's exact test và hiệu chỉnh Holm cho các phép kiểm định theo nhóm.
9. Đọc lại các hàm bị bỏ sót để tìm các đặc điểm mã nguồn chung.

## 6. Limitations and Threats

Các hạn chế cần lưu ý:

- Big-Vul chứa các hàm mã nguồn riêng lẻ, không phải toàn bộ dự án đã biên dịch.
- Flawfinder có thể hoạt động khác nhau khi phân tích code fragment so với source file hoàn chỉnh.
- Một số nhóm CWE có số lượng mẫu nhỏ.
- Kết quả phụ thuộc vào phiên bản dataset và cách chọn 100 hàm.
- Không có cảnh báo không nhất thiết đồng nghĩa với việc công cụ không thể phát hiện mọi dạng lỗ hổng thuộc CWE đó.
- Các kết luận về khoảng trống nghiên cứu hiện chỉ giới hạn trong 17 bài đã thu thập và sàng lọc, không khẳng định chưa có nghiên cứu nào khác trên thế giới.

## 7. Preliminary Gap Conclusion

Dựa trên 17 bài trong Evidence Table, có thể nhận thấy các nghiên cứu trước đã cung cấp nền tảng về phát hiện lỗ hổng C/C++, Static Analysis và đánh giá hiệu quả công cụ.

Tuy nhiên, trong phạm vi tài liệu đã tìm kiếm, chưa thấy công trình nào kết hợp đầy đủ bốn yếu tố PICO của RQ hiện tại: tập 100 hàm lỗ hổng Big-Vul, Flawfinder ở risk-level mặc định, phân bố CWE của toàn bộ tập làm đối chứng và prevalence của từng nhóm CWE trong tập hàm không có cảnh báo.

Vì vậy, hướng nghiên cứu có thể được xem là một hướng **Extension**, tập trung vào phân tích sâu đặc điểm CWE của các trường hợp Flawfinder bỏ sót thay vì chỉ đánh giá hiệu quả phát hiện tổng thể.

Đây là kết luận sơ bộ và cần được xác nhận sau khi hoàn tất kiểm tra toàn văn.
