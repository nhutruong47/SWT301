# Bốn khoảng trống nghiên cứu của nhóm SLR

Cập nhật ngày 15/12/2026 từ `main` tại `13e7d2c` và các nhánh thành viên. Bảng nhóm hợp nhất **184 dòng INCLUDE cá nhân thành 154 công trình**. Trong đó **135 công trình** dùng cho tổng hợp theo phạm vi chính 2020–2026, **9** được giữ làm tham khảo trước mốc năm, **8** đang xác minh và **2** được loại theo IC-P. Các ID `SLR-xxx` trỏ tới bảng Excel. [Evidence Table gộp](evidence-table-merged.xlsx) · [Rà soát hồ sơ thành viên](ra-soat-thanh-vien.md)

Nhóm chọn bốn gap theo ba tiêu chí. Khoảng trống phải bám đúng SAST trên hàm C/C++, có bài đối chiếu chỉ rõ phần còn thiếu, và kiểm tra được bằng mẫu cùng log mà nhóm có thể quản lý. Kết luận áp dụng cho tập tài liệu đã rà, gồm cả những nguồn đối chiếu gần nhất nêu dưới đây.

## G1. Accuracy cấp hàm trên 50 cặp Big-Vul trước và sau vá

**Khoảng trống đã chốt.** Chưa xác minh được kết quả Accuracy cho Flawfinder và Cppcheck khi cả hai chạy cấu hình mặc định trên cùng **50 cặp hàm C/C++ Big-Vul**, với một quy tắc gán cảnh báo cấp hàm đã xác định trước và nhãn sau vá gắn với lỗ hổng mục tiêu của cặp.

