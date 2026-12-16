# Kiểm chứng RQ của nhóm SWT301

**Cập nhật nguồn IC/EC 16/12/2026.** Đã nhận [bộ tiêu chí gốc](ie_criteria.md), IC-Y từ 2020. Ô B3 của workbook ghi thiết kế Accuracy Flawfinder/Cppcheck trên 50 cặp trước/sau sửa, khác nhánh RQ CWE của tài liệu này. [Biên bản đối chiếu](ic-ec-source-note.md) ghi rõ phạm vi và việc cần xác nhận. Bảng 29 hàng đã trích chưa được coi là 29 bài đều đạt lại IC/EC gốc, ví dụ E14 năm 2019 cần xử lý theo IC-Y.

**Phiên bản** 0.2, ngày 15/12/2026, bản tổng hợp để nhóm và giảng viên rà. Workbook gốc bổ sung ngày 16/12/2026 ghi mã thẻ SP27-W3-07 và một thiết kế khác; chưa có hồ sơ phê duyệt chuyển sang nhánh CWE của bản này.

## 1. RQ từ các bản rq-check và PICO của nhánh CWE

Câu dưới do bản của Dương dẫn từ sheet README của `SLR_Flawfinder_BigVul.xlsx`, thuộc lịch sử nhánh RQ CWE. Workbook IC/EC gốc vừa nhận ghi thiết kế Accuracy khác tại B3. Giữ câu Dương đã dẫn làm provenance của bản rq-check, không dùng nó thay nguyên văn đề tài gốc trong workbook.

> Với Big-Vul (Fan et al., MSR 2020 CSV), subset of 100 functions with vul=1 and a CWE ID, fixed by commit id and CSV version, Flawfinder (default risk level), no AI used khác human baseline (làm trước khi xem AI) thế nào về tỷ lệ xuất hiện / tần suất (prevalence %) khi đánh giá 100 vulnerable C/C++ functions from Big-Vul and the Flawfinder warnings raised on them?

**RQ chuẩn hóa được đề xuất cho proposal.** Trong một mẫu cố định 100 hàm C/C++ có nhãn lỗ hổng và CWE từ Big-Vul, tỷ lệ từng CWE trong tập hàm mà Flawfinder chạy hợp lệ nhưng không phát cảnh báo chênh bao nhiêu điểm phần trăm so với tỷ lệ tương ứng trên toàn bộ cùng mẫu?

| Yếu tố | Định nghĩa dùng chung |
|---|---|
| P | Hàm C/C++ từ Big-Vul, lấy `func_before`, `vul=1`, có CWE hợp lệ. Chọn 100 hàm cho thiết kế chính và lưu phiên bản dữ liệu, CVE, commit, mã hàm cùng SHA-256. |
| I | Flawfinder 2.0.20 chạy trên mã hàm gốc, `--csv --minlevel=1`. Kết quả riêng cho chạy lỗi, chạy hợp lệ có cảnh báo, chạy hợp lệ 0 cảnh báo. |
| C | Tỷ lệ từng CWE trên toàn bộ cùng mẫu 100 hàm đã khóa. Khi có lỗi chạy còn tồn tại, trình bày thêm mốc trên phần chạy hợp lệ và giới hạn suy luận ở phần này. |
| O | Δ_g = 100 × (m_g/M − n_g/N) điểm phần trăm. N là toàn mẫu tham chiếu, M là tập 0 cảnh báo hợp lệ, n_g/m_g là số hàm có CWE g trong từng tập. |

Trong nhánh CWE, đổi C từ human baseline sang phân bố của chính mẫu là một đề xuất điều chỉnh. So với thiết kế Accuracy ở B3 workbook gốc, nhánh này còn khác P, C và O. Hồ sơ chưa có ngày thông báo hoặc xác nhận phê duyệt thay đổi. Cách gọi “nhãn lỗ hổng” trong báo cáo là nhãn công bố của dataset.

## 2. Bằng chứng làm nền, N = 29 paper

### Cổng P1–P5 theo ảnh hướng dẫn

| Cổng | Điều kiện của mẫu môn học | Kết quả trên bảng 29 bài |
|---|---|---|
| P1 | Ít nhất 12 paper included trong bảng gộp | Có 29 dòng DOI khác nhau đã trích, chưa chốt đủ tư cách INCLUDE theo IC/EC gốc. E14 năm 2019 không đạt IC-Y; cần rà các bài còn lại và tính lại tập included trước khi chấm cổng này. |
| P2 | Ít nhất 90% hàng có Tool/LLM | 29/29, 100%, đạt về độ đầy cột. |
| P3 | Ít nhất 50% hàng có kết quả số | 29/29 có kết quả số và vị trí bảng/hình/trang, đạt về độ đầy cột. |
| P4 | Ít nhất 50% hàng có hạn chế cụ thể | 25/29, 86,2%, đạt theo cách đếm thận trọng. E11, R0016, R0323 chưa có đoạn hạn chế xác minh. E04 đang là nhận xét so sánh công cụ, chưa dùng làm hạn chế tác giả tự nêu. |
| P5 | Metric có tên cụ thể | 29/29 có tên hoặc định nghĩa metric, đạt về độ đầy cột. |

