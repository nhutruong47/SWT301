# Hồ sơ SLR cá nhân

Lê Đức Dần · SE180750 · IEEE Xplore Digital Library · SWT301 · Cập nhật 15/12/2026

## 1. Thông tin nghiên cứu

| **Mục** | **Nội dung** |
|---|---|
| Research Question | Flawfinder bỏ sót lỗ hổng thuộc nhóm CWE nào trên Big-Vul? |
| English RQ | Which CWE groups does Flawfinder miss on Big-Vul? |
| Population (P) | 100 hàm C/C++ có lỗ hổng từ Big-Vul |
| Intervention (I) | Flawfinder với risk-level mặc định (0) |
| Comparison (C) | Phân bố CWE giữa các hàm bị bỏ sót và toàn bộ tập 100 hàm |
| Outcome (O) | CWE prevalence (%) và CWE-specific miss rate |
| Primary Search Database | IEEE Xplore Digital Library |
| Snowballing | Theo Search Log và seed nghiên cứu |
| Research Direction | Extension |

## 2. Tài liệu nộp

| **Mục** | **Tệp** | **Nội dung** |
|---|---|---|
| Nhật ký tìm kiếm | [Search Log](search-log.md) | Truy vấn IEEE Xplore, thời điểm tìm kiếm, số kết quả và ghi chú tìm kiếm. |
| Sơ đồ sàng lọc | [PRISMA Flow](prisma-flow.md) · [Sơ đồ PNG](prisma-flow.png) | Quy trình tìm kiếm, loại trùng, sàng lọc V1, truy xuất toàn văn và đánh giá V2. |
| Danh mục bài báo | [Included Papers](included-papers.md) | Danh sách bài báo INCLUDE, DOI và nguồn truy cập. |
| Trích xuất bằng chứng | [Evidence Table](evidence-table.md) | Tổng hợp phương pháp, dataset, công cụ, kết quả và mức độ liên quan đến RQ. |
| Research Gap | [Research Gap Analysis](research-gap.md) | Phân tích khoảng trống nghiên cứu theo PICO. |
| Kiểm tra RQ | [RQ Check](rq_check.md) | Đánh giá tính phù hợp và khả thi của câu hỏi nghiên cứu. |

## 3. Kết quả tìm kiếm và sàng lọc

Sử dụng IEEE Xplore Digital Library làm cơ sở dữ liệu tìm kiếm chính.

Các số liệu tìm kiếm, sàng lọc và snowballing được trình bày trong PRISMA Flow và Search Log.

**Lưu ý:** Cập nhật số liệu theo CSV và Search Log thực tế trước khi nộp.

## 4. Research Gap

**Main Gap: Outcome / Measurement Gap**

Lack of CWE-Specific False Negative Distribution Analysis for Flawfinder on Big-Vul.

Nghiên cứu tập trung phân tích các nhóm CWE xuất hiện trong những hàm mà Flawfinder không đưa ra cảnh báo phù hợp, đồng thời so sánh CWE-specific miss rate giữa các nhóm.

Chi tiết: [Research Gap Analysis](research-gap.md).

## 5. Research Focus

**CWE-Specific False Negative Analysis of Flawfinder on Big-Vul.**

**Research Direction:** Extension.
