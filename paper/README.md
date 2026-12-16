# Khung bài báo RBL-5

Đây là bản khung LaTeX theo nghiên cứu Flawfinder đã đề xuất. Chưa có dữ liệu chính, kết quả, thảo luận theo kết quả hoặc paper cuối. Các mục 00–07 ghi rõ phần thiết kế và nội dung còn phải điền.

main.tex dùng article để có khung có thể biên dịch. Chưa nhận template hội nghị/tạp chí chính thức nên chưa khẳng định định dạng nộp đạt chuẩn. Khi có template, chuyển nội dung sang đúng lớp/style của nơi nộp.

~~~powershell
tectonic main.tex --outdir output
~~~

Chạy lệnh trong thư mục paper/. Output xem trước là main.pdf. Khi nội dung, nguồn, hình 300 DPI và quy trình kiểm chất lượng đã hoàn tất mới xuất và đặt tên output/paper_final.pdf. Không đổi tên bản khung thành paper_final.pdf để biểu thị một bài đã hoàn thành.

Tài liệu nền lấy từ proposal và artifact đã rà, thêm tham khảo khi thực sự dùng trong bài. Không điền p-value, tỷ lệ hoặc kết luận từ dữ liệu giả. Xem [ai_check_log.md](quality/ai_check_log.md) để ghi mức hỗ trợ và kết quả kiểm thực tế.
