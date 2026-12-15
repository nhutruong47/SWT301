
# Search Log

Cập nhật ngày 15/12/2026.

## 1. Research Information

| Mục | Nội dung |
|---|---|
| Research Question | Which CWE groups does Flawfinder miss on Big-Vul? |
| Research Topic | Static Analysis, Software Vulnerability Detection |
| Population | Vulnerable C/C++ functions from Big-Vul |
| Intervention | Flawfinder |
| Comparison | Published CWE distribution across all selected functions |
| Outcome | CWE prevalence among functions missed by Flawfinder |
| Primary Database | IEEE Xplore |
| Search Date | 10/12/2026 |
| Snowball Seed | SEED01 |

## 2. Primary Search

### 2.1. Database

IEEE Xplore.

### 2.2. Search Date

10/12/2026, approximately 16:42.

### 2.3. Search String

```text
("Big-Vul" OR BigVul OR Devign OR DiverseVul OR CVEfixes OR Juliet OR "NIST SARD" OR PrimeVul OR "vulnerability dataset" OR "vulnerability benchmark") AND ("vulnerability detection" OR "static analysis" OR "vulnerable code" OR "software security" OR "security weaknesses" OR "vulnerability classification")
```

### 2.4. Search Results

| Mục | Số lượng |
|---|---:|
| Records collected from IEEE Xplore | 217 |
| Records screened in Vòng 1 | 217 |
| EXCLUDE in Vòng 1 | 196 |
| INCLUDE in Vòng 1 | 21 |
| Records listed in `02_after_screening_v1` | 13 |
| Records requiring reconciliation | 8 |

### 2.5. Screening Notes

Các records được sàng lọc theo Population và Intervention.

Các lý do loại trừ chủ yếu:

- Không nghiên cứu lỗ hổng bảo mật trong mã nguồn C/C++.
- Không sử dụng hoặc đánh giá Static Analysis/SAST.
- Tập trung vào Machine Learning, Deep Learning hoặc LLM mà không có đánh giá Static Analysis.
- Không phù hợp phạm vi nghiên cứu.
- Không đáp ứng mốc thời gian xuất bản.

Các records được giữ lại cần kiểm tra thêm:

- Publication Type.
- Publication Year.
- Language.
- Experimental Evidence.
- DOI hoặc URL.
- Mức độ liên quan với PICO.

**Lưu ý kiểm tra dữ liệu:** Sheet V1 ghi nhận 21 INCLUDE, nhưng sheet `02_after_screening_v1` hiện có 13 records. Cần đối chiếu 8 records còn thiếu trước khi chốt PRISMA.

## 3. Snowballing

### 3.1. Seed Selection

| Mục | Nội dung |
|---|---|
| Seed ID | SEED01 |
| Seed Title | Spatio-Temporal Context Reduction: A Pointer-Analysis-Based Static Approach for Detecting Use-After-Free Vulnerabilities |
| Year | 2018 |
| DOI | 10.1145/3180155.3180178 |
| Venue | ICSE |

Seed được lựa chọn vì nghiên cứu liên quan đến Static Analysis, Pointer Analysis và phát hiện lỗi Use-After-Free trong chương trình C.

Theo Evidence Table, seed có mức Near-RQ là 3/4 yếu tố PICO.

### 3.2. Backward Snowballing

Nguồn: Reference list của seed.

| Mục | Số lượng |
|---|---:|
| Records collected | 55 |
| EXCLUDE | 45 |
| UNSURE | 10 |
| INCLUDE | 0 |

Lý do EXCLUDE phổ biến:

- Xuất bản trước năm 2015.
- Không phải nghiên cứu/bài báo thực nghiệm phù hợp.
- Là tài liệu công cụ, dataset hoặc documentation.

Các records UNSURE cần được kiểm tra abstract/full-text trước khi đưa ra quyết định cuối cùng.

### 3.3. Forward Snowballing

Nguồn: OUCI citing-works list và các nguồn publisher/institutional được ghi trong CSV.

| Mục | Số lượng |
|---|---:|
| Forward candidate records | 4 |
| INCLUDE | 4 |
| EXCLUDE | 0 |
| UNSURE | 0 |

Có một dòng `FW-SEARCH-01` ghi chú quá trình tìm citation. Đây là SEARCH_NOTE, không phải bài báo và không được tính là record trong PRISMA.

### 3.4. Snowballing Summary

| Mục | Số lượng |
|---|---:|
| Backward records | 55 |
| Forward records | 4 |
| Total candidate records | 59 |
| EXCLUDE | 45 |
| UNSURE | 10 |
| INCLUDE | 4 |

Đối chiếu:

- 55 + 4 = 59.
- 45 + 10 + 4 = 59.

## 4. Included Studies

Theo sheet `03_final_included`:

| Discovery Source | INCLUDE |
|---|---:|
| Primary Search | 13 |
| Forward Snowballing | 4 |
| **Total** | **17** |

Các bài này được đưa vào danh sách INCLUDE hiện tại.

Tuy nhiên, trạng thái Full_text_status trong workbook vẫn ghi cần đối chiếu hoặc lưu PDF. Vì vậy, chưa xem 17 bài là đã hoàn tất xác minh toàn văn.

## 5. Search Data Files

| File | Nội dung |
|---|---|
| `search-data/01_all_records.csv` | Records thu thập từ tìm kiếm chính |
| `search-data/02_after_screening_v1.csv` | Records được đưa qua bước sàng lọc tiếp theo |
| `search-data/03_final_included.csv` | Danh sách bài INCLUDE |
| `search-data/snowball.csv` | Records thu thập từ backward và forward snowballing |

## 6. Outstanding Issues

Các vấn đề cần xử lý:

1. Đối chiếu 8 records INCLUDE trong V1 chưa xuất hiện trong `02_after_screening_v1`.
2. Xác nhận toàn văn và lưu PDF cho các bài INCLUDE.
3. Đọc toàn văn 10 records UNSURE từ backward snowballing.
4. Kiểm tra DOI, URL và metadata của các bài.
5. Xác nhận seed đáp ứng đầy đủ yêu cầu INCLUDE ở Vòng 2.
6. Bổ sung các cơ sở dữ liệu khác nếu cần để tăng độ bao phủ tìm kiếm.

## 7. Reproducibility Notes

Các số liệu trong file này được lấy từ workbook hiện tại.

- Không tự suy diễn số lượng bản ghi trùng vì workbook chưa ghi rõ số liệu deduplication.
- Không tính SEARCH_NOTE là một bài báo.
- Không tính UNSURE là INCLUDE.
- Không xem hồ sơ chưa lưu hoặc chưa xác minh PDF là full-text confirmed.
- Các quyết định sàng lọc cần được cập nhật đồng bộ vào CSV và PRISMA.
