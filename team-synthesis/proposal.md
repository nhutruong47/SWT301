# Phân bố CWE trong các hàm Big-Vul không có cảnh báo Flawfinder

**Cập nhật nguồn IC/EC 16/12/2026.** Đã nhận [bộ tiêu chí gốc](ie_criteria.md), IC-Y từ 2020. Ô B3 của workbook ghi thiết kế Accuracy Flawfinder/Cppcheck trên 50 cặp trước/sau sửa, khác nhánh RQ CWE của tài liệu này. [Biên bản đối chiếu](ic-ec-source-note.md) ghi rõ phạm vi và việc cần xác nhận. Bảng 29 hàng đã trích chưa được coi là 29 bài đều đạt lại IC/EC gốc, ví dụ E14 năm 2019 cần xử lý theo IC-Y.

**Học phần** SWT301

**Nhóm** nhóm thực hiện hồ sơ SLR tại repo nhutruong47/SWT301

**Thành viên** Tống Vỹ Thuận, Nguyễn Hoàng Kha, Trương Thái Như, Lê Đức Dần, Trần Tiến Dũng, Vũ Ngọc Dương

**Ngày soạn** 15/12/2026

**Phiên bản** 0.2, bản đề xuất chờ nhóm và giảng viên phê duyệt

**Thông tin hành chính** Workbook gốc ghi thẻ SP27-W3-07 tại B3 với thiết kế Accuracy hai công cụ và 50 cặp trước/sau sửa. Proposal này đang theo nhánh CWE khác thiết kế đó; chưa nhận hồ sơ đổi RQ và tên giảng viên. Xem [đối chiếu nguồn](ic-ec-source-note.md).

**Hỗ trợ và xung đột lợi ích** Công cụ AI hỗ trợ rà tài liệu, tính lại số liệu artifact và soạn bản thảo. Chưa có thông tin tài trợ hoặc xung đột lợi ích do các thành viên xác nhận. Ghi nhận đầy đủ trước khi nộp. Các dự đoán trong thiết kế thực nghiệm do Flawfinder tạo ra.

## 1. Giới thiệu sơ lược nghiên cứu

Công cụ phân tích tĩnh hỗ trợ tìm vấn đề bảo mật trong mã C/C++. Với một hàm đã mang nhãn lỗ hổng, kết quả không có cảnh báo vẫn cần được xem xét. Các chỉ số tổng hợp như F1 hoặc recall chưa cho biết từng nhóm CWE chiếm tỷ trọng thế nào trong tập hàm không cảnh báo so với cùng mẫu ban đầu.

Nhóm đề xuất nghiên cứu mô tả trên 100 hàm C/C++ có nhãn lỗ hổng từ Big-Vul. Câu hỏi là tỷ lệ từng CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trên toàn bộ cùng mẫu. Nhóm khóa danh sách hàm trước khi chạy, sử dụng Flawfinder 2.0.20 với minlevel=1 và lưu trạng thái thực thi cùng số cảnh báo. Phân tích báo số đếm, mẫu số và chênh lệch Δ theo CWE. Fisher exact hai phía cùng hiệu chỉnh Holm được dùng cho phân tích thăm dò ở các nhóm đã xác định trước.

Kết quả dự kiến là một bộ phép đo có thể kiểm tra lại, kèm giới hạn về nhãn, cỡ mẫu và quy tắc cảnh báo. Độ lệch lớn, nhỏ hoặc chưa rõ đều cung cấp thông tin cho người review mã khi cân nhắc phạm vi rà bổ sung trong mẫu nghiên cứu.

**Từ khóa** Big-Vul, Flawfinder, CWE, prevalence, tái lập thực nghiệm

## 2. Bối cảnh, vấn đề và lý do chọn gap

### 2.1. Vấn đề thực tế

Trong một danh sách hàm có nhãn lỗ hổng, cảnh báo có thể phân bố khác nhau giữa các loại lỗi. Nếu tập hàm không cảnh báo tập trung vào một số CWE, người review có thể cần chú ý thêm các loại lỗi đó. Để đánh giá hiện tượng này, nhóm phải biết cùng lúc nhãn của toàn mẫu, đầu ra từng hàm và tình trạng chạy công cụ. Big-Vul cung cấp mã hàm cùng nhãn và metadata từ CVE, nhưng cách dựng nhãn từ commit sửa lỗi có thể ảnh hưởng việc diễn giải. [Nguồn dữ liệu Big-Vul](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset)

