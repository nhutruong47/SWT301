# prisma-flow.md – nguồn arXiv

Số đếm lấy từ sheet `PRISMA` (công thức tính trên file Excel v4).

## Phễu chính

| Ô PRISMA | Số | Cách đếm |
|---|---|---|
| Paper từ nguồn (XX) | 424 | số dòng 01_all_records (tính cả trùng) |
| Bản trùng đã loại | 12 | trùng theo arXiv ID |
| Sau bỏ trùng (YY) | 412 | số dòng 02_after_screening_v1 |
| Loại vòng 1 (ZZ) | 263 | Title/Abstract Decision = EXCLUDE |
| Chuyển sang full-text (INCLUDE + UNSURE) | 149 | 148 INCLUDE + 1 UNSURE |
| Đã có quyết định full-text (vòng 2) | 3 | 2 INCLUDE + 1 EXCLUDE |
| Loại vòng 2 (VV) | 1 | ARX-0389 (tạm thời) |
| Final phễu chính (UU) | 2 | ARX-0004; ARX-0051 (V1 EXCLUDE, được đưa lại để đọc full-text) |
| Chưa đọc full-text | 146 | mới ở mức abstract; chưa phân loại vòng 2 |

Kiểm: 424 − 12 = 412; 412 − 263 = 149; 149 = 148 INCLUDE + 1 UNSURE.

## Nhánh snowballing (riêng)

| Ô | Số |
|---|---|
| Thêm vào 01 (SS) | 5 (chỉ lượt lùi) |
| Include từ snowballing (KK) | 0 (5 bài đang PENDING full-text) |
| Final included tổng = UU + KK | 2 |

## Việc chưa chốt (số này CHƯA phải kết quả cuối)

- 146 bài chưa đọc full-text: phễu vòng 2 chưa đóng nên "Final = 2" là mức tạm thời.
- Lượt tiến của snowball chưa làm; 5 bài snowball lùi đang chờ PDF.
- Audit vòng 1: 12 bài INCLUDE được đề xuất đổi sang EXCLUDE (lạc đề) và 8 bài cần xem lại; quyết định gốc chưa bị đổi.
