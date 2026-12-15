# search-log.md – nguồn arXiv

## 1. Truy vấn đã chạy

| ID | Truy vấn (trường Abstract) | Ngày chạy (UTC) | Kết quả đọc được | Kỳ vọng | Ghi chú |
|---|---|---|---|---|---|
| A01 | Flawfinder | 2026-12-11T07:52:36+00:00 | 2 | 2 | HTML search results page (arXiv reported 2 results for this query; start=0). |
| A02 | static analysis AND CWE | 2026-12-11T07:52:36+00:00 | 45 | 45 | HTML search results page (arXiv reported 45 results for this query; start=0). |
| A03-P1 | Vulnerability detection C/C++ (page 1) | 2026-12-11T07:52:36+00:00 | 200 | 200 | HTML search results page (arXiv reported 258 results for this query; start=0). |
| A03-P2 | Vulnerability detection C/C++ (page 2) | 2026-12-11T07:52:36+00:00 | 58 | 58 | HTML search results page (arXiv reported 258 results for this query; start=200). |
| A04 | False negative vulnerability | 2026-12-11T07:52:36+00:00 | 119 | 149 | FALLBACK: arXiv API (the result count may differ slightly from the search page). |
| TOTAL | | | 424 | 454 | 412 unique arXiv IDs; duplicate occurrences are retained in 01_all_records. |

URL đầy đủ của từng truy vấn nằm ở cột `Search URL` trong sheet `Search Log` của file Excel.

Giới hạn đã biết: A04 chỉ đọc được 119/149 bản ghi (dùng API dự phòng), có thể thiếu ~30 bản ghi; nên chạy lại trên trang tìm kiếm arXiv nếu cần tái lập.

Điều chỉnh string/ghi chú: các truy vấn dùng cụm ngắn, không phải String A đủ 3 khối P/I/O. Đã nhận thấy bỏ sót 2 bài sát RQ chỉ nhắc Flawfinder trong phần thân (2407.12241, 2311.12420); cần thêm lượt tìm theo toàn văn (all:) nếu nhóm đồng ý.

## 2. Snowballing (một lượt, nguồn arXiv)

| Seed | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số include cuối |
|---|---|---|---|---|---|
| arXiv:2307.04080 (Harzevili et al., ISSRE 2023) | 1 | backward (references) | 67 | 5 | 0 |
| arXiv:2307.04080 | 1 | forward (citations) | 0 | 0 | 0 |

Lý do chọn seed (ghi theo bước 7): Included at full-text; 4/4 near_rq (C/C++ vulnerable fix code, Flawfinder, 5-tool comparison, per-CWE ground truth vs detection); cites the closest prior work (Lipp 2022). Citation count NOT verified (10-200 criterion unchecked).

Chưa làm: lượt tiến (forward) vì cần tab "Cited by" của Semantic Scholar/Google Scholar; số citation của seed chưa kiểm nên điều kiện 10–200 chưa xác nhận.

### Record tìm được bằng snowballing / tìm bổ sung

| Tiêu đề | Tác giả / năm / nơi đăng | DOI / URL | source | seed | Title/Abstract | Lý do | Full-text | Mức đọc |
|---|---|---|---|---|---|---|---|---|
| An empirical study on the effectiveness of static C code analyzers for vulnerability detection | Lipp, Banescu, Pretschner; ISSTA 2022 | https://dl.acm.org/doi/pdf/10.1145/3533767.3534380 (DOI 10.1145/3533767.3534380) | snowball-back | 2307.04080 ref [16] | INCLUDE | C code, named analyzers incl. Flawfinder, CWE-class results (closest prior work) | PENDING | Snippets only: 32-66% of 117 CWE-664 and 24-59% of 29 CWE-703 vulns missed |
| Test-driving static analysis tools in search of C code vulnerabilities | Chatzieleftheriou & Katsaros; COMPSACW 2011, pp. 96-103 | DOI to verify | snowball-back | 2307.04080 ref [60] | INCLUDE | C code vulnerabilities, static tools compared | PENDING | Title only |
| On the use of open-source C/C++ static analysis tools in large projects | Pereira & Vieira; EDCC 2020, pp. 97-102 | DOI to verify | snowball-back | 2307.04080 ref [30] | INCLUDE | Open-source C/C++ static analyzers (Flawfinder among tools cited by seed) | PENDING | Title only |
| VulDeePecker: A deep learning-based system for vulnerability detection | Li et al.; NDSS 2018 | arXiv:1801.01681 | snowball-back | 2307.04080 ref [50] | UNSURE | Compares with rule-based tools; no CWE-group analysis expected | PENDING | Title only |
| DeepWukong: Statically detecting software vulnerabilities using deep graph neural network | Cheng et al.; ACM TOSEM 2021 | Venue only (DOI to verify) | snowball-back | 2307.04080 ref [3] | UNSURE | Cited by seed next to Flawfinder; baseline use likely | PENDING | Title only |
| VulDetectBench: Evaluating the Deep Capability of Vulnerability Detection with LLMs | Liu et al.; 2024 | https://arxiv.org/html/2406.07595v4 | supplementary-search | - | EXCLUDE | LLM benchmark; Flawfinder only on one OpenSSL CWE-476 case | EXCLUDED | Snippet |
| Evaluation of Static Analysis Tools for Finding Vulnerabilities in Java and C/C++ Source Code | 2018 | https://arxiv.org/pdf/1805.09040 | supplementary-search | - | UNSURE | Reports Flawfinder found/missed by CWE; dataset (synthetic?) not confirmed | PENDING | Snippet |
| Uncovering EDK2 Firmware Flaws: Insights from Code Audit Tools | 2024 | https://arxiv.org/pdf/2409.14416 | supplementary-search | - | EXCLUDE | Flawfinder hit counts only; no ground truth | EXCLUDED | Snippet |

Các dòng `supplementary-search` không phải snowball và không tính vào số SS/KK.

## 3. Dùng công cụ AI / web search

- Web search (công cụ AI) chỉ dùng để tìm bài bổ sung và đọc đoạn trích; kết quả không thay thế export từ arXiv. Mọi bài lấy qua công cụ đều ghi ở bảng trên kèm URL/DOI mở được.
- Số lượt tìm và ngày chạy của web search: chưa ghi chi tiết (bổ sung trước khi nộp).