### 2.2. Gap chính và phạm vi đóng góp

Trong 29 paper đã xem xét, R0208 nêu việc các loại lỗi còn bị bỏ sót, còn E01 và E07 cho nền về điều kiện phát hiện và CWE. Nghiên cứu PRI01 ngoài bảng này đã chạy Flawfinder trên Big-Vul và chia sẻ dữ liệu để tính lại chênh lệch CWE theo nhãn phân loại âm tính. Trong bằng chứng đã kiểm, chưa xác nhận phép đo Δ trên một mẫu hàm cố định có đủ log chạy hợp lệ, số cảnh báo, ngưỡng và quy tắc gán cảnh báo như thiết kế đề xuất. Gap A thuộc GAP-M, có yếu tố GAP-C, và được giữ như một khoảng trống kiểm chứng có phạm vi hẹp. [Biên bản kiểm chứng, mục 3 và 5](rq-validation.md)

Nhóm chọn gap này vì nó bám câu hỏi đã đối chiếu trong sáu bản cá nhân, có dữ liệu công khai và công cụ đã chạy thử. Nó còn dẫn tới đầu ra kiểm tra được bằng log từng hàm, trong khi ba CSV PRI01 chỉ có nhãn phân loại cùng metadata. Đóng góp dự kiến gồm manifest khóa mẫu, dữ liệu thực thi ba trạng thái và bảng Δ tái tính được. Các giá trị này cho phép người đọc kiểm tra tác động của lỗi chạy, bộ lọc cảnh báo và cách chọn mẫu.

Nếu một CWE tăng tỷ trọng rõ và ổn định qua các kiểm tra độ nhạy, kết quả giúp người review cân nhắc ưu tiên rà loại lỗi đó trong chính mẫu và cấu hình đã khảo sát. Nếu chênh lệch nhỏ hoặc chưa chắc chắn, kết quả cho biết việc ưu tiên riêng CWE đó chưa có đủ bằng chứng từ mẫu hiện tại.

### 2.3. Bốn gap nghiên cứu được đề xuất

| Gap | Phát biểu và bằng chứng | RQ và đầu ra đo được | Lý do đề xuất và vai trò |
|---|---|---|---|
| A, GAP-M hỗ trợ GAP-C | Trong bằng chứng đã rà, chưa xác nhận phép đo Δ có đủ trạng thái chạy, số cảnh báo và cấu hình cố định. PRI01 có dữ liệu tính lại bằng nhãn âm tính. | RQ ở mục 4, đo Δ theo CWE và tỷ lệ lỗi chạy trên 100 hàm. | Sát RQ hiện tại, tool đã có pilot, log tạo đầu ra dễ kiểm tra. Đề xuất làm chính. |
| B, GAP-D | R269, R0478, R0500, R0076 nêu rủi ro nhãn/dữ liệu, 4 paper từ 4 nhóm tác giả. | Bao nhiêu nhãn đủ căn cứ và Δ đổi bao nhiêu sau audit? Đo tỷ lệ trạng thái nhãn và S_g=Δ_audited−Δ_published. | Kiểm độ tin cậy của kết luận. Audit đầy đủ 100 ca ước 33,3 giờ, chọn audit nghi vấn 20 ca cho phương án A. |
| C, GAP-D | R0015, R0301, R0059 nêu ít mẫu hoặc mất cân bằng theo CWE, 3 paper từ 2 nhóm tác giả. | Δ thay đổi và đổi dấu bao nhiêu với mẫu con 25/50 so với pool100? Đo phân vị 95% độ lệch E và tỷ lệ đổi dấu trên 1.000 mẫu con mỗi cỡ. | Cho biết nhận định CWE có phụ thuộc vài hàm không. Đây là RQ thay thế về quy mô, hoặc phân tích bổ trợ có điều kiện trong pool. |
| D, GAP-M | E01, E07, R0204 nêu cấu hình hoặc ánh xạ trong đánh giá, 3 nhóm tác giả. Tính mới riêng của phép so Δ theo minlevel còn cần rà. | Tập 0 cảnh báo và Δ đổi bao nhiêu khi dùng minlevel0/3 so với1? Đo tỷ lệ đổi trạng thái và Q_g,t=Δ_g,t−Δ_g,1 trên cùng hàm. | Kiểm kết luận phụ thuộc mức lọc thế nào, sử dụng chung manifest. Đây là RQ thay thế về cấu hình và kiểm độ nhạy trong phương án A. |

