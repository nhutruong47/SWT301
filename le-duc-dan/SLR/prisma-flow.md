
# PRISMA Flow

Cập nhật ngày 15/12/2026.

Quy trình lựa chọn tài liệu gồm hai nhánh:

1. Primary Search: Tìm kiếm tài liệu trên IEEE Xplore.
2. Snowballing: Tìm kiếm ngược và xuôi từ seed SEED01.

## 1. PRISMA Flow Diagram

```mermaid
flowchart TD

    subgraph Primary["PRIMARY SEARCH - IEEE XPLORE"]
        A["Records collected<br/>217"]
        B["Records screened<br/>217"]
        C["Excluded in Round 1<br/>196"]
        D["Included in Round 1<br/>21"]
        E["Transferred to V2 / Final list<br/>13"]
        F["Unreconciled records<br/>8"]

        A --> B
        B --> C
        B --> D
        D --> E
        D --> F
    end

    subgraph Snowball["SNOWBALLING - SEED SEED01"]
        S["Candidate records<br/>59"]
        T["Backward records<br/>55"]
        U["Forward records<br/>4"]
        V["Backward EXCLUDE<br/>45"]
        W["Backward UNSURE<br/>10"]
        X["Forward INCLUDE<br/>4"]

        S --> T
        S --> U
        T --> V
        T --> W
        U --> X
    end

    E --> TOTAL["TOTAL INCLUDE IN WORKBOOK<br/>17"]
    X --> TOTAL
```

**Lưu ý:** 8 records chưa đối chiếu được ở nhánh Primary Search chưa được tự động tính là EXCLUDE. Số liệu cần được xác minh với CSV trước khi chốt PRISMA.

## 2. Primary Search

| **Mục** | **Số hồ sơ** |
|---|---:|
| Records collected | 217 |
| Records screened in Round 1 | 217 |
| EXCLUDE in Round 1 | 196 |
| INCLUDE in Round 1 | 21 |
| Records in V2 | 13 |
| Records requiring reconciliation | 8 |

Đối chiếu:

- 217 = 196 + 21.
- 21 = 13 + 8.

## 3. Snowballing from SEED01

| **Mục** | **Số hồ sơ** |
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

Có thêm một dòng SEARCH_NOTE trong CSV Snowball. Dòng này không phải bài báo và không được tính vào tổng số records.

## 4. Final Included Studies

Theo `03_final_included`:

| **Nguồn** | **Số bài INCLUDE** |
|---|---:|
| Primary Search | 13 |
| Forward Snowballing | 4 |
| **Total INCLUDE recorded** | **17** |

Đối chiếu:

13 + 4 = 17.

**Trạng thái:** 17 bài hiện được ghi nhận INCLUDE trong workbook. Việc xác minh toàn văn và lưu PDF vẫn cần hoàn tất theo cột Full_text_status.

## 5. Outstanding Screening Records

| **Vấn đề** | **Số lượng** |
|---|---:|
| Primary records chưa đối chiếu giữa V1 và V2 | 8 |
| Backward snowball UNSURE | 10 |
| Primary included cần xác minh full-text/PDF | 13 |
| Forward included cần lưu PDF | 4 |

Các hồ sơ trên cần được xử lý trước khi chốt tập tài liệu cuối cùng.

## 6. Related Files

- [Search Log](search-log.md)
- [Research Gap](research-gap.md)
- [Evidence Table](evidence-table.md)
- [Primary Search Records](search-data/01_all_records.csv)
- [Round 1 Screening](search-data/02_after_screening_v1.csv)
- [Final Included Studies](search-data/03_final_included.csv)
- [Snowball Records](search-data/snowball.csv)
