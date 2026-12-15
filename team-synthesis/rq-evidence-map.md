# Bản đồ bằng chứng (RQ evidence map)

Căn cứ: 29 bài trong `evidence-table-merged.md`, cột Gần RQ. Ô "Còn thiếu" ghi theo dữ liệu hiện có, chưa kiểm lại toàn văn.

> RQ dưới đây tôi suy ra từ các bảng thành viên, cần xác nhận lại: *các hàm C/C++ trong Big-Vul mà Flawfinder bỏ sót (FN) có phân bố nhóm CWE khác với toàn bộ mẫu hay không.*

## Bản đồ yếu tố

| Yếu tố | Giá trị trong RQ | Paper làm nền (từ bảng gộp) | Còn thiếu / cần kiểm |
|---|---|---|---|
| P · dataset | Hàm C/C++ có nhãn lỗ hổng từ Big-Vul, mẫu 100 hàm | 18 bài có P. Dùng trực tiếp Big-Vul: E05/R030, R269, R0500, R0478, R0016, R0506 | Bài dùng Big-Vul nhưng không phải mẫu 100 hàm; cần xem cỡ mẫu và cách chọn mẫu từng bài |
| I · can thiệp | Flawfinder (SAST) | 19 bài có I. Có chạy hoặc đề cập Flawfinder: E01/R0005, E07/R0182, E05/R030, R0204, R0500, R0015, E14, R0076, R0150, E11, E16, E19, R0208, R0270, R0301, E04, R0323 | Nhiều bài chỉ nhắc Flawfinder ở phần related work hoặc đối chứng; cần tách bài chạy Flawfinder thật |
| C · đối chứng | Phân bố CWE của nhóm FN so với toàn bộ mẫu | 7 bài có C: E01/R0005, E07/R0182, R0204, R0500, R0208, R0270, R0323 | **Yếu tố mỏng nhất.** Các bài đã đọc kỹ (E01, R030, R269, R315) đều ghi chưa có so sánh phân bố CWE của FN với tập gốc; cần tìm bài thật sự làm việc này |
| O · thước đo | FN / recall và phân bố nhóm CWE của FN | 16 bài có O (FN/recall phổ biến); có CWE: E01, E07, E05, R0204, R0208, R0270, R0059 | Ít bài báo cáo recall **theo CWE** cho Flawfinder; cần kiểm thước đo trong từng bài. Nguồn ngưỡng dự kiến (Case 1/2/3): chưa xác định |

## Ma trận P/I/C/O