### 2.4. Lý do giữ A làm câu hỏi chính

A dùng trực tiếp P/I/C/O mà các thành viên đang tổng hợp và có bộ công cụ chạy thử. B cần nhiều công audit để tạo nhãn xác minh. C bổ sung thông tin để lựa chọn cỡ mẫu và đánh giá độ ổn định. D làm rõ phạm vi cấu hình mà kết quả có thể tái lập. Do đó proposal hiện tại chọn A và giữ thiết kế C/D cùng audit B để nhóm cân nhắc trong mức nguồn lực đã chốt.

Với C, dùng log đã có và lấy mẫu không hoàn lại 1.000 lần ở cỡ 25 và 50, seed20261217, so với pool100. Các lượt này mô tả độ ổn định có điều kiện trong pool. Dự toán thêm 3 giờ nếu C thành hướng chính, tổng khoảng 20 giờ với nền chuẩn bị. Khi E lớn hoặc kết quả hay đổi dấu, cần tăng dữ liệu trước khi diễn giải sâu. Khi ổn định, báo rõ phạm vi pool100.

Với D, giữ mã, nhãn và môi trường để quét cùng 100 hàm ở ba mức 0/1/3. Nếu D thành hướng chính, dự toán khoảng 19 giờ gồm nền chuẩn bị và thêm 2 giờ phân tích. Q được tính ghép theo mã hàm. Đề xuất bootstrap ghép cặp 10.000 lần để báo CI95% của Q, cần rà phụ thuộc theo dự án và các mẫu có M=0. Nếu Q lớn, gắn nhận định với cấu hình. Nếu Q nhỏ, báo mức ổn định trong ba mức đã khảo sát. [Bootstrap ghép cặp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)

Ngưỡng 10 điểm phần trăm cho E hoặc Q là đề xuất kế thừa Case3 của A, xét thêm 5/15 và cần phê duyệt. Chưa có kết quả thực nghiệm cho C/D. [Bốn gap, lý do và PICO đầy đủ](gap-proposals.md) [Bảng khả thi A/B/C/D](rq-validation.md)

Việc thiếu báo cáo đúng đầu ra C/O trong phạm vi đã tìm chưa xác định được nguyên nhân khoảng trống còn tồn tại. Các lượt tìm kết quả âm chưa xác nhận bài đã thử đúng thiết kế rồi báo thất bại. Proposal giữ cách phát biểu có giới hạn này.

## 3. Công trình liên quan và phản chứng

