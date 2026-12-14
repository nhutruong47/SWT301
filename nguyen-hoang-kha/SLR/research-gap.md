# Research gap cá nhân

Nguyễn Hoàng Kha · SWT301 · SP27-W3-07 · 14/12/2026

## Câu hỏi nghiên cứu

Trên 100 phiên bản hàm C/C++ từ 50 cặp trước và sau sửa trong Big-Vul, Flawfinder có đạt Accuracy cao hơn Cppcheck khi cả hai chạy với cấu hình mặc định và một hàm được dự đoán có lỗ hổng nếu có ít nhất một cảnh báo trong phạm vi đã định? Bản trước sửa dùng nhãn `vul=1` của Big-Vul. Nhãn âm của bản sau sửa được suy ra cho lỗ hổng mục tiêu của cặp. [Mô tả trường dữ liệu Big-Vul](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset#1--data-description)

## Khoảng trống nghiên cứu

Trong 82 bài đã qua sàng lọc toàn văn, chưa tìm thấy nghiên cứu đáp ứng đồng thời ba điều kiện của câu hỏi này. Hai công cụ phải phân tích cùng các cặp hàm Big-Vul trước và sau sửa, dự đoán ở cấp hàm theo cùng quy tắc cảnh báo, rồi được đối chiếu bằng Accuracy trên nhãn nhị phân của từng phiên bản. Hai bài gần nhất là `SB-0129`, khớp dữ liệu và cặp công cụ, và `ACM-000369`, khớp cặp công cụ và có chỉ số phân loại ở cấp tệp. [Evidence Table của 82 bài](evidence-table.csv)

| Bài | Bằng chứng | Phần câu hỏi còn mở |
| --- | --- | --- |
| `SB-0129` · Zhang và cộng sự (2023) | Thử cả hai công cụ mặc định trên dữ liệu xây dựng từ Big-Vul. Table II báo F1 định vị dòng là 3,6% với Cppcheck và 2,2% với Flawfinder. [DOI](https://doi.org/10.1109/ASE56229.2023.00045) | Accuracy phân loại nhị phân ở cấp hàm trên các cặp trước và sau sửa. |
| `ACM-000369` · Croft và cộng sự (2021) | Gộp cảnh báo thành dự đoán nhị phân ở cấp **tệp**. Trong Table 2, trên OpenSSL, Recall của Flawfinder và Cppcheck lần lượt là 0,732 và 0,703, còn Precision lần lượt là 0,455 và 0,735. [Bài báo, Table 2](https://rolandcroft.github.io/assets/publications/ESEM_21.pdf#page=6) | Độ chính xác trên cùng các phiên bản **hàm** Big-Vul, với cấu hình mặc định của mỗi công cụ. |
| `ACM-000014` · Lipp và cộng sự (2022) | Figures 5–6 tổng hợp tỷ lệ lỗ hổng phát hiện và tỷ lệ hàm bị cảnh báo trên Magma và các chương trình C được chọn. Phép đo phát hiện có xét loại lỗ hổng. [DOI](https://doi.org/10.1145/3533767.3534380) | Đối chiếu dự đoán của từng công cụ với nhãn của cả hai phiên bản hàm Big-Vul. |
| `ACM-000043` · Steenhoek và cộng sự (2024) | Table 3a báo F1 phân loại hàm của DeepDFA trên Big-Vul là 68,26%. Bảng này so sánh các mô hình học máy. [DOI](https://doi.org/10.1145/3597503.3623345) | Kết quả cho cặp Flawfinder và Cppcheck theo quy tắc cảnh báo đã chọn. |

## Phép đo để trả lời câu hỏi

- Dùng cùng 50 cặp cho hai công cụ. Ghi phiên bản, cấu hình, phạm vi cảnh báo được tính và cách xử lý lỗi phân tích. Ghi lỗi phân tích riêng để phân biệt với lượt chạy thành công mà không có cảnh báo.
- Dùng Accuracy làm chỉ số chính và báo thêm Precision, Recall, F1 cùng TP, TN, FP và FN cho từng công cụ. Ghi cả số cặp mà công cụ phân loại đúng hai phiên bản để thấy khả năng phân biệt trước và sau sửa.
- Lưu mã cặp và kiểm tra mẫu trùng. Với nhãn âm suy ra, ghi rõ giả định là bản vá xử lý lỗ hổng mục tiêu trong cặp. Các vấn đề về tính duy nhất và độ tin cậy của nhãn đã được ghi nhận trong nghiên cứu chất lượng dữ liệu phần mềm. [Croft và cộng sự (2023)](https://rolandcroft.github.io/assets/publications/ICSE_23.pdf)

Kết luận trên áp dụng cho tập tài liệu cá nhân đã rà đến 14/12. Bảng trích xuất ghi 147 kết quả định lượng từ 70 bài. Còn 84 hồ sơ đang mở và Evidence Table đang chờ kiểm chéo độc lập. [Bảng kết quả định lượng](numeric-results.csv)