Bản Dương dùng P1/P2/P5 cho cấu trúc, truy vết và điểm lọc. Các kiểm tra đó được giữ như phát hiện kiểm soát chất lượng bổ sung. Bản đã đưa lên main sửa 6 dòng thừa cột. Điểm lọc cũ chưa tái tính vì thiếu đầy đủ provenance cho số file cùng chứa từng bài. Các điểm đó được giữ làm lịch sử, còn ma trận hiện tại chấm lại từng yếu tố theo nội dung cùng thí nghiệm. Các sửa “cho khớp mã CIOP” mà chưa xác minh C/O được thay bằng đối chiếu trực tiếp.

Số 29 là tập trích xuất được chọn cho RBL-2. Inventory cũ ghi 227 hồ sơ, 69 hồ sơ có trích xuất, còn PRISMA cũ ghi 156 INCLUDE sau bỏ trùng. Chưa có bảng nối record_id của tất cả nguồn để hòa giải các mẫu số này. Proposal chỉ sử dụng 29 dòng làm nền và các ứng viên bổ sung dưới đây, đồng thời ghi rõ độ phủ bị giới hạn bởi cách chọn bảng.

### Đã đọc đủ sáu bản cá nhân

| Thành viên và bản nhận | Nội dung đưa vào tổng hợp | Điều chỉnh sau đối chiếu |
|---|---|---|
| [Dương](inputs/rq-check_duong.md) | Rà 29 bài, phát hiện lỗi cấu trúc và điểm cũ, nêu C trên thẻ còn là human baseline, đề xuất Fisher/Holm, quota và ngưỡng 15 điểm phần trăm. | Giữ phát hiện C và lỗi hiển thị. Chấm 0,5 không thay cho số yếu tố Có trong quy tắc tính mới. Chưa có căn cứ khóa quota, ngưỡng 15 hoặc bảng power của bản cá nhân. |
| [Như](inputs/rq-check_nhu.md) | Rà 45 lượt kết quả, 30 ID OpenAlex khác nhau, có giới hạn HTTP 429. Bổ sung Yılmaz & Baydoğan và phân biệt kết quả theo commit với theo hàm. | Giữ số lượt đúng phạm vi, không cộng thành paper included. Ứng viên Yılmaz & Baydoğan còn thiếu định danh DOI và bản PDF trong bộ nhận. |
| [Thuận](inputs/rq-check_thuan.md) | 56 INCLUDE, ma trận PICO, 11 câu trích đối chiếu PDF, ba bài năm 2026 và mini-pilot 10 hàm. | Sửa phần kết luận tuyệt đối về “chưa ai” thành kết luận giới hạn theo nguồn đã kiểm. |
| [Kha](inputs/rq-check_kha.md) | Đối chiếu 11 paper và tái tính dữ liệu PRI01, ghi rõ giới hạn của nhãn `classification=False`, cung cấp phân bố nền VulTeller. | Đã tải lại ba CSV PRI01 tại commit cố định và xác nhận số đếm, phân biệt dữ liệu tính lại với kết quả tác giả báo. |
| [Dần](inputs/RQ%20Check%20-dan.docx) | Nêu PRI01 là paper gần nhất, cùng RQ về CWE trên 100 hàm, yêu cầu chọn mẫu và kiểm định trước khi chạy. | Bản ghi “default risk level 0” được chuẩn hóa thành `--minlevel=1`, theo trợ giúp Flawfinder 2.0.20 và pilot hiện có. |
| [Dũng](inputs/rq-check_dung.md) | Rà R030/R269/R315 và ba bài mới, có trích hạn chế về nhãn và việc chỉ cần một cảnh báo trong phạm vi. | Giữ Big-Vul và Flawfinder là hai điều kiện riêng. R315 không được tính I vì chạy Suture/CodeQL-OOB. |

Tổng hợp không cộng số paper cá nhân để suy ra cỡ mẫu nhóm. E01/R0005, E07/R0182, E05/R030, R315/R0294 và SB-0129/R0500 là các cặp mã cùng một công trình. Bản đồ đầy đủ có tại [rq-evidence-map.md](rq-evidence-map.md).

## 3. Phản chứng tổng hợp mọi nguồn

Chỉ ghi Có khi yếu tố của RQ hiện tại được xác minh. Dấu ~ là gần hoặc khác đơn vị và dấu ? là chưa đủ bằng chứng. C/O cũ về Cppcheck và Accuracy không được cộng vào RQ prevalence CWE.