**Bằng chứng và giới hạn.** SLR-055 thử hai công cụ ở cấu hình mặc định trên dữ liệu tạo từ Big-Vul. Bảng II, PDF trang 7, báo F1 định vị dòng là **3,6%** với Cppcheck và **2,2%** với Flawfinder. SLR-034 so hai công cụ ở cấp tệp trên OpenSSL, Wireshark, Linux và Juliet, với precision, recall và MCC ở Bảng 2. SLR-115 có kết quả cấp hàm thuộc LineVul và thí nghiệm Cppcheck cấp dòng. [VulTeller, Bảng II](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7) · [Croft và cộng sự, Bảng 2](https://rolandcroft.github.io/assets/publications/ESEM_21.pdf#page=6) · [LineVul](https://doi.org/10.1145/3524842.3528452)

**Nguồn kiểm phản chứng.** Bian và cộng sự đã báo Accuracy BigVul ở Bảng 6, **92,42% Cppcheck** và **90,10% Flawfinder**. Phụ lục A ghi rõ Cppcheck bật thêm nhóm kiểm tra bằng `--enable=warning,performance,portability`, và Bảng 6 trình bày điểm tổng hợp theo benchmark. Bản SAVED v1 của Cai và cộng sự giữ **10.662 phiên bản trước vá và 10.662 phiên bản sau vá** trong BigVul. Bảng 3 đã đối chiếu cả hai công cụ ở cấp hàm bằng Precision, Recall và F1. Accuracy trong Bảng 4 đo mức trùng vị trí ở phần đánh giá giải thích. Vì vậy, khoảng trống của nhóm nằm ở việc công khai kết quả Accuracy cấp hàm và sai khác theo cặp dưới cùng quy tắc cảnh báo, cấu hình và mẫu đã chốt. [TaCCS-DFA, Phụ lục A](https://arxiv.org/html/2601.02438v4) · [SAVED v1, Bảng 2–4](https://assets-eu.researchsquare.com/files/rs-6887893/v1_covered_9a747e20-46d2-45dd-bc3d-23f8a0b2d478.pdf#page=17)

**Bài mới sát RQ.** SLR-140 của Hinrichs và cộng sự đã đặt Flawfinder và Cppcheck lên cùng BigVul C/C++ trong thí nghiệm chuẩn hóa định danh. Tóm tắt và kho tác giả ghi F1 xấp xỉ 0,1 cho hai SAST. Vì vậy, việc dùng hai công cụ trên BigVul đã có tiền lệ rõ. Hồ sơ SLR-140 chờ toàn văn để kiểm cấu hình, đơn vị chấm và việc báo Accuracy theo cặp. [TORE, thông tin công bố và tóm tắt](https://tore.tuhh.de/entities/publication/190027eb-ee13-4d39-927f-192d3854a968/) · [Gói kết quả của tác giả](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques)

**Vì sao chọn.** Đây là phép đo trực tiếp nhất cho RQ của Thuận và Kha. Hai công cụ nhận cùng đầu vào, nên mức chênh lệch trong mẫu dễ giải thích hơn. Có thể kiểm bằng một danh sách mã cặp cố định và đầu ra chuẩn hóa của cả hai tool.

**Đo để khép gap.** Báo Accuracy của từng tool, chênh lệch theo điểm phần trăm, TP/TN/FP/FN và số mẫu mà chỉ một tool phân loại đúng. Ghi phiên bản, cấu hình và số mẫu có kết quả hợp lệ của cả hai tool. Nếu báo khoảng bất định, lấy cặp hàm làm đơn vị bootstrap để giữ sự phụ thuộc giữa bản trước và sau vá.

## G2. CWE nào tập trung trong nhóm hàm Flawfinder không cảnh báo

**Khoảng trống đã chốt.** Chưa xác minh được phép đối chiếu phân bố CWE của **các hàm dương Flawfinder không cảnh báo** với phân bố CWE của **toàn bộ cùng tập hàm dương Big-Vul**. Giữ đúng điều kiện chạy thành công trước khi diễn giải một trường hợp như bỏ sót.

**Bằng chứng và giới hạn.** SLR-032 phân nhóm CWE trong Bảng 5 theo các commit gây lỗ hổng được cảnh báo tại ít nhất một hoặc tất cả hàm dễ bị tổn thương. Mẫu số là các commit theo nhóm CWE. SLR-038 đo độ bao phủ CWE dựa trên checker và danh sách CWE hàng đầu theo ngôn ngữ. SLR-127 báo kết quả theo CWE cho LLM và CodeQL trên các benchmark riêng. Các nghiên cứu này cung cấp căn cứ về sự khác biệt giữa nhóm CWE và chỉ rõ đơn vị cần thay đổi trong RQ này. [Charoenwet và cộng sự, Bảng 5](https://doi.org/10.1145/3650212.3680313) · [Li và cộng sự, Bảng 6](https://hanada31.github.io/pdf/ASE26-CWE.pdf#page=9) · [Understanding the Effectiveness of LLMs, Hình 4](https://doi.org/10.1109/icst62969.2025.10988968)

SLR-143 bổ sung kết quả Flawfinder trên các tệp Juliet và DataRaceBench trong bài toán race condition. Bảng III báo Accuracy 50% trên cả hai tập. Kết quả này dựa trên phân loại tệp và một họ lỗi. Phép so hai phân bố CWE trên cùng tập hàm dương Big-Vul vẫn cần dữ liệu cấp hàm và mẫu số riêng. [Yousaf và cộng sự, Bảng III, trang 74](https://www.researchgate.net/publication/356812563_Efficient_Identification_of_Race_Condition_Vulnerability_in_C_Code_by_Abstract_Interpretation_and_Value_Analysis)

**Vì sao chọn.** Cùng một Accuracy có thể đi kèm các kiểu bỏ sót khác nhau. Phân bố chỉ ra nhóm CWE tập trung trong phần công cụ bỏ sót, còn tỷ lệ bỏ sót theo từng CWE cho biết mức độ khó trên chính nhóm đó. Hồ sơ của Trương Thái Như, Trần Tiến Dũng và Lê Đức Dần cùng đặt câu hỏi này. Hồ sơ mới của Dần triển khai bốn thành phần PICO thành một phương án đo cho G2. [Research Gap của Dần](https://github.com/nhutruong47/SWT301/blob/0f199b0258d008f925649352c0a9b873b029e73c/le-duc-dan/SLR/research-gap.md)

**Đo để khép gap.** Trên các hàm dương chạy thành công, với mỗi nhóm `g`, báo `B_g/N+` là tỷ lệ nhóm trong toàn mẫu dương được đo, `FN_g/N_FN` là tỷ lệ trong tập Flawfinder không cảnh báo, và `FN_g/B_g` là tỷ lệ bỏ sót trong nhóm. Báo số hàm thiếu kết quả, số đếm và chênh lệch điểm phần trăm. Khi mẫu số bằng 0, ghi chưa ước lượng được. Chốt quy tắc cho hàm nhiều nhãn CWE và nhóm ít mẫu. Nếu dùng kiểm định Fisher như hồ sơ Dần đề xuất, lập bảng 2×2 theo *thuộc nhóm CWE / ngoài nhóm* và *có cảnh báo / không cảnh báo*. Áp dụng hiệu chỉnh Holm nếu kiểm nhiều nhóm. Nếu nhóm giữ RQ riêng với 100 hàm dương thì dùng đúng danh sách đó. Nếu dùng lại 50 cặp của G1 thì báo mẫu đề cử 50 hàm trước vá và mẫu số hợp lệ thực tế.

**Ngưỡng cảnh báo.** Dùng ngưỡng mặc định 1 cho phép đo chính khi kết quả được dùng cùng G1. Ngưỡng 0 nêu trong đề xuất của Dần là cấu hình riêng và có thể kiểm như một phép phân tích độ nhạy. Ghi ngưỡng và phiên bản vào log. [Hướng dẫn Flawfinder, mục chọn cảnh báo](https://dwheeler.com/flawfinder/flawfinder.pdf#page=5)

## G3. Độ tin cậy của nhãn âm suy ra từ bản sau vá

**Khoảng trống đã chốt.** Chưa xác minh được một nghiên cứu đã rà chính các cặp Big-Vul của nhóm để phân biệt nhãn âm đáng tin với các cặp trùng, sai vị trí hoặc chưa chắc đã xử lý lỗi đích, rồi đo tác động tới cách diễn giải cảnh báo sau vá của hai tool.

**Bằng chứng và giới hạn.** SLR-110 tìm thấy vấn đề về nhãn và trùng dữ liệu trong Big-Vul và các tập khác. Cách thẩm tra mà tác giả mô tả dựa vào quan hệ giữa hàm được gắn nhãn và lỗi được báo cáo. SLR-071 nghiên cứu các bản vá bảo mật có vấn đề trên một benchmark cặp commit riêng, với kết quả đa ngôn ngữ. Farhad và Dass xem xét rủi ro tồn dư trên các cặp PrimeVul và đối chiếu bằng công cụ tĩnh. Bản này được dùng làm nguồn đối chiếu ngoài tập gộp. [Croft và cộng sự, Table III–V](https://rolandcroft.github.io/assets/publications/ICSE_23.pdf#page=5) · [PatchAudit](https://doi.org/10.1145/3830454.3846785) · [Farhad và Dass, arXiv v2](https://arxiv.org/abs/2604.21051v2)

SLR-148 cho thấy một cách xác minh lại lỗi đích. IntRepair đối chiếu đúng vị trí phát hiện và chạy lại sau khi sửa integer overflow trên 2.052 chương trình C từ Juliet cùng 50 chương trình mô phỏng. Bài tự tạo bản sửa và kiểm một nhóm lỗi. Với Big-Vul, cần đối chiếu báo cáo lỗi, phạm vi hàm và bản vá thực tế trước khi diễn giải nhãn âm. [IntRepair, §5.2.1](https://www.cs.cit.tum.de/fileadmin/w00cfj/ct/papers/2019-TSE-Muntean.pdf#page=11)

**Vì sao chọn.** Nếu một cảnh báo ở bản sau vá liên quan lỗi khác, ghép cặp và chấm nhãn theo lỗi đích có thể dẫn đến kết luận khác với chấm kiểu hàm còn bất kỳ lỗi nào. Một cặp không đúng vị trí bản vá cũng tác động trực tiếp lên FP, TN và Accuracy của G1. Kiểm tra mẫu nhãn và các cặp đáng ngờ có thể làm ngay trên dữ liệu đã chọn.

**Đo để khép gap.** Lưu mã cặp, CVE, vị trí hàm, lý do tin vào nhãn sau vá và kết quả rà trùng. Với các cảnh báo sau vá được chọn kiểm, ghi loại lỗi đích, lỗi khác, cảnh báo sai theo căn cứ hiện có hoặc chưa kết luận. Báo số bất đồng của người kiểm chéo. So kết quả trên toàn mẫu theo nhãn đã định với kết quả trên phần mẫu có bằng chứng nhãn rõ.

## G4. Độ nhạy với quy tắc gán cảnh báo và lỗi chạy

**Khoảng trống đã chốt.** Chưa xác minh được báo cáo trên cùng tập cặp Big-Vul cho biết kết luận so sánh thay đổi bao nhiêu khi dùng hai quy tắc gán cảnh báo ở cấp hàm, đồng thời công khai số lượt phân tích thất bại của mỗi tool.

**Bằng chứng và giới hạn.** SLR-002 dùng bốn kịch bản ghép cảnh báo theo vị trí và lớp lỗi. Phương pháp còn ghi CodeQL không cho kết quả trên một số chương trình Binutils và được tính bằng 0 phát hiện trong nghiên cứu đó. SLR-032 áp nhiều mức gán cảnh báo với phần mã dễ tổn thương trong commit. SLR-066 nối cảnh báo Cppcheck với commit sửa cho bài toán xác định cảnh báo có thể xử lý. Đơn vị và quy tắc của mỗi bài khác quy tắc nhị phân đã đề xuất cho mẫu Big-Vul của nhóm. [Lipp và cộng sự, §4–5 và Hình 5–8](https://doi.org/10.1145/3533767.3534380) · [Charoenwet và cộng sự, Bảng 4–5](https://doi.org/10.1145/3650212.3680313) · [AW4C](https://doi.org/10.1145/3643991.3644885)

SLR-143 ghi riêng 5 tệp DataRaceBench mà phương pháp đề xuất bỏ qua khi phân tích, còn Flawfinder chạy đủ theo báo cáo của tác giả. Bài mở rộng bằng chứng về việc phải theo dõi độ bao phủ lượt chạy. SLR-153 cũng tách ba số ở Bảng 3, gồm 596 cảnh báo, 51 ca qua rà thủ công và 28 ca xác nhận. Định nghĩa kết quả phải được ghi rõ trước khi so chỉ số giữa các công cụ. [Yousaf và cộng sự, §IV-A](https://www.researchgate.net/publication/356812563_Efficient_Identification_of_Race_Condition_Vulnerability_in_C_Code_by_Abstract_Interpretation_and_Value_Analysis) · [SparrowHawk, Bảng 3](https://www.lijuanru.com/sjtu/publications/inscrypt21.pdf#page=15)

**Vì sao chọn.** Một lượt chạy lỗi có thể bị đếm thành không cảnh báo, và một cảnh báo ở hàm có thể nằm ngoài lỗi mục tiêu. Cả hai làm thay đổi FP hoặc FN mà không cần thay công cụ. Dùng lại nhật ký chạy của G1 giúp đo độ nhạy với ít công việc bổ sung.

**Đo để khép gap.** Chốt quy tắc chính là có cảnh báo hợp lệ trong phạm vi hàm theo đề cương. Dùng một quy tắc kiểm độ nhạy đòi hỏi thêm bằng chứng về vị trí hoặc nhóm CWE khi ánh xạ được. Ghi riêng lượt chạy thành công, lỗi phân tích và ánh xạ chưa chắc. Báo bao nhiêu dự đoán đổi, Accuracy và Δ Accuracy trên tập hai tool cùng chạy được cho từng quy tắc.

## Phạm vi sử dụng kết quả

G1 quyết định phép so Accuracy. G2 xác định nhóm lỗi bị bỏ sót. G3 kiểm tra nhãn đánh giá. G4 kiểm tra cách biến cảnh báo thành kết quả. Bốn gap dùng chung hạ tầng dữ liệu và log nhưng mỗi gap có một đầu ra riêng để nhóm có thể kiểm lại.

Một số hồ sơ thành viên còn ở bản tạm và chưa kiểm chéo độc lập. Lượt tìm từ khóa của Thuận có trạng thái PARTIAL. Hồ sơ Dần có thêm bốn công trình dùng tổng hợp sau khi rà toàn văn. Gói arXiv của Vũ Ngọc Dương chưa có quyết định toàn văn. Các giới hạn này ảnh hưởng mức bao phủ của tổng quan. Mã và số liệu từ hồ sơ cá nhân nằm ở sheet **Dòng nguồn**. [Rà soát từng thành viên](ra-soat-thanh-vien.md)