| Paper | P | I | C | O | Số yếu tố | Ứng viên phản chứng |
|---|:-:|:-:|:-:|:-:|:-:|---|
| E01/R0005 — An empirical study on the effectiveness of stati | ✓ | ✓ | ✓ | ✓ | 4/4 | có |
| E07/R0182 — An Empirical Study of Static Analysis Tools for  | ✓ | ✓ | ✓ | ✓ | 4/4 | có |
| E05/R030 — Understanding the Effectiveness of Large Languag | ✓ | ✓ |  | ✓ | 3/4 | có |
| E10/R0096 — VulWeaver | ✓ |  |  | ✓ | 2/4 |  |
| R0294/R315 — Towards More Accurate Static Analysis for Taint- |  | ✓ |  | ✓ | 2/4 |  |
| R0204 — An Empirical Study of Rule-Based and Learning-Ba |  | ✓ | ✓ | ✓ | 3/4 | có |
| R269 — Dataflow Analysis-Inspired Deep Learning for Eff | ✓ | ✓ |  | ✓ | 3/4 | có |
| E08/R0079 — LLM-based Vulnerability Detection at Project Sca | ✓ |  |  |  | 1/4 |  |
| R0500 — Learning to Locate and Describe Vulnerabilities | ✓ | ✓ | ✓ |  | 3/4 | có |
| R0015 — A Software Vulnerability Dataset of Large Open S |  | ✓ |  | ✓ | 2/4 |  |
| E14 — An empirical study of security warnings from sta | ✓ | ✓ |  |  | 2/4 |  |
| R0076 — BGNN4VD |  | ✓ |  | ✓ | 2/4 |  |
| R0150 — Green Fuzzing |  | ✓ |  | ✓ | 2/4 |  |
| R0478 — DeepVulMatch | ✓ |  |  | ✓ | 2/4 |  |
| E11 — iDetect for vulnerability detection in internet  | ✓ | ✓ |  |  | 2/4 |  |
| E16 — Evaluating State-of-the-Art Free and Open Source | ✓ | ✓ |  |  | 2/4 |  |
| E19 — Analysis of Security Vulnerabilities in S-100-Ba | ✓ | ✓ |  |  | 2/4 |  |
| R0208 — A Comparative Study of Static Code Analysis tool |  | ✓ | ✓ |  | 2/4 |  |
| R0270 — Mind the Gap |  | ✓ | ✓ |  | 2/4 |  |
| R0301 — Machine Learning to Combine Static Analysis Aler |  | ✓ |  | ✓ | 2/4 |  |
| E02 — GLICE | ✓ |  |  |  | 1/4 |  |
| E03 — MultiGLICE | ✓ |  |  |  | 1/4 |  |
| E04 — CVDF | ✓ | ✓ |  |  | 2/4 |  |
| R0016 — Tri-Color Guard | ✓ |  |  | ✓ | 2/4 |  |
| R0059 — Multi-class vulnerability prediction using value |  |  |  | ✓ | 1/4 |  |
| R0222 — BayesPDGImVD |  |  |  | ✓ | 1/4 |  |
| R0323 — OVER |  | ✓ | ✓ |  | 2/4 |  |
| R0492 — Outside the Comfort Zone | ✓ |  |  | ✓ | 2/4 |  |
| R0506 — LineVD | ✓ |  |  |  | 1/4 |  |
| **Số paper làm nền** | **18** | **19** | **7** | **16** | | |

## Ứng viên phản chứng (Gần RQ ≥ 3 yếu tố)

Các bài đủ 3/4 yếu tố trở lên, cần kiểm tra bằng RBL-2 vì có thể mâu thuẫn hoặc làm yếu kết luận. Cột nguồn ghi nơi bài được tìm ra.

| Paper | Yếu tố | Nguồn tìm ra | Người phụ trách |
|---|---|---|---|
| E01/R0005 — An empirical study on the effectiveness of stati | CIOP (4/4) | OpenAlex + Semantic Scholar | [chưa phân công] |
| E07/R0182 — An Empirical Study of Static Analysis Tools for  | CIOP (4/4) | OpenAlex + Semantic Scholar | [chưa phân công] |
| E05/R030 — Understanding the Effectiveness of Large Languag | IOP (3/4) | OpenAlex + Google Scholar | [chưa phân công] |
| R0204 — An Empirical Study of Rule-Based and Learning-Ba | CIO (3/4) | Semantic Scholar | [chưa phân công] |
| R269 — Dataflow Analysis-Inspired Deep Learning for Eff | IOP (3/4) | Google Scholar | [chưa phân công] |
| R0500 — Learning to Locate and Describe Vulnerabilities | CIP (3/4) | Semantic Scholar | [chưa phân công] |

Ghi chú: ma trận chỉ đếm yếu tố theo cột Gần RQ của từng bài; tiêu chuẩn P/I/C/O ở bản trích có thể hơi khác nhau giữa các file, nên con số là gần đúng.

## Xác nhận trước khi sang Tuần 7

- [x] `prisma-team.md` khớp số dòng `evidence-table-merged.md` (≥ 12 paper): bảng gộp có 29 bài; Final included trong PRISMA là 156, nêu rõ 29 bài đưa vào bảng
- [x] Mỗi yếu tố P, I, C, O có ít nhất 1 paper (C chỉ có 7 bài, chưa bài nào được xác nhận làm đúng phép so sánh CWE)
- [ ] Mọi ứng viên phản chứng đã có người phụ trách kiểm chứng