| Công trình và nguồn truy vết | P | I | C | O | Số Có và kết luận |
|---|---|---|---|---|---|
| R0500/VulTeller, Semantic Scholar + ACM + rà của Như | Có | Có | Không | Không | 2/4. Kết quả Flawfinder ở cấp dòng, thiếu số hàm 0 cảnh báo. |
| PRI01/Hinrichs (2025), IEEE của Dần + kiểm lại của Kha | Có | Có | ~ | ~ | 2/4 chắc chắn theo phép đo được tác giả báo. Có thể tái tính Δ theo nhãn phân loại âm tính từ artifact, còn thiếu bằng chứng status và số cảnh báo cho định nghĩa O. |
| S01/TaCCS-DFA (2026), tìm bổ sung của Thuận | Có | Có | Không | Không | 2/4. Bảng 6 và phụ lục C lần lượt có hiệu năng SAST và phân bố CWE dataset. |
| S02/Reading Between the Code Lines (2026), tìm bổ sung của Thuận | Có về nguồn | Có | Không | Không | Tối đa 2/4. Dùng nhánh Big-Vul của MADE-WIC, lọc SATD, so CWE từ chú thích và từ tool. |
| E01/R0005, Lipp (2022), ba nguồn | ~ | Có | Không | ~ | 1/4 chính xác, phát hiện theo vị trí/CWE trên benchmark khác. |
| E07/R0182, Charoenwet (2024), ba nguồn | ~ | Có | Không | ~ | 1/4 chính xác, kết quả theo commit. |
| R030/Khare và R269/DeepDFA, ACM + Google Scholar | Có | Không | Không | Không | Mỗi paper 1/4, dùng mô hình học trong thí nghiệm Big-Vul. |
| R315/BugLens, Google Scholar + Semantic Scholar | Không | Không | Không | Không | 0/4, bộ lọc cảnh báo Suture và CodeQL-OOB. |
| R0208, Semantic Scholar | ~ | Có | Không | ~ | 1/4 chính xác, loại lỗi bị bỏ sót trên Juliet. |
| Yılmaz & Baydoğan (2026), Như | Có theo bản cá nhân | Có theo bản cá nhân | ? | ~ | Tối đa 2/4 theo bản Như, cần đúng PDF để khóa đánh giá. |
| LineVul (2022), Kha | Có | Không | Không | ~ | 1/4, tỷ lệ phát hiện trên tập CWE khác thành phần CWE của tập 0 cảnh báo. |
| Belozerov (2026) và Zhao (2026), Kha | Không | Có | Không | Không | Mỗi paper 1/4, dữ liệu DevGPT và PrimeVul. |
| Fixed Detectors, Moving Code (2026), Dũng | Không | Không | Không | ~ | 0/4 chính xác, có phân tích lỗi chạy nhưng dùng các SAST khác. |
| Data and Context Matter và Beyond Accuracy (2026), Dũng | Có | Không | Không | Không | Mỗi paper 1/4, cung cấp nền về dữ liệu và nhãn. |
| Mind the Gap/R0270, nhiều nguồn | Không | ~ | Không | ~ | 0/4 chính xác, kiểm độ phủ checker theo CWE. |

**Nhãn tính mới của nhóm được đề xuất là new trong phạm vi đã tìm theo quy tắc đếm yếu tố của RBL-2.** Mức khớp xác minh cao nhất là 2/4. Bản Dần ghi extension, bản Thuận/Kha/Dũng đề xuất new và bản Như còn để tạm. Giá trị “Tính mới” trên thẻ gốc chưa xác minh. Kết luận học thuật cần ghi hẹp vì PRI01 đã có phần lớn dữ liệu để tái tính một phiên bản gần RQ.

