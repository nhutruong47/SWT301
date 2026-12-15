# PRISMA cá nhân

Cập nhật ngày 14/12/2026. Cả hai nhánh dùng Semantic Scholar. Lượt tìm kiếm từ khóa có trạng thái PARTIAL do HTTP 429. Lượt snowballing đã thu đủ danh sách mà API trả về cho seed R0204 theo cả hai hướng.

```mermaid
flowchart TD
    subgraph Search["Tìm kiếm từ khóa"]
    A["Bản ghi thu được · 362"] --> B["Sau loại trùng · 306"]
    A --> D["Bỏ trùng EC-D · 56"]
    B --> C["Sàng lọc Vòng 1 · 306"]
    C --> E["Loại Vòng 1 · 241"]
    C --> F["Cần toàn văn · 65"]
    F --> G["Không truy xuất được toàn văn · 12"]
    F --> H["Đã đánh giá toàn văn · 53"]
    H --> I["Loại Vòng 2 · 4"]
    H --> J["Unsure Vòng 2 · 1"]
    H --> K["INCLUDE · 48"]
    end
    subgraph Snow["Snowballing một lượt · R0204"]
        S["151 mục đã lướt · 47 hồ sơ thêm vào 01"] --> T["Cần toàn văn · 31"]
        S --> X["Loại Vòng 1 · 16"]
        T --> Y["Không truy xuất được toàn văn · 11"]
        T --> U["Đã đánh giá toàn văn · 20"]
        U --> V["Loại Vòng 2 · 10"]
        U --> W["Unsure Vòng 2 · 2"]
        U --> Z["INCLUDE từ snowball · 8"]
    end
    K --> R["Tổng INCLUDE · 56"]
    Z --> R
```

Các hồ sơ không truy xuất được toàn văn được đếm ở bước truy xuất. Số EXCLUDE ở Vòng 2 tính trên các bài đã đọc theo IC/EC.

## Tìm kiếm từ khóa

| Mục | Số hồ sơ |
| --- | ---: |
| Bản ghi thu được | 362 |
| Bản ghi loại trùng EC-D | 56 |
| Bản ghi sàng lọc Vòng 1 | 306 |
| Loại Vòng 1 | 241 |
| Cần truy xuất toàn văn | 65 |
| Không truy xuất được toàn văn | 12 |
| Đã đánh giá toàn văn | 53 |
| Loại Vòng 2 | 4 |
| Unsure Vòng 2 | 1 |
| INCLUDE | **48** |

Đối chiếu số liệu. 362 − 56 = 306. 306 − 241 = 65. 65 = 12 + 53. 53 = 4 + 1 + 48.

## Snowballing từ seed R0204

| Mục | Số hồ sơ |
| --- | ---: |
| Mục Semantic Scholar đã lướt | 151 |
| Thêm vào CSV 01 sau lướt tiêu đề và bỏ trùng | 47 |
| Loại Vòng 1 | 16 |
| Cần truy xuất toàn văn | 31 |
| Không truy xuất được toàn văn | 11 |
| Đã đánh giá toàn văn | 20 |
| Loại Vòng 2 | 10 |
| Unsure Vòng 2 | 2 |
| INCLUDE | **8** |

Đối chiếu số liệu snowballing. 47 − 16 = 31. 31 = 11 + 20. 20 = 10 + 2 + 8.

**Tổng INCLUDE là 48 + 8 = 56.** Toàn bộ 56 bài có PDF cục bộ. Loại khỏi tập tổng hợp 23 hồ sơ vì không truy xuất được toàn văn (12 tìm từ khóa và 11 snowball). Có 3 hồ sơ Unsure sau khi đọc toàn văn.

[Sơ đồ PRISMA dạng ảnh](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/prisma-flow.png) · [Search Log](search-log.md) · [Lượt snowball từ R0204](https://github.com/nhutruong47/SWT301/blob/13e7d2c2f797f9681aebbf603da4fb7f189e72c8/tong-vy-thuan/SLR/search-data/snowball-R0204.csv) · [Vòng 1](02_after_screening_v1.csv) · [Vòng 2](03_final_included.csv)
