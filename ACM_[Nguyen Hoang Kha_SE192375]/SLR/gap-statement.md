# Phát biểu khoảng trống nghiên cứu

Nguyễn Hoàng Kha · SE192375 · SP27-W3-07

Trong 87 bài đạt sàng lọc và các nguồn đối chiếu, chưa xác minh được nghiên cứu báo cáo Accuracy cấp hàm cho cả Flawfinder và Cppcheck trên cùng các cặp C/C++ trước và sau sửa từ Big-Vul, với cấu hình mặc định và quy tắc cảnh báo thống nhất. [Phân tích khoảng trống](gap-analysis.md)

Đề tài đặt câu hỏi Flawfinder có đạt Accuracy cao hơn Cppcheck trên 100 phiên bản hàm thuộc 50 cặp Big-Vul hay không. Mỗi công cụ dự đoán hàm có lỗ hổng nếu phát ít nhất một cảnh báo trong phạm vi đã định. Bản trước sửa dùng nhãn `vul=1`. Nhãn âm của bản sau sửa được suy ra cho lỗ hổng mục tiêu của cặp. [Evidence Table](evidence-table.md)
