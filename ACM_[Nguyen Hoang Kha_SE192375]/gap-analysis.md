# Phân tích khoảng trống nghiên cứu

Nguyễn Hoàng Kha · SE192375 · SWT301 · SP27-W3-07 · 14/12/2026

## Câu hỏi nghiên cứu

Trên 100 phiên bản hàm C/C++ từ 50 cặp trước và sau sửa trong Big-Vul, Flawfinder có đạt Accuracy cao hơn Cppcheck khi cả hai chạy với cấu hình mặc định và một hàm được dự đoán có lỗ hổng nếu có ít nhất một cảnh báo trong phạm vi đã định? Bản trước sửa dùng nhãn `vul=1` của Big-Vul. Nhãn âm của bản sau sửa được suy ra cho lỗ hổng mục tiêu của cặp. [Mô tả trường dữ liệu Big-Vul](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset#1--data-description)

## Khoảng trống nghiên cứu

Khoảng trống là phép đánh giá ghép cặp trên Big-Vul để đo khả năng phân biệt bản trước và sau sửa. Trong 87 bài đạt sàng lọc và các nguồn đối chiếu dưới đây, chưa xác minh được nghiên cứu báo cáo Accuracy ở cấp hàm cho cả Flawfinder và Cppcheck trên cùng tập cặp cố định, với cấu hình mặc định, quy tắc cảnh báo thống nhất và nhãn âm suy ra cho bản sau sửa. [Evidence Table của 87 bài](evidence-table.md)

| Bài | Bằng chứng | Phần câu hỏi còn mở |
| --- | --- | --- |
| `SB-0129` · Zhang và cộng sự (2023) | Thử cả hai công cụ mặc định trên dữ liệu xây dựng từ Big-Vul. Table II báo F1 định vị dòng là 3,6% với Cppcheck và 2,2% với Flawfinder. [Bài báo, Table II](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7) | Accuracy phân loại nhị phân ở cấp hàm trên các cặp trước và sau sửa. |
| `ACM-000369` · Croft và cộng sự (2021) | Gộp cảnh báo thành dự đoán nhị phân ở cấp **tệp**. Trong Table 2, trên OpenSSL, Recall của Flawfinder và Cppcheck lần lượt là 0,732 và 0,703, còn Precision lần lượt là 0,455 và 0,735. [Bài báo, Table 2](https://rolandcroft.github.io/assets/publications/ESEM_21.pdf#page=6) | Độ chính xác trên cùng các phiên bản **hàm** Big-Vul, với cấu hình mặc định của mỗi công cụ. |
| `SB-0202` · Fu và Tantithamthavorn (2022) | LineVul báo Precision, Recall và F1 ở cấp hàm trong Table 1. Cppcheck là đối chứng trong thí nghiệm định vị dòng ở Figures 4–5. [Bài báo, Figures 4–5](https://michaelfu1998-create.github.io/papers/linevul.pdf#page=8) | Accuracy cấp hàm của hai công cụ theo cùng quy tắc cảnh báo. |
| `ACM-000014` · Lipp và cộng sự (2022) | Figures 5–6 tổng hợp tỷ lệ lỗ hổng phát hiện và tỷ lệ hàm bị cảnh báo trên Magma và các chương trình C được chọn. Phép đo phát hiện có xét loại lỗ hổng. [DOI](https://doi.org/10.1145/3533767.3534380) | Đối chiếu dự đoán của từng công cụ với nhãn của cả hai phiên bản hàm Big-Vul. |
| `ACM-000043` · Steenhoek và cộng sự (2024) | Table 3a báo F1 phân loại hàm của DeepDFA trên Big-Vul là 68,26%. Bảng này so sánh các mô hình học máy. [DOI](https://doi.org/10.1145/3597503.3623345) | Kết quả cho cặp Flawfinder và Cppcheck theo quy tắc cảnh báo đã chọn. |
| `SB-0209` · Li và cộng sự (2026) | Table 2 của bản tác giả báo F1 định vị dòng của LOVA là 19,5% trên Big-Vul và 15,5% trên CVEFixes-C. Bảng đối chiếu các cấu hình LLM. [Bản tác giả, Table 2](https://arxiv.org/html/2410.15288v2#S5.T2) | Accuracy phân loại ở cấp hàm của hai công cụ mục tiêu. |

## Nguồn đối chiếu ngoài tập 87 bài

- **Bian và cộng sự (2026), bản arXiv v4.** Table 6 báo Accuracy trên Big-Vul là 92,42% cho Cppcheck và 90,10% cho Flawfinder. Phụ lục A mô tả ba nhóm kiểm tra được bật thêm cho Cppcheck. Bảng báo kết quả tổng hợp, còn câu hỏi của đề tài cần kết quả trên các cặp trước và sau sửa với cùng quy tắc cảnh báo. [Bài báo, Phụ lục A và Table 6](https://arxiv.org/html/2601.02438v4)
- **Cai và cộng sự (2025), bản Research Square v1.** Table 3 báo Precision, Recall và F1 cho cả Cppcheck và Flawfinder khi phân loại hàm trên Big-Vul. Bài mô tả thêm việc dùng các phiên bản đã vá để đánh giá khả năng giải thích của SAVED. [Bài báo, Table 3](https://assets-eu.researchsquare.com/files/rs-6887893/v1_covered_9a747e20-46d2-45dd-bc3d-23f8a0b2d478.pdf#page=17)

## Phép đo để trả lời câu hỏi

- Dùng cùng 50 cặp cho hai công cụ. Ghi phiên bản, cấu hình, phạm vi cảnh báo được tính và cách xử lý lỗi phân tích. Ghi lỗi phân tích riêng để phân biệt với lượt chạy thành công mà không có cảnh báo.
- Dùng Accuracy làm chỉ số chính và báo thêm Precision, Recall, F1 cùng TP, TN, FP và FN cho từng công cụ. Ghi cả số cặp mà công cụ phân loại đúng hai phiên bản để thấy khả năng phân biệt trước và sau sửa.
- Lưu mã cặp và kiểm tra mẫu trùng. Với nhãn âm suy ra, ghi rõ giả định là bản vá xử lý lỗ hổng mục tiêu trong cặp. Các vấn đề về tính duy nhất và độ tin cậy của nhãn đã được ghi nhận trong nghiên cứu chất lượng dữ liệu phần mềm. [Croft và cộng sự (2023)](https://rolandcroft.github.io/assets/publications/ICSE_23.pdf)

Tập tài liệu cá nhân đến 14/12 có 87 bài. Bảng trích xuất ghi 165 kết quả định lượng từ 75 bài. Còn 77 hồ sơ đang mở và Evidence Table đang chờ kiểm chéo độc lập. [Bảng kết quả định lượng](numeric-results.csv) · [Nhật ký rà hồ sơ](search-data/screening-followup-79.csv)
