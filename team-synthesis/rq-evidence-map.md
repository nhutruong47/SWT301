# Bản đồ bằng chứng của nhóm cho RQ hiện tại

Ngày 15/12/2026. Bảng chấm lại 29 paper theo cùng bốn yếu tố. Chỉ đếm Có, dấu một phần giữ để người đọc kiểm tra sự gần gũi. Các chữ PICO cũ trong bảng trích xuất phản ánh những RQ khác nhau giữa các lượt làm.

P là hàm C/C++ nguồn Big-Vul. I là có chạy Flawfinder. C là phân bố CWE của toàn bộ cùng mẫu làm mốc. O là phân bố CWE của tập hàm có lượt chạy hợp lệ và 0 cảnh báo. Một mẫu khác 100 hàm vẫn có thể khớp P. Dòng R030 chỉ tính Big-Vul ở thí nghiệm Bảng IX, đồng thời I bằng Không trong chính thí nghiệm đó.

| Paper | P | I | C | O | Số Có | Căn cứ kết quả và giới hạn |
|---|---|---|---|---|---:|---|
| E01; R0005 | Không | Có | Không | Không | 1/4 | Tỷ lệ lỗ hổng phát hiện và tỷ lệ hàm bị cảnh báo theo bốn kịch bản ghép cảnh báo với vị trí/CWE.. §6, tr. 9: kết quả có thể không khái quát sang chương trình và analyzer ngoài benchmark. |
| E07; R0182 | Không | Có | Không | Không | 1/4 | Số và tỷ lệ commit có cảnh báo ở **tất cả** (S8) hoặc **ít nhất một** (S6) hàm có lỗ hổng, theo nhóm CWE.. §6, tr. 11: dùng rule mặc định và ánh xạ cảnh báo sang trụ CWE thủ công; lựa chọn rule và sai lệch người đánh giá có thể ảnh hưởng kết quả. |
| E05; R030 | Có | Không | Không | Không | 1/4 | Accuracy, Precision, Recall, F1 (mục II-B); accuracy theo CWE (Fig. 4).. Mục V: lựa chọn dataset/LLM hạn chế khả năng khái quát; LLM không tất định, một lần chạy mỗi benchmark; script có thể có lỗi. |
| E10; R0096 | Không | Không | Không | Không | 0/4 | Precision, recall, F1 và các chỉ số đánh giá theo cặp.. Tr. 28: một số heuristic được tối ưu cho Java; kết quả PrimeVul không chứng minh hỗ trợ đầy đủ các đặc trưng riêng của mọi ngôn ngữ. |
| R0294; R315 | Không | Không | Không | Không | 0/4 | TP, TN, FP, FN, Precision, Recall, F1 (Table I).. VI-F: phụ thuộc năng lực LLM; giới hạn checker taint-style, memory safety/DoS trong Linux kernel; chưa khái quát sang loại bug khác. |
| R0204 | Không | Có | Không | Không | 1/4 | Tỷ lệ tệp có cảnh báo, recall, precision, MCC. Chỉ xét ba dự án và các ca SARD cho C/C++. Mô hình khó suy rộng tới nhóm CWE chưa thấy (tr. 8, 10). |
| R269 | Có | Không | Không | Không | 1/4 | Precision, Recall, F1, Accuracy; thời gian train/inference, MACs (5.2).. Mục 6: nhiễu nhãn và thiên lệch chọn mẫu Big-Vul; nhiễu ngẫu nhiên khi train/chọn dataset; phạm vi C/C++. |
| E08; R0079 | Không | Không | Không | Không | 0/4 | Recall, precision, số cảnh báo, SFDR (tỷ lệ phát hiện sai dựa trên mẫu). Mỗi cấu hình LLM chỉ chạy một lần và kết quả có thể thay đổi. Cảnh báo đúng ngoài nhãn đã biết có thể bị tính là FP (tr. 18). |
| R0500 | Có | Có | Không | Không | 2/4 | Precision, recall, F1 ở cấp dòng; thêm chỉ số mô tả trong nhánh sinh mô tả. Chất lượng hàm và nhãn vị trí/mô tả có thể ảnh hưởng phép đánh giá (tr. 10). |
| R0015 · có thêm ở nguồn chưa trích xuất | Không | Có | Không | Không | 1/4 | F1, precision, recall của phân loại hàm. Bộ dữ liệu chỉ gồm 5 dự án C/C++ nguồn mở, số lỗ hổng ở từng nhóm còn ít. Thuộc tính thu thập cho mỗi lỗ hổng giới hạn ở chỉ số mã và cảnh báo SAST (PDF tr. 10, phần hạn chế). |
| E14 | Không | Có | Không | Không | 1/4 | Số cảnh báo còn, đổi hoặc biến mất; tỷ lệ cảnh báo còn và odds ratio theo nhóm của tác giả.. §3.8, tr. 29: diễn biến cảnh báo là chỉ dấu suy luận TP/FP, không chứng minh trạng thái thật hoặc việc lập trình viên đã dùng công cụ. |
| R0076 | Không | Có | Không | Không | 1/4 | Accuracy, precision, recall, F1. Dữ liệu có thể chứa mục sai, mất cân bằng theo dự án và chỉ bao phủ C/C++ (tr. 9). |
| R0150 | Không | Có | Không | Không | 1/4 | TPR/recall, FPR, ROC-AUC của dự đoán hàm. Dừng sớm có thể bỏ sót lỗi khi việc tìm kiếm bị trì trệ quá lâu tại cùng vùng mã (tr. 9–10). |
| R0478 | Có | Không | Không | Không | 1/4 | Precision, recall, F1 ở cấp hàm và dòng. Nhãn nhiễu và lựa chọn số centroid có thể ảnh hưởng kết quả (tr. 13). |
| E11 | Không | Có | Không | Không | 1/4 | Số phân loại theo CWE và nhị phân; F1, precision, recall và tỷ lệ cảnh báo sai theo ma trận nhầm lẫn.. N/A — chưa xác minh đoạn tác giả nêu hạn chế cho phép so TinyOS. |
| E16 | Không | Có | Không | Không | 1/4 | Số lỗi bộ đệm đã biết mà mỗi công cụ phát hiện.. §4.6, tr. 17: ít công cụ thương mại được kiểm; giới hạn giấy phép ngăn phân tích toàn bộ corpus bằng CodeSonar. |
| E19 | Không | Có | Không | Không | 1/4 | Số công cụ phát hiện theo loại lỗ hổng; mức trùng với danh sách do chuyên gia xác định.. §6.1, tr. 22: chỉ nghiên cứu một triển khai tham chiếu, chưa thử trên nhiều hệ thống hàng hải thương mại. |
| R0208 | Không | Có | Không | Không | 1/4 | Số và tỷ lệ phát hiện, số dương tính giả, phạm vi CWE. Tác giả ghi nhận các loại lỗi mà cả nhóm công cụ được chọn đều bỏ sót; việc thu hẹp khoảng trống đó được để lại cho nghiên cứu tiếp theo (PDF tr. 7). |
| R0270 | Không | Một phần | Không | Không | 0/4 | Số CWE được bao phủ, số Top CWE được bao phủ, mức bao phủ riêng từng công cụ. Cách gán nhãn ngôn ngữ chỉ gán được khoảng một nửa CVE, có thể tạo thiên lệch độ bao phủ (tr. 10). |
| R0301 | Không | Có | Không | Không | 1/4 | Precision và recall của phân loại ở cấp tệp. Một số nhóm lỗ hổng có rất ít mẫu; tệp lỗi và tệp lành có nhiều chỉ số trùng nhau (tr. 5–6). |
| E02 | Không | Không | Không | Không | 0/4 | Precision, recall, F1 và accuracy cho phân loại có/không lỗ hổng.. Tr. 8: phép đánh giá GLICE tập trung vào lỗi bộ đệm, chủ yếu ở mẫu tổng hợp SARD; mẫu thực tế có thể khó hơn. |
| E03 | Không | Không | Không | Không | 0/4 | Micro, macro và weighted F1 ở phân loại đa lớp; F1 nhị phân ở phép so riêng.. Tr. 17: tập chủ yếu là mẫu tổng hợp SARD, độ sâu tối đa 4; tăng độ sâu làm tăng chi phí tính toán. |
| E04 | Không | Có | Không | Không | 1/4 | TPR, FPR và accuracy, tính theo từng loại lỗ hổng.. §4.3, tr. 19–20: tác giả nhận xét Checkmarx và FlawFinder bao phủ nhiều loại lỗ hổng hơn CVDF ở thời điểm đánh giá. |
| R0016 | Có | Không | Không | Không | 1/4 | Accuracy, precision, recall, F1, số hàm quét trên mỗi commit. N/A |
| R0059 | Không | Không | Không | Không | 0/4 | Precision, recall, F1 của phân loại nhị phân và nhiều lớp. Số mẫu chênh lệch giữa lớp CWE có thể ảnh hưởng kết quả phân loại từng lớp (tr. 12). |
| R0222 | Không | Không | Không | Không | 0/4 | Accuracy, recall, F1. Mẫu SARD chủ yếu là tổng hợp, khác lỗi trong dự án công nghiệp thực (tr. 10). |
| R0323 | Không | Có | Không | Không | 1/4 | Số cảnh báo theo công cụ và hệ điều hành. N/A |
| R0492 | Một phần | Không | Không | Không | 0/4 | Precision, recall, F1 theo nhãn, số mẫu bị Semgrep cảnh báo. Khả năng suy rộng của LLM phụ thuộc tập huấn luyện và mẫu lỗi xuất hiện trong dữ liệu (tr. 10). |
| R0506 | Có | Không | Không | Không | 1/4 | Precision, recall, F1, ROC-AUC và PR-AUC ở cấp câu lệnh. Tìm siêu tham số dùng lấy mẫu, chưa duyệt mọi tổ hợp. Dữ liệu gắn với dự án C/C++ (tr. 10). |

Trong 29 bài, có 6 bài khớp P và 15 bài khớp I. R0500 là bài trong bảng có đồng thời P và I. Mức khớp cao nhất xác minh ở bảng là 2/4. Dùng kết quả này cùng các ứng viên bổ sung trong `rq-validation.md`, đặc biệt PRI01 và ba bài năm 2026. Các ô Không ở C/O giới hạn theo nội dung đã đối chiếu, còn những ứng viên chỉ có abstract được giữ ở trạng thái chưa xác minh trong báo cáo.
