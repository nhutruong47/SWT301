# Phát biểu GAP cá nhân

Trong **16 bài INCLUDE đã rà**, chưa thấy nghiên cứu so sánh tỷ lệ của từng nhóm CWE giữa **tập hàm Big-Vul mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo** và **toàn bộ cùng một mẫu hàm**. E01 và E07 cho thấy có thể đối chiếu cảnh báo ở cấp hàm, nhưng khác dữ liệu hoặc đơn vị tính kết quả. Nhận định này chỉ áp dụng cho tập bài đã rà; không khẳng định chưa từng có nghiên cứu tương tự.

**Phần việc đề xuất:** Cố định 100 hàm C/C++ dễ bị tổn thương có nhãn CWE công bố và quy tắc nhóm CWE trước khi phân tích. Chạy Flawfinder với phiên bản và mức risk đã định; ghi lỗi chạy riêng, không tính là không cảnh báo. Với mỗi nhóm CWE, báo số đếm, tỷ lệ trong toàn mẫu và trong tập không cảnh báo, cùng chênh lệch theo điểm phần trăm. Nếu không có hàm nào thuộc tập không cảnh báo, tỷ lệ trong tập đó không xác định.

**Trạng thái:** chưa chạy thực nghiệm. Cảnh báo không chứng minh công cụ nhận diện đúng CWE. Xem [phân tích GAP](gap-analysis.md), [sơ đồ GAP](evidence-to-gap.drawio) và [PRISMA cá nhân tạm](prisma-flow.md).