**Paper gần nhất là Impact of Identifier Normalization on Vulnerability Detection Techniques, Hinrichs, Diercks và Scandariato (2025), khớp chắc chắn 2/4.** Tái tính độc lập ba CSV gốc tại commit `b03006eae5c5862798334155330170f9980a9b17` xác nhận N=2.201, phân loại dương tính 328, phân loại âm tính 1.873. CWE-119 có 287 trong toàn mẫu và 216 trong tập âm tính, Δ=-1,5072 điểm phần trăm. CWE-399 có 219 và 205, Δ=+0,9950. Đây là kết quả tính lại từ artifact. Các cột CSV là `num`, `functionSource`, `cwe`, `vul`, `classification`, chưa có trường exit code, trạng thái parse hay số cảnh báo. [Artifact cố định](https://github.com/tuhh-softsec/Impact-of-Identifier-Normalization-on-Vulnerability-Detection-Techniques/tree/b03006eae5c5862798334155330170f9980a9b17/sast)

| Yếu tố | Paper gần nhất, PRI01 | RQ nhóm | Khác ở đâu, căn cứ |
|---|---|---|---|
| P | Hàm Big-Vul của FFmpeg, QEMU, Linux, có nhãn và CWE, 2.201 hàm dương trong bảng Flawfinder gốc. | 100 hàm Big-Vul có nhãn dương và CWE, khóa bản dữ liệu, CVE/commit và hash. | Cùng nguồn và đơn vị. Cỡ mẫu khác được xem là phạm vi tái lập. |
| I | Chạy Flawfinder, so tên định danh gốc với bản chuẩn hóa. | Flawfinder 2.0.20, minlevel=1, mã hàm gốc, log từng lượt. | Cùng công cụ. Proposal ghi đầy đủ cấu hình và điều kiện chạy hợp lệ. |
| C | Công trình so đầu vào gốc/chuẩn hóa. Artifact cho phép dựng mốc CWE của toàn mẫu. | Tỷ lệ CWE của cùng mẫu 100 hàm. | Mốc có thể tính lại, cần thừa nhận tiền lệ này khi viết đóng góp. |
| O | F1 và nhãn phân loại từng hàm. Nhãn âm tính chưa kèm xác nhận status và 0 cảnh báo. | Δ theo CWE trên tập hợp lệ 0 cảnh báo, cùng số lượt lỗi và số cảnh báo. | Phần cần đo trực tiếp là trạng thái chạy, ngưỡng, quy tắc gán cảnh báo và tác động đến Δ. |

Ba nguồn gần đây ưu tiên khi so RQ là TaCCS-DFA, Reading Between the Code Lines và nghiên cứu Zhao trên PrimeVul. Các ứng viên mới do Như và Dũng nêu vẫn được giữ trong ma trận, với trạng thái xác minh tương ứng. Nhật ký truy vấn và lý do chọn/loại nằm trong sáu bản đầu vào, chưa nhập các lượt phản chứng vào PRISMA.

Nếu xác nhận được `classification=False` của PRI01 luôn là lượt chạy hợp lệ có 0 cảnh báo với cùng cấu hình, phải đánh giá lại C/O và chuyển phần này sang hướng tái hiện hoặc mở rộng có lý do. Proposal không dùng phát biểu “lần đầu chạy Flawfinder trên Big-Vul” hoặc “lần đầu có thể tính phân bố CWE”.

## 4. Khả thi của từng gap đang cân nhắc

Bốn gap được đề xuất là A, phép đo Δ có log truy vết; B, độ tin cậy nhãn; C, độ ổn định theo quy mô mẫu; D, độ nhạy theo ngưỡng cảnh báo. Mỗi gap có RQ, PICO, lý do và lợi ích trong [bản đề xuất bốn gap](gap-proposals.md). Bảng A/B dưới đây giữ phần đã chấm, tiếp theo là bảng C/D. Ký hiệu chấm là ✅ có căn cứ, ⚠️ cần xử lý, ❌ cần downscope theo nguồn lực hiện có.

### Phần A. RQ kiểm định được không

| Tiêu chí | Gap A | Chấm | Gap B | Chấm |
|---|---|---|---|---|
| Metric O, công thức, công cụ tính | Δ_g=100(m_g/M−n_g/N), số lượt lỗi và tỷ lệ 0 cảnh báo. Python đếm log CSV, xuất n_g, m_g, N, M. | ✅ | Tỷ lệ nhãn xác minh được và thay đổi Δ sau audit, Python tính từ phiếu hai người chấm. | ✅ |
| Đối tượng so sánh C, ghép cặp hay không | Mốc toàn mẫu và tập con của chính mẫu. Fisher dùng bảng nhóm g/ngoài g × 0 cảnh báo/có cảnh báo trên các lượt hợp lệ, mỗi hàm xuất hiện một lần. | ✅ | So cùng hàm trước/sau xác minh nhãn, dữ liệu ghép cặp. | ✅ |
| H0/H1, đại lượng, số phía, kiểm định | H0_g: odds có 0 cảnh báo ở g bằng ngoài g, OR=1. H1_g: OR khác 1, Fisher exact hai phía, Holm cho tối đa bốn CWE được chọn trước khi chạy. Kiểm định thăm dò. | ✅ | Tính tỷ lệ audit trực tiếp. Muốn kiểm tỷ lệ sai nhãn cần định nghĩa chuẩn đúng và ngưỡng chất lượng trước khi chấm. | ⚠️ |
| Ngưỡng/chênh quan tâm, Case và nguồn | Case 3. Pilot 10 hàm cho Δ_CWE119=+10 điểm phần trăm. Đề xuất θ=10 điểm phần trăm làm mốc đọc độ nhạy, xét thêm 5 và 15. Đây là lựa chọn dự thảo để phê duyệt, chưa có xác nhận lợi ích thực tiễn. | ⚠️ | Chưa có ngưỡng sai nhãn chấp nhận được hoặc chuẩn chuyên gia độc lập cho toàn bộ 100 ca. | ⚠️ |
| N có/N cần và pilot tách riêng | N chính dự kiến 100, chưa chọn. Pilot riêng 10 hàm, không đưa vào mẫu chính. Power exact ở kịch bản giả định N100, nhóm20, p0=.5→p1=.8 là .703 chưa chỉnh và .462 ở α=.0125. N200, nhóm40 đạt .846 ở α=.0125. Chọn N100 cho mô tả, giữ kiểm định thăm dò. | ⚠️ | 100 ca × 2 người, chưa có audit độc lập. Chưa có p0/p1 làm căn cứ tính N cho kiểm định chất lượng nhãn. | ⚠️ |

[Script tính power](validation-support/power_calculation.py) và [tham số, kết quả](validation-support/power-assumptions.json) được lưu để kiểm tra lại. Power ở đây được tính lại bằng duyệt xác suất nhị thức của các bảng 2×2 và Fisher exact hai phía, không lấy bảng power chưa kèm script của bản Dương. Các p0/p1 là giả định lập kế hoạch. α=.0125 là mốc Bonferroni bảo thủ cho bốn kiểm định, không phải mô phỏng chính xác thủ tục Holm. Với tỷ lệ 0 cảnh báo cao .8→.95 và nhóm20/N100, power tại α=.0125 chỉ khoảng .087. Không suy ra N100 đủ power từ quy tắc mỗi CWE có 5 hoặc 10 ca.

### Phần B. Đủ nguồn lực không

| Tiêu chí | Gap A, số của nhóm | Chấm | Gap B, số của nhóm | Chấm |
|---|---|---|---|---|
| Dataset | Có mô tả dữ liệu và 10 hàm pilot. Cần tải, khóa snapshot và manifest 100 hàm, loại hash trùng và CVE trùng. | ⚠️ | Cần cùng 100 hàm và đầy đủ CVE, commit, bản vá, ngữ cảnh. Chưa xác nhận đủ cho mọi ca. | ⚠️ |
| API/Tool | Flawfinder 2.0.20 đã chạy trên máy. Chi phí API model trong pilot bằng 0. | ✅ | Cùng công cụ và dữ liệu công khai, chưa có chi phí dịch vụ phát sinh. | ✅ |
| Tính toán | CPU, 10 tiến trình mất tổng 1,64 giây. Chưa đo lượt chính 100 hàm. | ✅ | Không cần GPU để lưu và so nhãn, khối lượng chính là con người đọc mã. | ✅ |
| Ground truth | Dùng nhãn `vul` và CWE công bố, báo rủi ro nhãn. Rà chéo 20/100 ca để ghi nghi vấn, chưa nhận đây là nhãn chuyên gia hoàn chỉnh. | ⚠️ | Giả định 10 phút/ca/người, 100×2×10=2.000 phút≈33,3 giờ. Chưa có chuẩn chuyên gia cho kết luận chắc chắn. | ❌ |
| Đối chứng do người làm | Mốc CWE lấy từ dữ liệu có sẵn, không tạo human baseline mới. | ✅ | Hai đánh giá độc lập cùng ca, cần xử lý bất đồng. | ⚠️ |
| Code base | Có lệnh CLI và script pilot. Cần script chính xuất manifest, log, bảng đếm và kiểm tra mẫu số. | ⚠️ | Có thể dùng script đếm chung, biểu mẫu audit cần xây thêm. | ⚠️ |
| Kỹ năng | Đã có lượt chạy thật và tái tính CSV PRI01. Gán nhiều nhãn CWE cần quy tắc chung. | ✅ | Chưa có bằng chứng cả nhóm đủ năng lực kiểm chứng lỗi đích của 100 hàm trong thời gian dự kiến. | ⚠️ |
| Thời gian | Dự toán 17 giờ công, hai tuần thực hiện với ba ngày dự phòng. Chưa phải số giờ đã đo. | ⚠️ | Riêng audit đã ước 33,3 giờ, chưa gồm công cụ, phân tích, viết. | ❌ |

**Đếm.** A có Phần A **0 ❌ / 2 ⚠️**, Phần B **0 ❌ / 4 ⚠️**. B có Phần A **0 ❌ / 3 ⚠️**, Phần B **2 ❌ / 4 ⚠️**. A thuộc mức rủi ro cao có kế hoạch xử lý. B cần downscope.

**Gap chọn là A.** A trả lời trực tiếp RQ đang dùng, có tool chạy thật, có dữ liệu công khai và có mốc C tính được bằng code. B có ý nghĩa nhưng cần nhiều giờ kiểm chứng chuyên sâu và có nguy cơ tiêu tốn phần lớn thời gian đề tài. Chuyển B thành kiểm tra nghi vấn trên 20 ca của A, giữ các ca chưa kết luận ở trạng thái chưa rõ.

Xử lý từng ⚠️ của A trước khi chạy chính thức được đưa vào proposal. Hai mục Phần A là phê duyệt θ dự thảo kèm độ nhạy 5/10/15 và giữ phân tích chính ở mức mô tả với N100. Bốn mục Phần B là khóa snapshot/manifest trước khi chạy, tạo phiếu kiểm nhãn 20 ca độc lập, hoàn thiện script log ba trạng thái, và chốt dự toán 17 giờ với ba ngày dự phòng. Mỗi việc phải có kết quả ghi trong nhật ký, không chuyển thành dấu đạt khi mới lập kế hoạch.

### Phần A bổ sung. Khả năng đo và kiểm định của C/D

| Tiêu chí | Gap C | Chấm | Gap D | Chấm |
|---|---|---|---|---|
| Metric O, công thức, công cụ tính | E_g,s=Q95 của trị tuyệt đối Δ_g,sub−Δ_g,100, tỷ lệ đổi dấu và số mẫu con không ước lượng được. Python lấy 1.000 mẫu con ở mỗi cỡ 25/50. | ✅ | Q_g,t=Δ_g,t−Δ_g,1 và tỷ lệ hàm đổi trạng thái. Python ghép đúng function_id giữa các mức 0/1/3. | ✅ |
| Đối tượng so sánh C, ghép cặp hay không | Mẫu con so cùng pool 100 và cùng log cố định, quan hệ lồng nhau. Báo phân vị ổn định của pool. | ✅ | Ghép cặp cùng hàm qua ba mức lọc, mốc chính mức 1, giữ cùng mã và phiên bản tool. | ✅ |
| H0/H1, đại lượng, số phía, kiểm định | Tiêu chí dự thảo H0: E_g,s≤10 điểm phần trăm, H1: E_g,s>10. Phân tích ổn định có điều kiện trong pool, cần rà tiêu chí trước khi dùng cho suy luận ngoài pool. | ⚠️ | H0_g,t: Q_g,t=0; H1 hai phía: Q_g,t khác 0. Đề xuất bootstrap ghép cặp 10.000 lượt để báo CI 95% của Q, cần rà giả định phụ thuộc và tính suy biến khi M=0. | ⚠️ |
| Ngưỡng/chênh quan tâm, Case và nguồn | Dùng mốc 10 điểm phần trăm kế thừa đề xuất Case 3 của A, xét 5/15. Chưa có chuẩn ổn định được phê duyệt cho E. | ⚠️ | Đề xuất xét trị tuyệt đối Q tại các mốc 5/10/15 điểm phần trăm. Mốc 10 kế thừa Case 3 của A, chưa có pilot nhiều mức để xác nhận. | ⚠️ |
| N có/N cần và pilot tách riêng | Pool chính dự kiến 100, cỡ mẫu con 25/50/100. 1.000 lượt lấy mẫu không hoàn lại trên cùng pool dùng cho mô tả. Chưa có căn cứ tính N cần cho khả năng khái quát toàn Big-Vul. | ⚠️ | N dự kiến 100 hàm ghép cặp, 300 lượt quét ở ba mức. Pilot mới có 10 hàm mức 1, chưa có phương sai Q hoặc số chuyển trạng thái để tính N cần. | ⚠️ |

### Phần B bổ sung. Nguồn lực cho C/D

| Tiêu chí | Gap C, số dự kiến | Chấm | Gap D, số dự kiến | Chấm |
|---|---|---|---|---|
| Dataset | Dùng lại pool 100 của A sau khi khóa manifest, hiện chưa chọn đủ. | ⚠️ | Dùng cùng 100 hàm qua các mức, hiện chưa khóa manifest. | ⚠️ |
| API/Tool | Dùng log sẵn của Flawfinder, không gọi API model. | ✅ | Flawfinder 2.0.20 đã có, các mức lọc là tùy chọn CLI. | ✅ |
| Tính toán | Khoảng 2.000 mẫu con từ mốc 100, phép đếm trên CPU, chưa cần quét lại tool. | ✅ | 300 lượt quét CPU, ghi thời gian thực tế khi chạy. | ✅ |
| Ground truth | Kế thừa nhãn công bố và audit nghi vấn 20 ca, cần thống nhất cách xử lý nhiều CWE. | ⚠️ | Kế thừa cùng nhãn, audit 20 ca như A. | ⚠️ |
| Đối chứng do người làm | Mốc là cùng pool 100 và log đã có. | ✅ | Mốc là mức 1 trên cùng hàm, không tạo nhãn con người mới. | ✅ |
| Code base | Cần viết lấy mẫu con, kiểm tử số/mẫu số và trường hợp không ước lượng được. | ⚠️ | Cần runner ba mức và ghép log theo hash/function_id. | ⚠️ |
| Kỹ năng | Cần người rà cách đọc phân vị, tỷ lệ đổi dấu và giới hạn của pool nhỏ. | ⚠️ | Lượt pilot đã xác nhận CLI mức 1 chạy được, cần đối chiếu đầu ra các mức khi triển khai. | ✅ |
| Thời gian | Dự toán thêm 3 giờ phân tích so với nền A, tổng khoảng 20 giờ nếu chọn C làm hướng chính. | ⚠️ | Dự toán 19 giờ nếu chọn D làm chính. Phần độ nhạy cơ bản của A nằm trong 17 giờ hiện có. | ⚠️ |

**Tổng hợp bốn lựa chọn.**

| Gap | Phần A, ❌ / ⚠️ | Phần B, ❌ / ⚠️ | Kết luận |
|---|---|---|---|
| A | 0 / 2 | 0 / 4 | Rủi ro cao có kế hoạch, đề xuất làm chính. |
| B | 0 / 3 | 2 / 4 | Downscope audit 100 còn 20 ca kiểm nghi vấn. |
| C | 0 / 3 | 0 / 5 | Rủi ro cao, có thể làm mô tả độ ổn định trên pool. |
| D | 0 / 3 | 0 / 4 | Rủi ro cao, có thể làm kiểm độ nhạy cấu hình. |

Các phương pháp C/D là đề xuất thiết kế, chưa có kết quả thực nghiệm. Cần khóa quy tắc lấy mẫu lại, ngưỡng, cách xử lý M=0 và kế hoạch suy luận trước khi chạy chính thức. [Tài liệu bootstrap ghép cặp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)

## 5. Gap mà RQ lấp, kết quả Bước 2

**Gap RQ ban đầu được giữ nguyên từ bản đã có trước khi tổng hợp sáu nguồn.** “Chưa thấy paper nào đo phân bố nhóm CWE của các hàm C/C++ mà Flawfinder bỏ sót trên Big-Vul rồi đối chiếu với phân bố CWE của toàn bộ mẫu.” Loại ban đầu theo nội dung là GAP-C, cùng khía cạnh GAP-M. Thời điểm ghi trước khi đếm do hồ sơ cũ cung cấp, chưa có nhật ký độc lập để chứng nhận.

### Hạn chế gộp và phần đã được giải quyết

Đếm trên **29 bài của bảng gộp**. Một bài có thể nêu nhiều hạn chế nên tổng các hàng được phép vượt 29. Đếm riêng số paper và số nhóm tác giả. Nguồn mới ngoài 29 bài dùng để kiểm tra phản chứng và phần đã giải quyết, không cộng âm thầm vào mẫu số.

| Hạn chế | Paper nêu | Paper đã giải quyết | Còn lại | Mạnh/yếu | Loại |
|---|---|---|---|---|---|
| A, thiếu cách quan sát CWE trong tập 0 cảnh báo có log chạy hợp lệ để so cùng mẫu | R0208 nêu các loại lỗi bị bỏ sót, E01/E07 là nền gián tiếp. 0/29 bài tự nêu đúng nguyên văn khoảng trống tổ hợp C/O này. | PRI01 đã cho dữ liệu tính được Δ theo nhãn phân loại âm tính. VulTeller có nhãn CWE của tập test, thiếu kết quả Flawfinder từng hàm trong dữ liệu đã rà. | Độ truy vết trạng thái chạy, số cảnh báo, ngưỡng và quy tắc gán cảnh báo trong phép đo cụ thể của nhóm. | Gap A yếu về mức được tác giả tự nêu, giữ như giả định thực nghiệm có phạm vi. | GAP-M, hỗ trợ GAP-C |
| B, nhãn và cách dựng dữ liệu có thể gây lệch phép đánh giá | R269, R0478, R0500, R0076, 4/29 paper, 4 nhóm tác giả, đều được bảng chấm Cao. R0500 nói rõ nhãn dòng suy từ bản vá. | DeepVulMatch thêm D2A, các paper nêu biện pháp giảm rủi ro. Beyond Accuracy kiểm toán nhãn ở bài toán học máy. | Chưa có audit độc lập đầy đủ cho nhãn lỗi đích của 100 hàm dự kiến. | Gap B mạnh về chủ đề chất lượng dữ liệu, suy luận tới mẫu 100 còn cần kiểm. | GAP-D |
| C, ít mẫu hoặc mất cân bằng ở từng CWE | R0015, R0301, R0059, 3/29 paper, 2 nhóm tác giả vì hai bài Pereira cùng nhóm. Ba paper được chấm Cao. | Các paper tăng dữ liệu, lấy mẫu hoặc kiểm chéo, chưa chứng minh bao phủ mọi CWE hiếm của mẫu nhóm. | Tỷ lệ theo CWE có thể rất nhạy với một vài hàm. | Yếu theo quy tắc đếm nhóm tác giả, dùng làm giới hạn thiết kế. | GAP-D |
| D, cấu hình, ánh xạ và điều kiện gán cảnh báo ảnh hưởng diễn giải | E01, E07, R0204, 3/29 paper, 3 nhóm tác giả được chấm Cao. E01 nêu ánh xạ cho Infer/CodeChecker, không phải riêng Flawfinder. | E07 khóa rule mặc định, Croft điều chỉnh cấu hình, PRI01 có phân loại từng hàm. S02 nêu rủi ro cấu hình trong phần hạn chế. | Độ nhạy của Δ trong giao thức nhóm theo mức lọc và cách gán cảnh báo. | Mạnh cho vấn đề đo chung, chưa chứng minh phần còn lại là gap mới mạnh. | GAP-M |

**Gap RQ ban đầu rơi vào trường hợp khớp gap yếu và một phần đã có dữ liệu giải quyết gần đúng.** Bỏ phát biểu rộng rằng chưa có nghiên cứu Flawfinder × Big-Vul hoặc chưa có dữ liệu để tính Δ. Giữ hẹp phép đo trực tiếp của trạng thái chạy và cảnh báo khi viết gap A. Cỡ mẫu 100 riêng lẻ chưa tạo căn cứ tính mới.

### Phát biểu gap và lý do chọn

**Gap A, GAP-M hỗ trợ GAP-C.** Trong 29 paper đã xem xét, R0208 nêu việc các loại lỗi còn bị bỏ sót, E01 và E07 cung cấp nền về vị trí/CWE và điều kiện phát hiện. PRI01 ngoài bảng gộp cho phép tính lại Δ từ phân loại âm tính. Trong các bằng chứng đã kiểm, chưa xác nhận phép đo Δ theo nhãn CWE với đủ trạng thái chạy hợp lệ, 0 cảnh báo và cấu hình cố định trên mẫu hàm nhóm dự kiến. Đây là khoảng trống kiểm chứng thực nghiệm có phạm vi hẹp. RQ lấp A giữ P/I và đo C/O bằng số đếm, mẫu số và Δ. So với gap ban đầu, đề xuất thu hẹp phần chưa biết vào chất lượng và khả năng tái lập phép đo.

**Vì sao chọn A làm gap chính.** A bám câu hỏi mà sáu thành viên đang đối chiếu, đồng thời bổ sung thông tin về trạng thái chạy mà CSV PRI01 chưa lưu. Công cụ đã chạy được trên máy và phép tính không cần API trả phí. Người review mã có thể dùng thành phần CWE trong tập 0 cảnh báo để xác định phạm vi cần rà bổ sung. Nếu Δ dương lớn và ổn định qua kiểm độ nhạy, nhóm có căn cứ ưu tiên rà CWE đó trong đúng mẫu nghiên cứu. Nếu Δ nhỏ, không ổn định hoặc khoảng bất định rộng, người đọc biết dữ liệu chưa đủ để ưu tiên riêng CWE đó.

**Gap B, GAP-D.** Trong 29 paper, 4 paper thuộc 4 nhóm tác giả gồm R269, R0478, R0500 và R0076 nêu rủi ro nhãn hoặc dữ liệu. Chưa có kiểm chứng độc lập đầy đủ nhãn lỗi đích của mẫu 100 hàm chưa được chọn. RQ nháp cho B là “Trong 100 hàm dự kiến, bao nhiêu nhãn lỗi đích có đủ căn cứ từ CVE/patch và Δ thay đổi bao nhiêu khi chỉ dùng ca xác minh được?”. So với RQ ban đầu, B thêm bước thẩm tra nhãn trước khi so phân bố.

**Vì sao cân nhắc B nhưng downscope.** Nhãn quyết định việc gọi một hàm là có lỗ hổng, vì vậy sai nhãn có thể làm phép đếm 0 cảnh báo bị hiểu sai. Audit đầy đủ dự kiến 33,3 giờ và còn thiếu chuẩn chuyên gia. Giữ B ở mức kiểm 20 ca để làm rõ nghi vấn và báo độ nhạy. Nếu nhiều ca thiếu căn cứ, ưu tiên trình bày giới hạn nhãn. Nếu ít ca đáng ngờ và Δ ổn định, nhóm có thêm thông tin về độ bền của kết quả trong phạm vi audit.

**Gap C, GAP-D.** Trong 29 paper, R0015, R0301 và R0059 nêu ít mẫu hoặc mất cân bằng theo CWE. Hai bài Pereira cùng nhóm, nên đây là hai nhóm tác giả. Phần đề xuất là đo độ ổn định của Δ khi thay số hàm từ cùng pool, có bằng chứng nền yếu theo quy tắc môn. **RQ C** là “Trên cùng pool 100 hàm Big-Vul, Δ của từng CWE thay đổi và đổi dấu bao nhiêu ở các mẫu con 25/50 hàm so với mốc 100?”. P là pool cố định, I là lấy mẫu con trên log giữ nguyên, C là mốc 100, O là phân vị độ lệch E_g,s và tỷ lệ đổi dấu.

**Lý do chọn C vào danh sách.** C kiểm tra xem một kết luận CWE có phụ thuộc vào vài hàm hay không, dùng được log của A và có giá trị khi quyết định tăng mẫu. Nếu E lớn hoặc hay đổi dấu, nhóm biết cần thêm dữ liệu trước khi diễn giải sâu. Nếu ổn định, báo kết quả có điều kiện trong pool đã xem. So với RQ ban đầu, C chuyển trọng tâm từ mức Δ sang độ ổn định khi đổi quy mô mẫu.

**Gap D, GAP-M.** Trong 29 paper, E01, E07 và R0204 nêu cấu hình hoặc ánh xạ ảnh hưởng phép đánh giá, ba nhóm tác giả. Các vấn đề chung đã có biện pháp xử lý trong từng paper, còn mức thay đổi Δ theo ngưỡng Flawfinder trên cùng hàm là phần đề xuất cần kiểm chứng thêm. **RQ D** là “Trên cùng 100 hàm Big-Vul, tập 0 cảnh báo và Δ theo CWE thay đổi bao nhiêu khi dùng minlevel=0 hoặc 3 so với 1?”. P là cùng hàm, I là ba mức lọc, C là cấu hình mức 1 ghép đúng từng hàm, O là tỷ lệ đổi trạng thái và Q_g,t=Δ_g,t−Δ_g,1.

**Lý do chọn D vào danh sách.** D kiểm tra tính phụ thuộc cấu hình của kết luận, cần ít công sức tạo dữ liệu mới vì dùng chung manifest và nhãn. Nếu Q lớn, người dùng biết phải gắn kết quả với mức lọc. Nếu Q nhỏ, người tái lập có bằng chứng ổn định trong các mức đã khảo sát. So với RQ ban đầu, D thêm đối chứng cấu hình và đo độ nhạy của Δ.

**Bốn gap đã đề xuất** là A về phép đo có log, B về nhãn, C về độ ổn định quy mô và D về cấu hình. [Bản riêng từng gap](gap-proposals.md) ghi đầy đủ phát biểu, RQ, PICO, lý do, lợi ích và phần còn chưa xác minh. A được chọn làm câu hỏi chính của proposal hiện tại, các lựa chọn còn lại có thể được nhóm phê duyệt thành hướng chính hoặc phân tích bổ trợ.


**Vì sao gap còn trống.** Từ sáu bản cá nhân, chưa xác định được nguyên nhân. Có nghiên cứu đo các đầu ra khác như F1 cấp dòng, commit nhận cảnh báo và phân loại tên định danh. Các lượt tìm kết quả âm của Kha, Thuận và Dũng chưa xác minh bài đã thử đúng phép đo hiện tại rồi báo không hiệu quả. Sự thiếu báo cáo có thể do mục tiêu nghiên cứu và chi phí truy vết, còn giả thuyết “chưa ai để ý” chưa có chứng cứ. Ghi kết luận giới hạn này trong proposal.

Theo định nghĩa của môn, GAP-T là công cụ/kỹ thuật chưa được thử, GAP-M là khía cạnh chưa được đo, GAP-D là domain/quy mô dữ liệu thiếu và GAP-C là đối chứng chưa được so. Vì vậy C ở đây là comparison. Nhãn D trong mục 2.6 bản Dương dùng hệ phân loại khác, được chuẩn hóa theo định nghĩa môn ở bản nhóm này.

## 6. Quyết định

**Giữ câu hỏi về prevalence CWE và đề xuất sửa vế C trên thẻ thành phân bố của cùng mẫu.** Đã đề xuất đủ bốn gap A/B/C/D. Chọn A làm nội dung chính, B dưới dạng audit nghi vấn 20 ca, C làm đánh giá ổn định mẫu nếu đủ nguồn lực và D làm độ nhạy cấu hình. Mọi phần mở rộng cần được nhóm chốt trước khi chạy. Proposal dùng N100 để mô tả, kiểm định Fisher/Holm ở mức thăm dò. Giữ ngưỡng 10 điểm phần trăm ở trạng thái đề xuất Case 3, có phân tích độ nhạy 5/10/15.

Chưa có bằng chứng giảng viên đã phê duyệt sửa C, nhãn tính mới hoặc ngưỡng. Ngày đã báo giảng viên chưa có trong hồ sơ. Nhóm cần xác nhận bản thẻ gốc và trình bản proposal này trước khi khóa RQ, metric và threshold. Khi đó cập nhật ngày phê duyệt và mọi sửa đổi có lý do theo amendment.

Các bản nguồn được giữ nguyên ở `inputs/`. Bản tổng hợp không sửa lời của từng thành viên. Chi tiết thiết kế chuyển sang [proposal.md](proposal.md). Số đếm PRI01 được kiểm lại từ artifact, số liệu pilot thuộc lượt chạy 10 hàm của Thuận, các thông số nguồn lực còn lại là dự toán.
