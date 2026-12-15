# Tiêu chí chọn và loại bài (IC/EC)

Áp dụng cho đề tài SP27-W3-07. Mỗi hồ sơ được giữ mã `record_id` qua các vòng. [Search Log](search-log.md) · [Hồ sơ sau sàng lọc](03_final_included.csv)

| Mã | Cách áp dụng |
| --- | --- |
| EC-D | Bỏ bản ghi trùng theo DOI hoặc tiêu đề, tác giả và năm đã chuẩn hóa. Ghi lại mã bản được giữ. Một bản tạp chí thay bản hội nghị khi đã xác minh cùng nghiên cứu. |
| IC-Y | Năm công bố từ 2020 trở đi, theo năm công bố của bài. |
| IC-L | Bài trình bày bằng tiếng Anh. |
| IC-T | Bài đã công bố ở hội nghị hoặc tạp chí. Bản tác giả có thể dùng để đọc khi xác minh được bài công bố tương ứng. |
| EC-O | Loại nghiên cứu chỉ làm nhiệm vụ ngoài phạm vi phát hiện lỗ hổng trong mã nguồn. |
| IC-P | Có liên quan đến phát hiện lỗ hổng bảo mật trong mã nguồn C/C++. |
| IC-I | Có sử dụng hoặc đánh giá phân tích tĩnh, SAST, Flawfinder, Cppcheck hoặc công cụ phân tích tĩnh liên quan. |
| IC-E | Có kết quả thực nghiệm dạng số trong bảng hoặc hình ở toàn văn. |
| EC-S | Loại bài dưới 4 trang theo phiên bản đã xác minh. |
| EC-N | Loại bài thiếu thực nghiệm sau khi đọc thiết kế và kết quả. |
| EC-A | Áp dụng khi hết mốc chờ và đã thử đủ các cách tìm toàn văn theo hướng dẫn của cô. Hồ sơ còn thiếu căn cứ được để ở trạng thái chờ tương ứng. |

V1 xét tiêu đề và tóm tắt theo thứ tự IC-Y, IC-L, IC-T, EC-O, IC-P, IC-I. V2 kiểm tra lại các tiêu chí này trên toàn văn rồi xét kết quả thực nghiệm và các điều kiện loại ở V2. Ghi một mã loại chính cho mỗi bài EXCLUDE. Dùng Unsure khi bằng chứng chưa đủ hoặc mâu thuẫn.

Với bài INCLUDE, `near_rq` ghi các thành phần P (Big-Vul), I (Flawfinder), C (Cppcheck) và O (kết quả phân loại liên quan) mà bài thực sự khảo sát. Chỉ rõ đơn vị đo và thí nghiệm tương ứng khi một bài có nhiều phần đánh giá. [Evidence Table](evidence-table.csv)
