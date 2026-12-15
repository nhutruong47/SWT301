# Phát biểu khoảng trống nghiên cứu

Trong **56 bài INCLUDE** của SLR cá nhân, chưa xác minh được nghiên cứu báo cáo **độ chính xác phân loại ở cấp hàm** của Flawfinder và Cppcheck ở cấu hình mặc định trên cùng các cặp hàm C/C++ Big-Vul trước và sau vá, theo một quy tắc thống nhất để chuyển cảnh báo thành nhãn dự đoán. Các bài gần nhất cung cấp kết quả ở cấp dòng hoặc cấp tệp, dùng benchmark khác hoặc báo các chỉ số khác. [Phân tích từng bài](gap-analysis.md)

**Câu hỏi nghiên cứu.** Trên 50 cặp hàm C/C++ Big-Vul trước và sau vá, Accuracy cấp hàm của Flawfinder và Cppcheck chênh lệch bao nhiêu khi hai công cụ nhận cùng 100 phiên bản hàm và dùng cùng quy tắc gán cảnh báo?

**Thiết kế kiểm tra.** Dùng `vul=1` của Big-Vul cho 50 hàm trước vá và `analysis_label=0` với `label_origin=derived_post_fix` cho 50 hàm sau vá. Nhãn âm được suy ra cho lỗ hổng mục tiêu của cặp. Báo Accuracy và số TP, TN, FP, FN trên mẫu có kết quả phân tích hợp lệ.

Nhận định giới hạn trong tập bài đã rà. Lượt tìm kiếm từ khóa trên Semantic Scholar ở trạng thái PARTIAL. [Search Log](search-log.md) · [Evidence Table](evidence-table.md)
