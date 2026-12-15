# PRISMA cá nhân — tạm thời

```mermaid
flowchart TD
 A[Google Scholar: 263] --> B[Sau dedup: 260]
 A --> X[Trùng: 3]
 B --> C[Chuyển full-text: 13]
 B --> Y[Loại V1: 247]
 C --> D[INCLUDE: 6]
 C --> Z[Loại V2: 2]
 C --> P[Chưa chốt: 5]
 S[Snowballing: 12 ứng viên ưu tiên] --> T[Chuyển full-text: 7]
 S --> U[Loại V1: 5]
 T --> V[INCLUDE: 2]
 T --> W[Loại V2: 2]
 T --> Q[Thiếu PDF: 2; Unsure: 1]
 D --> F[Tổng INCLUDE tạm: 8]
 V --> F
```

| Giai đoạn | Search | Snowballing |
|---|---:|---:|
| Sàng lọc V1 | 260 | 12 |
| Loại V1 | 247 | 5 |
| Chuyển full-text | 13 | 7 |
| Loại V2 | 2 | 2 |
| Chưa có quyết định/PDF | 5 | 2 |
| Unsure V2 | 0 | 1 |
| INCLUDE | 6 | 2 |

Nguồn: workbook mới nhất, sheet Frisma, 03_final_include, snowball_review. Số raw và dedup theo nhật ký. 12 ứng viên là tập ưu tiên, không đại diện toàn bộ 247 kết quả nguồn snowballing. Tổng 8 INCLUDE chưa phải kết quả cuối.
