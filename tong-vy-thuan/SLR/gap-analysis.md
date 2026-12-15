# Phân tích khoảng trống nghiên cứu

**Câu hỏi nghiên cứu.** So sánh Classification Accuracy của Flawfinder và Cppcheck trên cùng 100 trường hợp hàm C/C++ từ Big-Vul. Mẫu gồm 50 cặp trước và sau sửa. Hàm trước sửa dùng nhãn `vul=1` của Big-Vul. Hàm sau sửa dùng `analysis_label=0` với `label_origin=derived_post_fix`. Nhãn 0 được suy ra từ trạng thái sau vá. Accuracy đo mức khớp với bộ nhãn dùng trong thí nghiệm.

| Bài gần với RQ | Bằng chứng đã báo cáo | Phần RQ còn cần đo |
| --- | --- | --- |
| R0204 · I C O | Hai công cụ được so sánh trên OpenSSL, Wireshark, Linux và Juliet. Bảng 2, trang PDF 6, báo precision, recall và MCC ở cấp tệp. [DOI](https://doi.org/10.1145/3475716.3475781) | Accuracy cấp hàm trên các cặp Big-Vul. |
| R0500 · P I C | Bảng II, trang PDF 7, so sánh Flawfinder và Cppcheck trên tập Big-Vul ở cấp dòng, báo precision và recall. [DOI](https://doi.org/10.1109/ase56229.2023.00045) | Accuracy cấp hàm trên mẫu dương và âm trước/sau sửa. |
| R0005 · I C | Hai công cụ được đánh giá cùng bốn SAST khác trên 192 CVE trong 27 chương trình C. Hình 5, trang PDF 8, trình bày tỷ lệ phát hiện lỗ hổng. [DOI](https://doi.org/10.1145/3533767.3534380) | Accuracy nhị phân với các trường hợp dương và âm đã gắn nhãn ở cấp hàm Big-Vul. |
| R0208 · I C | Bảng 2, trang PDF 6, ghi Flawfinder phát hiện 52/118 và Cppcheck phát hiện 59/118 ca Juliet C/C++ có lỗ hổng. [DOI](https://doi.org/10.1016/j.procs.2020.04.217) | Đánh giá cả trường hợp trước và sau sửa trên Big-Vul, cùng một mẫu cho cả hai công cụ. |
| R0016 · P O | Bảng 3, trang PDF 5, báo Accuracy trên Big-Vul cho CodeBERT và biến thể Tri-Color Guard. [DOI](https://doi.org/10.1145/3819765.3819778) | So sánh trực tiếp Flawfinder và Cppcheck trên cùng tập trường hợp. |
| R0478 · P O | Bảng II, trang PDF 11, báo precision, recall và F1 của DeepVulMatch ở cấp hàm trên Big-Vul. [DOI](https://doi.org/10.1109/tr.2025.3605871) | Classification Accuracy của cặp Flawfinder và Cppcheck trên cùng mẫu trước/sau sửa. |

Trong 56 bài INCLUDE được trích xuất, chưa tìm thấy nghiên cứu đồng thời dùng đúng cặp công cụ, tập hàm Big-Vul trước và sau sửa, đơn vị phân loại cấp hàm và Classification Accuracy như RQ. Phần thực nghiệm của đề tài sẽ kiểm tra cả hai công cụ trên cùng 100 trường hợp với một quy tắc ánh xạ cảnh báo sang nhãn dự đoán.

Phạm vi nhận định là tập 56 bài INCLUDE. Lượt tìm kiếm từ khóa có trạng thái PARTIAL do HTTP 429 và đã bỏ qua 193 lượt kết quả thiếu metadata ở bước thu thập. Đã loại khỏi tập tổng hợp 23 hồ sơ vì không truy xuất được toàn văn. Còn 3 hồ sơ Unsure đã đọc và mẫu kiểm chéo đang chờ người đánh giá thứ hai. [Search Log](search-log.md)

[Phát biểu khoảng trống](gap-statement.md) · [Evidence Table](evidence-table.md) · [PRISMA](prisma-flow.md)