PRI01, Hinrichs, Diercks và Scandariato (2025), là paper gần nhất vì có Big-Vul và Flawfinder ở cấp hàm. Tái tính artifact cố định cho 2.201 hàm có nhãn lỗ hổng, 328 phân loại dương tính và 1.873 âm tính. Riêng CWE-119 có Δ=-1,5072 điểm phần trăm theo nhãn âm tính. Nhãn này chưa có trường trạng thái chạy hoặc số cảnh báo để kiểm đúng định nghĩa O. Kết quả là tiền lệ cần dẫn khi đánh giá tính mới. [Bài công bố](https://doi.org/10.1109/SANER-C66551.2025.00017) [Artifact tại commit cố định](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/tree/b03006eae5c5862798334155330170f9980a9b17/sast)

VulTeller đánh giá Flawfinder và Cppcheck trên dữ liệu xây từ BigVul nhưng báo precision, recall và F1 cấp dòng. Charoenwet và cộng sự báo kết quả theo commit và CWE, còn Lipp và cộng sự khảo sát phát hiện trên benchmark 192 CVE. Các đơn vị và mẫu số này cần giữ khi so với phép đếm hàm trong đề tài. [VulTeller, Bảng II](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7) [Charoenwet, Bảng 5](https://arxiv.org/html/2407.12241v1) [Lipp](https://doi.org/10.1145/3533767.3534380)

Ba bài gần đây được ưu tiên là TaCCS-DFA với SAST trên BigVul, Reading Between the Code Lines với nhánh Big-Vul của MADE-WIC và CWE, cùng nghiên cứu Zhao với Flawfinder trên PrimeVul. Những paper này cung cấp nền gần câu hỏi, còn phép so cùng mẫu và trạng thái 0 cảnh báo được kiểm riêng. Các nguồn mới khác do Như và Dũng cung cấp cùng trạng thái xác minh được giữ trong bản RQ Validation. [TaCCS-DFA](https://arxiv.org/html/2601.02438v4) [Reading Between the Code Lines](https://arxiv.org/html/2602.03470v2) [Zhao](https://doi.org/10.3390/electronics15030612)

Theo quy tắc đếm của RBL-2, mức khớp đã xác minh cao nhất là 2/4, đề xuất nhãn new trong phạm vi đã tìm. Tính mới học thuật còn hạn chế bởi khả năng tái tính từ PRI01. Khi có bằng chứng nhãn âm tính PRI01 tương đương lượt chạy hợp lệ 0 cảnh báo theo cùng giao thức, nhóm đánh giá lại nhãn và chuyển sang đóng góp tái hiện hoặc mở rộng có căn cứ. Cỡ mẫu 100 riêng lẻ chưa tạo khác biệt nghiên cứu.

## 4. RQ, PICO và giả thuyết

### 4.1. Câu hỏi đề xuất

> Trong một mẫu cố định 100 hàm C/C++ có nhãn lỗ hổng và CWE từ Big-Vul, tỷ lệ từng CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trên toàn bộ cùng mẫu?

Đây là bản chuẩn hóa đề xuất từ sáu bản cá nhân. Vế C trên câu thẻ được Dương dẫn còn là human baseline. Nhóm cần xác nhận thẻ gốc và xin phê duyệt C trước khi khóa thiết kế.

### 4.2. Bảy yếu tố thiết kế

| Yếu tố | Giá trị đề xuất để phê duyệt |
|---|---|
| Dataset | Snapshot Big-Vul công khai, `func_before`, `vul=1`, CWE cụ thể hợp lệ, 100 hàm chính và 10 hàm pilot tách riêng. |
| Tool | Flawfinder 2.0.20, mã gốc, `--csv --minlevel=1`, timeout 30 giây/hàm. |
| Metric | Số đếm N, M, n_g, m_g, Δ_g theo điểm phần trăm, tỷ lệ lượt chạy lỗi, cùng OR và CI 95% cho phần kiểm định thăm dò. |
| Threshold | θ=10 điểm phần trăm là ngưỡng đọc độ nhạy đề xuất theo Case 3 từ pilot. Kiểm thêm 5 và 15. Chưa có xác nhận về lợi ích thực tiễn của θ. |
| Baseline | Phân bố CWE trên chính 100 hàm đã khóa. Có bảng phụ trên phần lượt chạy hợp lệ nếu còn lỗi xử lý. |
| Pipeline | Khóa dữ liệu và mẫu, chạy CLI, kiểm log, đếm CWE theo nhãn gốc, xuất Δ và kiểm độ nhạy, lưu artifact tái lập. |
| Statistical test | Fisher exact hai phía theo CWE và Holm cho tối đa bốn CWE đã chọn theo nhãn trước khi quét, với α gia đình=0,05. Kiểm định ở mức thăm dò. |

### 4.3. Biến đo và giả thuyết

Gọi N=100 là số hàm đã khóa, M là số lượt hợp lệ 0 cảnh báo. Với CWE g, n_g là số hàm mang g trong toàn mẫu và m_g là số hàm mang g trong tập 0 cảnh báo. Các chỉ số được tính trước khi làm tròn.

`p_all,g = n_g/N`

`p_zero,g = m_g/M`

`Δ_g = 100 × (p_zero,g − p_all,g)`

Δ dương cho biết CWE g chiếm tỷ trọng cao hơn trong tập 0 cảnh báo. Để người đọc phân biệt các câu hỏi, báo thêm `m_g/n_g` với tên tỷ lệ 0 cảnh báo riêng của CWE g. Khi M=0, p_zero và Δ chưa xác định. Khi M=N, Δ=0 cho mọi g và không có biến thiên ở trạng thái cảnh báo để kiểm liên hệ.

H0_g là OR giữa thuộc CWE g và có 0 cảnh báo bằng 1, H1_g là OR khác 1. Dùng Fisher hai phía trên bảng phân hoạch các hàm hợp lệ. Họ kiểm định gồm tối đa bốn CWE phổ biến nhất có ít nhất 10 hàm trong danh sách khóa, xác định trước khi xem đầu ra Flawfinder. Các mã ít mẫu vẫn có trong bảng mô tả. Chưa có CWE đạt điều kiện thì phần kiểm định không có dữ liệu phù hợp để chạy. [Fisher exact](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html)

## 5. Phương pháp và khả năng tái lập

### 5.1. Khóa mẫu

Tải snapshot Big-Vul, ghi URL, revision hoặc ngày tải, kích thước và SHA-256 của tệp. Chọn hàm có `vul=1`, mã `func_before` không rỗng, CWE dạng `CWE-<số>` và CVE xác định được. Giữ tất cả nhãn cụ thể trong metadata, đưa các nhãn chưa cụ thể ra khỏi tập đủ điều kiện trước khi lấy mẫu và báo số lượng. Xử lý chuỗi nhãn bằng parser, tránh ghép các mã khác nhau vào một nhãn.

Loại trùng theo SHA-256 của mã hàm gốc, sau đó giới hạn một hàm mỗi CVE để giảm phụ thuộc. Trong một CVE có nhiều hàm, chọn dòng có khóa `(SHA-256, row_id)` nhỏ nhất. Bỏ 10 hash pilot khỏi pool chính. Sắp pool theo `(CVE, commit_id, SHA-256, row_id)`, dùng Python `random.Random(20261215).sample` chọn 100 dòng rồi khóa manifest trước khi chạy. Lưu phiên bản Python và manifest để tái lập chính xác. Ghi rõ quần thể đích là pool đã lọc theo quy tắc này. Chưa lấy đủ 100 thì trình điều chỉnh phạm vi trước khi quét chính thức.

Lựa chọn lấy mẫu này giữ phân bố của pool theo quy tắc đã công khai. Đề xuất quota theo CWE của bản Dương được giữ như phương án thiết kế khác, cần trọng số lấy mẫu nếu mục tiêu là prevalence tự nhiên. Thiết kế hiện tại dùng lấy mẫu từ pool đã lọc, không đặt quota 10 hàm cho từng CWE.

### 5.2. Chạy và kiểm tra kết quả

Lưu nguyên hàm vào tệp `.c` hoặc `.cpp` theo ngôn ngữ nguồn. Không thêm wrapper hoặc API mới vào đầu vào chính. Mã này chỉ được Flawfinder phân tích tĩnh. Lệnh `flawfinder --csv --minlevel=1 <file>` chạy với timeout 30 giây. Ghi hash tệp, mã thoát, stdout, stderr, thời gian và tổng cảnh báo.

Lượt hợp lệ có mã thoát 0, CSV đọc được với đúng schema và mã nguồn đầu vào đầy đủ. Các dòng chẩn đoán được kiểm riêng với dòng cảnh báo. Khi lỗi môi trường xảy ra, sửa môi trường rồi chạy lại đúng hàm một lần, giữ cả hai log. Giữ danh sách 100 hàm đã khóa và báo số lỗi cuối cùng.

Một hàm có ít nhất một cảnh báo thỏa minlevel được ghi có cảnh báo. Các hàm hợp lệ còn lại ghi 0 cảnh báo. Nhãn CWE dùng trong phép đếm chính lấy từ dataset. CWE gắn trên cảnh báo được lưu để kiểm tra bổ trợ. Cần xác minh vị trí và loại lỗi trước khi diễn giải một cảnh báo thành phát hiện đúng lỗi đích. [Tài liệu Flawfinder](https://dwheeler.com/flawfinder/)

### 5.3. Kiểm nhãn và độ nhạy

Chọn ngẫu nhiên 20/100 hàm từ manifest trước khi xem đầu ra, dùng seed 20261216, để hai người đọc độc lập CVE, commit và bản vá. Các phiếu ghi đủ căn cứ, mâu thuẫn hoặc chưa đủ thông tin. Giữ nguyên nhãn công bố trong phân tích chính, báo thêm bảng có và không có ca đáng ngờ. Người kiểm tra trao đổi bất đồng sau khi lưu đánh giá độc lập. Lượt này nhận diện nghi vấn và chưa thay thế kiểm chứng chuyên gia toàn bộ pool.

Chạy minlevel=0 và 3 trên cùng danh sách làm phân tích độ nhạy, so với mức chính 1. Báo số hàm đổi trạng thái và thay đổi Δ. Một hàm nhiều CWE được tính một lần trong mỗi CWE mà nó mang, tổng tỷ lệ qua các CWE có thể vượt 100%. Kết quả chính dùng mã gốc, còn gộp thành pillar chỉ thực hiện nếu đã có bảng ánh xạ cố định được phê duyệt trước khi phân tích.

## 6. Kế hoạch phân tích và giới hạn suy luận

### 6.1. Mẫu số và bảng 2×2

Kết quả mô tả chính giữ N=100 như câu hỏi đăng ký và báo riêng số lỗi chạy. M không chứa ca chạy lỗi. Khi có lỗi còn tồn tại, Δ theo N100 có thể chịu ảnh hưởng của việc mất lượt chạy, nên báo thêm Δ trên cùng phần hợp lệ và giới hạn các kết luận liên hệ ở phần này.

| Trên phần chạy hợp lệ | Thuộc CWE g | Ngoài CWE g |
|---|---:|---:|
| Hợp lệ 0 cảnh báo | a=m_g | b=M−m_g |
| Hợp lệ có cảnh báo | c=n_valid,g−m_g | d=N_valid−M−c |

Mỗi hàm xuất hiện đúng một ô trong từng bảng. Báo a,b,c,d, OR, CI 95%, p chưa chỉnh và p sau Holm. Nếu ô bằng 0, dùng phương pháp exact phù hợp và thể hiện các cận vô hạn. Kiểm định này xét liên hệ trong tập hợp lệ. Phép so toàn mẫu và tập con được trình bày bằng Δ với mẫu số công khai. [Odds ratio và CI](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.contingency.odds_ratio.html)

### 6.2. Cỡ mẫu và threshold

Pilot 10 hàm cho 8 lượt 0 cảnh báo và 2 lượt có cảnh báo. CWE-119 có 4/10 trong toàn mẫu và 4/8 trong tập 0 cảnh báo, Δ=+10 điểm phần trăm. Lượt này dùng mẫu thuận tiện và chưa khóa revision dữ liệu, vì vậy được dùng để thử quy trình. θ=10 là đề xuất Case 3 cần phê duyệt, kèm độ nhạy 5/10/15, chưa có căn cứ kết luận mức chênh này có giá trị vận hành.

Power được tính lại ở các kịch bản giả định, không dùng hiệu ứng pilot làm ước lượng đại diện. Với N100, một nhóm20 hàm, xác suất 0 cảnh báo ở nhóm là .8 và ngoài nhóm là .5, power Fisher hai phía khoảng .703 trước hiệu chỉnh và .462 tại α=.0125. N200 với nhóm40 đạt khoảng .846 tại α=.0125. Khi tỷ lệ ngoài nhóm .8 và trong nhóm .95, nhóm20/N100 chỉ đạt .087 ở α=.0125. Kịch bản .0125 là Bonferroni bảo thủ cho bốn phép kiểm. Kết quả này cho thấy cỡ mẫu 100 phù hợp cho mô tả và kiểm định thăm dò trong kế hoạch hiện tại.

### 6.3. Cách diễn giải kết quả

Báo toàn bộ CWE có trong mẫu, cùng số đếm và tỷ lệ. Với từng g, trình bày dấu và độ lớn Δ trước khi xem p. Gắn dấu để người đọc theo dõi các nhóm có |Δ|≥θ theo ngưỡng đã phê duyệt, đồng thời đưa kết quả ở các mốc độ nhạy. Kết luận về liên hệ thống kê dựa vào p hiệu chỉnh và điều kiện dữ liệu của phép kiểm. Khi chưa thấy khác biệt rõ, báo độ bất định và độ nhạy của kết luận theo từng ca.

Các hạn chế gồm nhãn suy từ bản vá, thông tin CWE thiếu, lựa chọn pool một hàm mỗi CVE, phụ thuộc giữa các hàm cùng dự án và chọn trước bảng evidence 29 bài. Nhóm báo tần suất theo dự án và các kiểm tra độ nhạy. Kết luận được giới hạn ở mẫu, cấu hình và quy tắc cảnh báo đã khảo sát.

## 7. Tiến độ, nguồn lực và đầu ra

Kế hoạch dự kiến hai tuần thực hiện kể từ khi giảng viên phê duyệt, với ba ngày dự phòng ở cuối. Phân công dưới đây là vai trò dự kiến để nhóm gán tên khi chốt.

| Giai đoạn | Việc và sản phẩm | Vai trò | Dự toán giờ công |
|---|---|---|---:|
| Ngày 1–2 | Khóa phiên bản, kiểm nhãn, xuất manifest 100 hàm | Phụ trách dữ liệu và người kiểm độc lập | 3 |
| Ngày 3 | Hoàn thiện runner, kiểm schema/log trên pilot và thử lỗi | Phụ trách công cụ | 2 |
| Ngày 4–5 | Chạy mức chính và hai mức độ nhạy, giữ log gốc | Phụ trách công cụ và người kiểm log | 1 |
| Ngày 4–7 | Hai người rà độc lập 20 ca và xử lý bất đồng | Hai người kiểm nhãn | 7 |
| Ngày 8–10 | Tính bảng, kiểm mẫu số và viết kết quả/giới hạn | Phụ trách phân tích và người rà | 4 |
| Ba ngày cuối | Xử lý lỗi tải, lệch metadata hoặc yêu cầu làm rõ | Nhóm phân công khi cần | Dự phòng |

Tổng dự toán là 17 giờ công, chưa phải thời gian đã đo. Pilot có tổng thời gian tiến trình Flawfinder khoảng 1,64 giây cho 10 hàm. Thiết kế dùng CPU, công cụ nguồn mở và chưa dự kiến chi phí API model. Chi phí con người và thời gian truy vết dữ liệu là phần cần theo dõi.

Đầu ra thực nghiệm dự kiến gồm manifest và hash, phiên bản môi trường, log ba trạng thái, bảng nhãn và phiếu rà, bảng prevalence/Δ theo CWE, kết quả Fisher/Holm và báo cáo độ nhạy. Hồ sơ proposal gồm bản tiếng Việt này, bản tiếng Anh `proposal_en.docx` và biên bản `rq-validation.md`.

## 8. Đạo đức, quản lý dữ liệu và phê duyệt

Nghiên cứu sử dụng mã và nhãn từ benchmark công khai theo điều kiện của từng nguồn. Ghi nguồn và giấy phép khi chia sẻ lại artifact. Các hàm chỉ được phân tích tĩnh trong quy trình đã mô tả. Công cụ AI hỗ trợ soạn tài liệu và kiểm tra số học được khai báo, còn các kết luận phải được nhóm kiểm tra với nguồn và log.

Phiên bản 0.2 là thiết kế đề xuất. Trước khi chạy mẫu chính, cần nhóm và giảng viên xác nhận RQ chuẩn hóa, vế C, định nghĩa Δ, mức lọc 1, threshold Case 3 và phạm vi kiểm định thăm dò. Tên giảng viên, mã thẻ và ngày phê duyệt được điền theo hồ sơ thật. Sau phê duyệt, mọi thay đổi RQ, metric hoặc threshold được ghi amendment gồm lý do, nội dung đổi, tác động và ngày phê duyệt trước khi áp dụng.

Nếu gặp sự cố dữ liệu, lưu đủ diễn biến và chọn biện pháp khắc phục trong cùng phạm vi. Thay dataset hoặc thay câu hỏi cần cập nhật thiết kế và trình phê duyệt. Nếu kết quả cho thấy phần gap đã có nghiên cứu giải quyết đúng, nhóm cập nhật nhãn tính mới và trình bày đóng góp tái hiện hoặc mở rộng theo bằng chứng.

## Tài liệu và hồ sơ kèm

- [RQ Validation tổng hợp sáu thành viên](rq-validation.md)
- [Evidence Table 29 bài](evidence-table-merged.md)
- [Bản đồ PICO đã chuẩn hóa](rq-evidence-map.md)
- [Sáu bản rq-check gốc](inputs/)

Các số PRI01 là kết quả tính lại từ CSV artifact tại commit đã dẫn. Số pilot là dữ liệu thử 10 hàm của Thuận. Dự toán giờ công, ngưỡng 10 điểm phần trăm và lịch thực hiện là đề xuất trong bản này.
