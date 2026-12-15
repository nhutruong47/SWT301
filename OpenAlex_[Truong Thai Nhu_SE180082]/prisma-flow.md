# PRISMA Flow cá nhân

**Trạng thái: bản kiểm số tạm thời, chưa chốt.** Không dùng số trong hình mẫu. Phễu chính là export OpenAlex ngày 07/12, không cộng 70 bản bổ sung OA sau đó. Nhánh snowball chỉ dùng P07, không lấy tổng của 9 seed. Các số có nguồn trong [search-log.md](search-log.md) và ba CSV dưới đây.

```mermaid
flowchart TD
    X["OpenAlex gốc: 153"] -->|"2 EC-D đã xác nhận"| Y["Sau đối chiếu trùng: 151"]
    Y --> Z["V1 loại: 25"]
    Y --> W["Chuyển xét toàn văn: 126"]
    W --> V["V2 loại: 22"]
    W --> P["V2 chưa chốt: 91"]
    W --> U["Phễu chính: 13 INCLUDE"]
    U -->|"Chọn P07 làm seed"| S["Snowball: 20 thêm vào 01"]
    S --> S1["Snowball V1 loại: 6"]
    S --> S2["Snowball chuyển xét toàn văn: 14"]
    S2 --> S3["Snowball V2 loại: 1"]
    S2 --> SP["Snowball V2 chưa chốt: 10"]
    S2 --> K["Snowball: 3 INCLUDE"]
    U --> T["Tổng hiện tại: 16 INCLUDE"]
    K --> T
```

| Ô theo mẫu | Giá trị | Cách đếm |
|---|---:|---|
| XX — Paper từ nguồn | 153 | Dòng dữ liệu trong export OpenAlex gốc. |
| YY — Sau dedup | 151 | `source = search` trong 01; chỉ trừ hai EC-D đã có căn cứ. |
| ZZ — Loại V1 | 25 | `source = search`, `v1_decision = EXCLUDE` trong 02. |
| WW — Sang xét toàn văn | 126 | `source = search` trong 03; **không phải** 126 bài đã đọc. |
| VV — Loại V2 | 22 | `source = search`, `v2_decision = EXCLUDE` trong 03; có cả lý do từ metadata đã xác nhận. |
| UU — INCLUDE chính | 13 | `source = search`, `v2_decision = INCLUDE` trong 03. |
| SS — Snowball thêm vào 01 | 20 | `source = snowball-back` hoặc `snowball-fwd` trong 01; 7 lùi + 13 tiến. |
| S1 — Snowball loại V1 | 6 | `source = snowball-*`, `v1_decision = EXCLUDE` trong 02. |
| S2 — Snowball sang xét toàn văn | 14 | `source = snowball-*` trong 03; không phải 14 bài đã đọc. |
| S3 — Snowball loại V2 | 1 | `source = snowball-*`, `v2_decision = EXCLUDE` trong 03. |
| KK — INCLUDE từ snowball | 3 | `source = snowball-*`, `v2_decision = INCLUDE` trong 03; 2 lùi + 1 tiến. |
| Tổng INCLUDE hiện tại | **16** | UU + KK; lọc `v2_decision = INCLUDE` trong 03. |

**Đối chiếu:** 153 − 2 = 151; 151 − 25 = 126; 126 − 22 − **91 chưa chốt** = 13. Nhánh P07: 20 − 6 = 14; 14 − 1 − **10 chưa chốt** = 3; 13 + 3 = **16**. Ô **Full-text đọc** không điền `126` hoặc `14` mà không nói rõ đây là số chuyển sang vòng 2. Bộ kiểm chuẩn chỉ cân theo `WW − VV = UU` và `S2 − S3 = KK` sau khi toàn bộ hồ sơ đã chốt; không đưa hồ sơ UNSURE vào EXCLUDE để ép khớp.

[01 – All records](01_all_records.csv) · [02 – V1 decisions](02_after_screening_v1.csv) · [03 – V2 decisions](03_final_included.csv). Trong 03, `read` có bằng chứng đọc; `chapter` là chương luận án tác giả; `unavailable` là chưa truy xuất được bản cần kiểm; `unverified` là chưa xác nhận trạng thái đọc từ nhật ký. File PDF không được kèm trong bản công khai; đối chiếu qua DOI và nguồn toàn văn khi có. Không suy ra số đã đọc tuyệt đối của lịch sử từ số dòng 03. Bản chính dùng lại nhãn R1 lịch sử; chưa tái sàng lọc độc lập toàn bộ theo RQ mới.
