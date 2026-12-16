# Bốn gap nghiên cứu đề xuất

**Cập nhật nguồn IC/EC 16/12/2026.** Đã nhận [bộ tiêu chí gốc](ie_criteria.md), IC-Y từ 2020. Ô B3 của workbook ghi thiết kế Accuracy Flawfinder/Cppcheck trên 50 cặp trước/sau sửa, khác nhánh RQ CWE của tài liệu này. [Biên bản đối chiếu](ic-ec-source-note.md) ghi rõ phạm vi và việc cần xác nhận. Bảng 29 hàng đã trích chưa được coi là 29 bài đều đạt lại IC/EC gốc, ví dụ E14 năm 2019 cần xử lý theo IC-Y.

Ngày 15/12/2026, phiên bản 0.2. Căn cứ là sáu bản rq-check và Evidence Table 29 paper. Bảng dưới phân biệt số paper nêu hạn chế với số nhóm tác giả độc lập. Mức mạnh được ghi cho đúng phạm vi bằng chứng, còn RQ và phương pháp là đề xuất để nhóm xem xét.

| Gap | Nội dung và loại | Bằng chứng trong 29 bài | Mức bằng chứng | Vai trò đề xuất |
|---|---|---|---|---|
| A | Đo chênh lệch CWE với trạng thái chạy và cảnh báo truy vết được, GAP-M hỗ trợ GAP-C | R0208 nêu lỗi còn bị bỏ sót, E01/E07 làm nền gián tiếp. Chưa có bài nào tự nêu đúng toàn bộ khoảng trống này. PRI01 ngoài bảng cho phép tính Δ bằng nhãn âm tính. | Giả định thực nghiệm hẹp, yếu về bằng chứng tác giả tự nêu. | RQ chính hiện tại. |
| B | Ảnh hưởng chất lượng nhãn đến Δ, GAP-D | R269, R0478, R0500, R0076, 4 paper từ 4 nhóm tác giả. | Mạnh cho chủ đề nhãn/dữ liệu. Phần tác động lên Δ của Flawfinder còn cần đo. | RQ thay thế, thu hẹp audit 20 ca trong phương án A. |
| C | Độ ổn định của Δ khi mỗi CWE ít mẫu, GAP-D | R0015, R0301, R0059, 3 paper từ 2 nhóm tác giả vì hai bài Pereira cùng nhóm. | Yếu theo quy tắc đếm nhóm tác giả. | RQ thay thế về độ ổn định mẫu, có thể làm phân tích bổ trợ. |
| D | Độ nhạy của Δ theo ngưỡng cảnh báo, GAP-M | E01, E07, R0204, 3 paper từ 3 nhóm tác giả. E01 nói ánh xạ Infer/CodeChecker, E07 nói rule và ánh xạ, R0204 nói cấu hình. | Mạnh cho vấn đề đo chung. Chưa xác minh riêng phép so Δ theo minlevel là gap mạnh. | RQ thay thế về cấu hình, có thể làm kiểm độ nhạy của A. |

## Gap A. Phân bố CWE có log chạy và cảnh báo đầy đủ

**Phát biểu gap.** Trong các bằng chứng đã rà, PRI01 cung cấp kết quả phân loại để tính lại một phiên bản gần với Δ. Chưa xác nhận được cùng phép đo prevalence CWE với đầy đủ trạng thái chạy hợp lệ, số cảnh báo và cấu hình cố định cho mẫu nghiên cứu. Phần còn cần kiểm chứng nằm ở độ truy vết và điều kiện tạo tập 0 cảnh báo. [PRI01 tại commit đã kiểm](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/tree/b03006eae5c5862798334155330170f9980a9b17/sast)

**RQ A.** Trong mẫu cố định 100 hàm C/C++ có nhãn lỗ hổng và CWE của Big-Vul, tỷ lệ từng CWE trong tập hàm Flawfinder chạy hợp lệ nhưng 0 cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trên toàn bộ cùng mẫu?

| P | I | C | O |
|---|---|---|---|
| 100 hàm Big-Vul, vul=1, CWE công bố, hash và CVE xác định. | Flawfinder 2.0.20, minlevel=1, mã gốc, log ba trạng thái. | Phân bố CWE của toàn bộ cùng mẫu, báo thêm mốc hợp lệ khi có lỗi chạy. | Δ_g=100(m_g/M−n_g/N), kèm số đếm và tỷ lệ lượt lỗi. |

**Lý do chọn.** A bám RQ chung của sáu thành viên và có đầu ra truy được về từng hàm. Công cụ đã chạy pilot trên máy, còn metadata và mốc C có thể tính từ dữ liệu công khai. Nó bổ sung khả năng kiểm tra các điều kiện tạo ra phép đo mà ba CSV PRI01 chưa lưu trực tiếp.

