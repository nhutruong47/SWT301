# PRISMA của nhóm

Số liệu lấy từ các file `03_final_included` của từng nguồn, chỉ tính bài có quyết định vòng 2 là `INCLUDE`. Bài `UNSURE`, `EXCLUDE`, chưa quyết định hoặc chưa truy xuất được toàn văn không tính.

## Luồng

```
[IEEE Xplore n1 = 13] [ACM DL n2 = 58] [OpenAlex n3 = 13] [Scholar n4 = 54] [Included từ snowballing n5 = 46]
                              ↓  cộng lại (N = n1 + ... + n5 = 184)
[Bỏ trùng giữa các nguồn (N = 156)]        ← bỏ 28 dòng trùng (theo DOI, nếu thiếu thì theo tiêu đề)
                              ↓
[Final included của nhóm (N = 156)]
                              ↓
[Đưa vào evidence-table-merged.md (N = 29)] ← bài đủ dữ liệu trích xuất và đạt điểm lọc
```

## Chi tiết từng nguồn

| Nguồn | Ký hiệu | Final phễu chính | Snowballing |
|---|---|---|---|
| IEEE Xplore | n1 | 13 | 4 (forward) |
| ACM DL | n2 | 58 | 29 (19 forward, 10 backward) |
| OpenAlex / Scopus | n3 | 13 | 3 (2 backward, 1 forward) |
| Scholar (Semantic Scholar 48 + Google Scholar 6) | n4 | 54 | 10 (8 Semantic Scholar, 2 Google Scholar) |
| **Tổng** | | **138** | **46 (n5)** |

138 + 46 = 184 dòng thô. Trong 184 dòng có 22 bài xuất hiện ở 2 nguồn và 3 bài ở 3 nguồn, nên còn 156 bài duy nhất.

Nguồn arXiv (148 bài ở vòng title/abstract) chưa đưa vào số trên vì 146 bài chưa đọc toàn văn và chưa có quyết định cuối; chỉ 2 bài đã được đọc và đưa vào.

## Hạn chế của review này

- Độ phủ nguồn: theo các file đã nộp, nhóm tìm ở IEEE Xplore, ACM DL, OpenAlex, Semantic Scholar và Google Scholar, còn Scopus, Web of Science, SpringerLink, ScienceDirect chưa thấy trong số liệu nên có thể bỏ sót bài liên quan.
- Ngôn ngữ: chỉ xét bài tiếng Anh.
- Thiên lệch công bố: chỉ gồm bài đã công bố, thiếu preprint, luận văn và báo cáo kỹ thuật nên có thể bỏ sót kết quả âm hoặc chưa đăng, vì kết quả dương dễ được đăng hơn.
- Bài không có full-text (EC-A): ít nhất 23 bài không truy xuất được toàn văn và 146 bài arXiv chưa đọc toàn văn; con số tổng của nhóm cần các thành viên xác nhận.
- Tỷ lệ đồng thuận khi lọc ở bước 10: chưa có dữ liệu, cần điền sau khi nhóm đối chiếu.
