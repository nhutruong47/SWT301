# Gói nộp – nguồn arXiv (SWT302 RBL-1)

| File | Trạng thái |
|---|---|
| search-log.md | Có (truy vấn, snowball một lượt; thiếu ngày/lượt web search chi tiết) |
| 01_all_records.csv | Có (xuất nguyên trạng từ sheet, 424 dòng, cột theo form 14 cột của bạn) |
| 02_after_screening_v1.csv | Có (412 dòng, kèm cột near_rq, audit, full-text) |
| 03_final_included.csv | Có (149 dòng theo sheet; final thật = 2 dòng đã đọc full-text, xem cột Final Inclusion Status) |
| papers/ | Chưa có trong gói: tải bằng download_papers.py; hiện mới đọc đủ 2 PDF |
| prisma-flow.md | Có (bản tạm thời, xem mục "Việc chưa chốt") |
| evidence-table.md | Có (4 dòng: 2 final, 1 pending, 1 loại tạm thời) |
| crosscheck.md | KHUNG TRỐNG: cần người thứ hai |

## Phải làm trước khi nộp
1. Đọc full-text các bài còn lại trong 04_fulltext_queue (146 bài chưa đọc) hoặc ghi rõ phạm vi đọc trong báo cáo.
2. Chạy lại A04 trên trang arXiv (thiếu ~30 bản ghi) hoặc ghi giới hạn này.
3. Lấy citation của seed 2307.04080 trên Semantic Scholar/Google Scholar và làm lượt tiến (Cited by, năm ≥ 2023).
4. Nhờ một bạn kiểm chéo (crosscheck.md).
5. Cột và tên file CSV giữ theo form hiện có của bạn; nếu cô yêu cầu cột chuẩn (record_id, database, source…), đổi tên cột ở bước xuất.