**Lợi ích.** Người review có thể cân nhắc ưu tiên rà CWE tăng tỷ trọng trong tập 0 cảnh báo khi kết quả ổn định. Nếu chênh lệch nhỏ hoặc nhạy với cách đo, kết quả cho biết việc ưu tiên đó chưa được mẫu hiện tại hỗ trợ rõ.

**Đã có và còn thiếu.** Có Flawfinder trên Big-Vul, có nhãn phân loại và có thể tái tính Δ gần đúng từ PRI01. Cần xác nhận quy tắc tạo nhãn âm tính, log thực thi và mức lọc trước khi kết luận khoảng trống còn lại. Tính mới chỉ được phát biểu trong phạm vi đã rà.

## Gap B. Độ tin cậy của nhãn và tác động lên kết quả CWE

**Phát biểu gap.** Trong 29 bài, R269, R0478, R0500 và R0076 cùng nêu rủi ro về nhãn hoặc dữ liệu. R0500 nói cụ thể nhãn dòng suy từ bản vá. Chưa có kiểm chứng độc lập đầy đủ nhãn lỗi đích của 100 hàm dự kiến và tác động của việc giữ hoặc gắn cờ các ca chưa đủ căn cứ lên Δ. [R269, §6](https://arxiv.org/html/2212.08108v3#S6) [R0500, §V, PDF tr. 10](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=10)

**RQ B.** Trong 100 hàm dự kiến, bao nhiêu nhãn lỗ hổng/CWE có đủ căn cứ từ CVE và bản vá, và Δ_g thay đổi bao nhiêu khi dùng các ca đã xác minh so với nhãn công bố?

| P | I | C | O |
|---|---|---|---|
| Cùng 100 hàm Big-Vul của A. | Hai người đọc độc lập bằng chứng CVE/commit/patch rồi đối chiếu bất đồng. | Cùng hàm trước và sau audit, theo trạng thái đủ căn cứ, mâu thuẫn, chưa rõ. | Tỷ lệ mỗi trạng thái nhãn và S_g=Δ_g,audited−Δ_g,published, đơn vị điểm phần trăm. |

**Lý do đề xuất.** Nhãn xác định cả tử số và mẫu số của phép đếm. Sai nhãn có thể làm tập 0 cảnh báo bị diễn giải thiếu căn cứ. B tác động trực tiếp đến độ tin cậy của kết luận và có bốn nhóm tác giả làm nền, nhưng đòi hỏi đọc mã và chuẩn đánh giá lỗi đích.

**Lợi ích.** Người xây benchmark biết ca nào cần kiểm lại hoặc gắn cờ. Nếu Δ đổi nhiều sau audit, ưu tiên làm rõ nhãn trước khi diễn giải công cụ. Nếu Δ ổn định, báo được độ bền của phép đo trong phạm vi audit.

**Khả thi.** Audit 100 ca bởi hai người, giả định 10 phút/ca/người, cần khoảng 33,3 giờ công riêng cho audit. Phương án hiện tại thu hẹp còn 20 ca kiểm nghi vấn, giữ trạng thái chưa rõ khi bằng chứng chưa đủ. Chưa có ngưỡng chất lượng nhãn được phê duyệt để dùng cho kiểm định xác nhận.

## Gap C. Quy mô mẫu và độ ổn định của chênh lệch theo CWE

**Phát biểu gap.** R0015, R0301 và R0059 ghi nhận ít mẫu hoặc mất cân bằng theo loại lỗi. Chưa xác nhận các nghiên cứu này lượng hóa độ ổn định của Δ trong tập hàm Big-Vul 0 cảnh báo khi thay đổi số hàm và số mẫu mỗi CWE. Ba paper tạo hai nhóm tác giả độc lập. [R0015](https://doi.org/10.1109/prdc55274.2022.00029) [R0301](https://doi.org/10.1109/edcc53658.2021.00008) [R0059](https://doi.org/10.1007/s00521-024-09819-3)

**RQ C.** Trên cùng pool 100 hàm Big-Vul đã chạy Flawfinder, Δ của từng CWE thay đổi và đổi dấu bao nhiêu khi lấy mẫu con 25 hoặc 50 hàm so với mốc đủ 100 hàm?

| P | I | C | O |
|---|---|---|---|
| Pool 100 hàm đã khóa với nhãn và log hợp lệ. | Lấy 1.000 mẫu con không hoàn lại cho từng cỡ 25 và 50, seed 20261217. | Kết quả Δ của cùng pool 100 hàm, đầu ra công cụ đã được giữ cố định. | E_g,s=Q95 của trị tuyệt đối Δ_g,sub−Δ_g,100, tỷ lệ đổi dấu và số mẫu con có M=0 hoặc thiếu CWE g. |

**Lý do đề xuất.** Với mẫu 100 hàm, mỗi CWE có thể chỉ có vài ca. C đánh giá xem một nhận định về CWE có phụ thuộc mạnh vào lựa chọn mẫu hay không. Kết quả có thể tính từ log của A nên công sức chủ yếu là viết code lấy mẫu và kiểm tra mẫu số.

**Lợi ích.** Nhóm biết CWE nào chỉ đủ mô tả và CWE nào cho kết quả tương đối ổn định trong pool đã khảo sát. Nếu độ lệch giữa mẫu con và pool lớn hoặc hay đổi dấu, cân nhắc tăng mẫu trước khi kiểm định. Nếu ổn định, báo mức ổn định có điều kiện trên pool này.

**Khả thi và giới hạn.** Dự kiến thêm 3 giờ để lập và rà phân tích, tổng khoảng 20 giờ nếu C thành hướng chính cùng phần chuẩn bị nền. Số 1.000 là số lần lấy mẫu lại từ cùng pool, chỉ dùng để mô tả độ ổn định trong pool. Độ ổn định của pool 100 chưa chứng minh đại diện cho toàn Big-Vul. Mốc đọc E=10 điểm phần trăm kế thừa đề xuất Case 3 của A, cần phê duyệt và xét thêm 5/15.

## Gap D. Ngưỡng cảnh báo và độ nhạy của kết luận CWE

**Phát biểu gap.** E01, E07 và R0204 nêu vấn đề cấu hình hoặc ánh xạ trong đánh giá SAST. Phần chưa xác minh trong tập nguồn là mức thay đổi Δ theo CWE trên cùng hàm Big-Vul khi đổi riêng minlevel của Flawfinder. Đây là đề xuất kiểm chứng độ nhạy có nền phương pháp, còn tính mới riêng của câu hỏi cần kiểm thêm. [E01, §6](https://doi.org/10.1145/3533767.3534380) [E07, §6](https://arxiv.org/html/2407.12241v1) [R0204, §6](https://rolandcroft.github.io/assets/publications/ESEM_21.pdf#page=10)

**RQ D.** Trên cùng 100 hàm Big-Vul, tập hàm 0 cảnh báo và Δ của từng CWE thay đổi bao nhiêu khi Flawfinder 2.0.20 dùng minlevel=0 hoặc 3 so với mức tham chiếu 1?

| P | I | C | O |
|---|---|---|---|
| Cùng 100 hàm, nhãn, mã nguồn và môi trường đã khóa. | Chạy Flawfinder ở minlevel 0, 1 và 3, giữ cùng các tùy chọn còn lại. | Ghép theo chính mã hàm, mốc cấu hình minlevel=1. | Tỷ lệ hàm đổi trạng thái và Q_g,t=Δ_g,t−Δ_g,1 theo điểm phần trăm, kèm số lỗi mỗi mức. |

**Lý do đề xuất.** Định nghĩa 0 cảnh báo phụ thuộc mức lọc. D kiểm tra độ bền của kết luận CWE với lựa chọn cấu hình được ghi rõ, dùng được cùng manifest của A và không cần nhãn mới để chạy các mức lọc.

**Lợi ích.** Người tái lập và người dùng Flawfinder biết kết luận nào phụ thuộc mức lọc. Nếu Q lớn hoặc nhiều hàm đổi trạng thái, kết quả cần được trình bày gắn với cấu hình. Nếu Q nhỏ, báo được sự ổn định trong các mức đã kiểm tra.

**Khả thi và giới hạn.** Dự kiến 300 lượt cho 100 hàm ở ba mức, dùng CPU và giữ log. Pilot hiện có mới chạy 10 hàm ở mức 1, chưa đo độ nhạy này. Nếu D thành nghiên cứu chính, dự toán khoảng 19 giờ gồm nền chuẩn bị và thêm 2 giờ phân tích cấu hình. Phần độ nhạy cơ bản của A đã nằm trong dự toán 17 giờ. Có thể ước lượng khoảng bootstrap ghép cặp cho Q bằng 10.000 lần lấy lại cùng chỉ số hàm ở mọi cấu hình, giữ đủ nhãn và đầu ra mỗi hàm. Phương pháp cần rà giả định phụ thuộc theo dự án và trường hợp M=0. [Bootstrap ghép cặp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)

## Quyết định đề xuất

Chọn A làm RQ chính vì sát câu hỏi hiện tại, công cụ có pilot và đầu ra dễ truy vết. B là lựa chọn dữ liệu có bằng chứng nền mạnh nhưng tốn công audit. C là lựa chọn về độ ổn định quy mô mẫu. D là lựa chọn về cấu hình và phép đo. Khi giữ A, dùng audit 20 ca của B cùng kiểm tra độ nhạy C/D trong mức nguồn lực được nhóm phê duyệt.

Cả bốn gap đã có RQ, PICO, metric, lý do và lợi ích. Bảng khả thi đầy đủ A/B/C/D cùng số ❌/⚠️ nằm ở [mục 4 của RQ Validation](rq-validation.md). Bản [proposal](proposal.md) ghi bốn lựa chọn và phương án A hiện được đề xuất để trình giảng viên.
