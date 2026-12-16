# SLR/rq-check.md — Đối chiếu paper với RQ (Tuần 7, bước 1–3)

**Người làm:** bản cá nhân của người phụ trách bước 2 (đã chấm đủ 29/29 bài để nhóm gộp) · **Ngày:** 15/12/2026
**Đầu vào:** `evidence-table-merged.md` (29 dòng), thẻ RQ trong `SLR_Flawfinder_BigVul.xlsx` (sheet `README`, `ie_criteria`), bản A `evidence-table.md`, hướng dẫn RBL-2 (2 ảnh).
**Nộp kèm nhóm:** `team-synthesis/rq-validation.md` (mục 3–5).
**Đánh số mục:** mục 1 = cổng kiểm tra evidence table (bước 1, không có file riêng), mục 2 = đối chiếu + gap (bước 2), mục 3 = khả thi (bước 3). Nếu mẫu chính thức của môn đánh số khác, giữ nguyên nội dung và đổi số mục.

## 0. Tóm tắt 1 phút

| Việc | Kết quả |
|---|---|
| Bước 1 — evidence table | **Chưa qua nguyên trạng**: 2/5 cộng Fail (P1 cấu trúc, P5 điểm/PICO), 2 cộng ⚠️ (P2 truy vết nguồn, P4 hạn chế), 1 Pass (P3). Sửa 7 chỗ là qua; **N = 29 không đổi**. |
| Bước 2 — đối chiếu RQ | **0/29** bài khớp đủ 4 chữ; **1/29** giao P∧I (R0500, mức dòng); **0/29** có O đúng đơn vị (prevalence nhóm CWE ở mức hàm) và **0/29** có C đúng RQ. → RQ **chưa ai làm**, nhưng chỉ là **gap tổ hợp** ghép từ 3 mảnh rời. |
| Gap mạnh/yếu | **Yếu** theo đúng quy tắc "≥ 3 paper cùng nêu": chỉ **1/29** nêu trực tiếp (R0208); **5/29** nếu tính cả chạm gián tiếp → "yếu–vừa". |
| Bước 3 — khả thi | Phần A ✅ (Fisher 2×2 + Holm, cần ≥ 10 hàm/nhóm); Phần B ⚠️ 2 việc ngày 1 (tải Big-Vul, cài Flawfinder); không còn ❌. |
| Quyết định đề nghị | **Giữ P/I/O, đổi tối thiểu vế C** ("human baseline" → prevalence tham chiếu của chính 100 hàm) và báo giảng viên trước khi khoá. |

---

## 1. Kiểm tra evidence table (5 cộng P1–P5 · PL · 30 phút)

### 1.1 Kết quả 5 cộng

| Mã | Nội dung kiểm | Kết quả | Bằng chứng |
|---|---|---|---|
| **P1** | Đủ 13 cột, không lệch dòng | ❌ **Fail 6/29** | Dòng 1, 2, 3, 4, 5, 8 có **14 ô** thay vì 13 (thừa 1 dấu `\|` trước "bản A:" / "bản B:"). Khi render, ô cuối **Điểm/PICO bị rơi** → 6 dòng mất điểm, đúng là các dòng điểm cao nhất. |
| **P2** | Truy vết được về nguồn | ⚠️ **Một phần** | DOI/link: 29/29 ✅. Nhưng 5 file nguồn không có trong thư mục, chỉ đối chiếu được **bản nháp A** (3 bài: R030, R269, R315): số liệu khớp 3/3, nhưng bản gộp ghi "bản A: 1/4 P" cho R030 trong khi bản nháp chấm `P I O`; R269 và R315 không được ghi "bản A"; R315 còn bị gán "bản B: Không". → Không tái lập được, cần PL dán 5 file nguồn. |
| **P3** | Mỗi số liệu có vị trí trong paper | ✅ **Pass 29/29** | Mọi ô Kết quả đều có `tr.` / `Bảng` / `Table` / `§` / `Hình` / `mục`. |
| **P4** | Có đối chứng + hạn chế paper tự nêu | ⚠️ **27/29** | Đối chứng: 29/29. Hạn chế: R0016 (dòng 24) và R0323 (dòng 27) ghi `N/A` → chưa trích được hạn chế. Thêm 11 dòng Tin cậy còn tạm (Q1 "chưa xác minh" hoặc "chưa xác nhận số lượt"): 9, 15, 16, 17, 18, 19, 20, 23, 24, 27, 28. |
| **P5** | Điểm/PICO khớp công thức và khớp nội dung | ❌ **Fail** | (a) **Sai số học 2 dòng**: dòng 1 ghi 16,0 nhưng công thức ra 15,0 (dùng Tin cậy 4 thay vì 3); dòng 4 ghi 12,0 nhưng ra 11,0. (b) **Chữ ↔ mã lệch 3 dòng**: dòng 1 và 2 ghi "3/4 P, I, O" nhưng mã là `CIOP` (4 chữ); dòng 4 ghi "1/4 P" nhưng mã là `OP` (2 chữ). (c) **Quy tắc gộp PICO chưa định nghĩa**: 6 dòng kiểm chéo đang lấy **hợp** các chữ của 2 nguồn (nguồn B chỉ chấm `I C` nhưng bảng ghi `CIOP`), làm điểm bị đẩy lên. |

**Công thức đã dùng để kiểm lại:** `3 (nếu ≥ 2 nguồn cùng trích) + 2 × số chữ PICO + Tin cậy (0–4) + 0,5 × số file chứa bài`. Tái lập được **27/29** dòng.

### 1.2 Sửa cụ thể (7 chỗ, ~10 phút, không đổi N)

| Dòng | Ô | Hiện tại | Sửa thành |
|---|---|---|---|
| 1 | Gần RQ | `**3/4 P, I, O** — …` | `**4/4 P, I, O, C** — …` (khớp mã `CIOP`) |
| 1 | Điểm/PICO | `16.0 / CIOP` | `15.0 / CIOP` (3 + 8 + 3 + 1) |
| 2 | Gần RQ | `**3/4 P, I, O** — …` | `**4/4 P, I, O, C** — …` (điểm 15,0 giữ nguyên) |
| 1, 2, 3, 4, 5, 8 | giữa ô Gần RQ và Tin cậy | có 1 dấu `\|` thừa | bỏ dấu `\|`, gộp "bản A: …" / "bản B: …" vào cùng ô Gần RQ → về 13 cột |
| 4 | Gần RQ | `**1/4 P** — …` | `**2/4 P, O** — …` (khớp mã `OP`) |
| 4 | Điểm/PICO | `12.0 / OP` | `11.0 / OP` (3 + 4 + 3 + 1) |
| 5 | Tin cậy | `bản B 3/4; bản C 3/4` | kiểm lại credit bản A (bản nháp có R315) rồi thêm nếu đúng |

**Kiểm tra số học sau sửa:** dòng 1 = 15,0 (hòa dòng 2), dòng 4 = 11,0 (hòa dòng 5). Mọi dòng vẫn ≥ 6,5 → **N = 29 giữ nguyên**; chỉ thứ hạng trong nhóm dẫn đầu đổi.

### 1.3 Ảnh hưởng của cách gộp PICO (phải chốt trước khi dùng bảng)

Bảng gộp đang lấy **hợp** chữ khớp giữa các nguồn. Nếu lấy **giao** (thận trọng: chỉ chữ mà cả 2 nguồn cùng chấm Có), 6 dòng kiểm chéo đổi như sau:

| Dòng | Bài | Nguồn thứ 2 chấm | Hợp (đang dùng) | Giao | Điểm theo giao |
|---|---|---|---|---|---|
| 1 | E01 | `I C` | `CIOP` = 4 | `IC` = 2 | 11,0 |
| 2 | E07 | `I C` | `CIOP` = 4 | `IC` = 2 | 11,0 |
| 3 | R030 | `P` | `IOP` = 3 | `P` = 1 | 10,0 |
| 4 | E10 | `O` | `OP` = 2 | `O` = 1 | 9,0 |
| 5 | R315 | `Không` | `IO` = 2 | ∅ = 0 | **7,0** (sát ngưỡng) |
| 8 | R0079 | `P` | `P` = 1 | `P` = 1 | 10,0 |

→ Đề nghị PL chốt một quy tắc và ghi vào đầu bảng: **"PICO lấy giao; Tin cậy lấy mức thấp nhất"**. Không chốt thì mọi so sánh điểm giữa các dòng kiểm chéo và dòng đơn không cùng thang.

### 1.4 Kết luận bước 1

- Bảng **đủ dùng để kết luận** sau 7 sửa ở mục 1.2 + 1 quyết định ở mục 1.3; không phải trích lại PDF.
- Hai giới hạn phải ghi vào Prisma/hạn chế: **11/29 dòng Tin cậy còn tạm**, **12/29 dòng Code = N/A** (không tái lập được), và **158/227 bài chưa trích xuất**.
- Không có dòng nào bị loại oan hoặc lọt: mọi dòng ≥ 6,5 ở cả 3 cách chấm.

---

## 2. Đối chiếu paper với RQ (bước 2)

### 2.1 RQ dùng để chấm

**RQ đã đăng ký (nguyên văn, sheet `README`):** "Với Big-Vul (Fan et al., MSR 2020 CSV), subset of 100 functions with vul=1 and a CWE ID, fixed by commit id and CSV version, Flawfinder (default risk level), no AI used khác human baseline (làm trước khi xem AI) thế nào về tỷ lệ xuất hiện / tần suất (prevalence %) khi đánh giá 100 vulnerable C/C++ functions from Big-Vul and the Flawfinder warnings raised on them?"

**Vấn đề của câu gốc (phải sửa trước khi khoá):** vế C "human baseline (làm trước khi xem AI)" **không có trong PICOS**, không có nguồn dữ liệu, và là dấu vết của một mẫu RQ khác (bài toán so AI với người). Giữ nguyên thì không kiểm định được.

**RQ chuẩn hoá dùng để chấm (chỉ thay vế C):** "Trên 100 hàm C/C++ lỗ hổng (vul=1, có CWE ID) lấy cố định từ Big-Vul (Fan et al., MSR 2020, CSV, fixed by commit id), Flawfinder ở risk level mặc định (không dùng AI) bỏ sót bao nhiêu phần trăm hàm, và tỷ lệ xuất hiện (prevalence %) của từng nhóm CWE trong tập hàm bị bỏ sót khác bao nhiêu điểm phần trăm so với prevalence của chính nhóm đó trên toàn bộ 100 hàm?"

### 2.2 Định nghĩa chấm (chặt theo RQ, khác cột "Gần RQ" của bảng gộp)

| Chữ | Có (1 điểm) | Một phần (0,5) | Không (0) |
|---|---|---|---|
| **P** | Hàm C/C++ **thực**, có nhãn CWE, lấy được ở **mức hàm** | C/C++ có nhãn nhưng ở mức commit/tệp/đoạn, hoặc benchmark tổng hợp (Juliet/SARD/FUNDED) | Không có dữ liệu C/C++ gán nhãn |
| **I** | Có **chạy Flawfinder** và báo kết quả | Chỉ dùng luật/độ phủ của Flawfinder, không chạy | Không dùng Flawfinder |
| **C** | Có **prevalence CWE tham chiếu trên cùng mẫu** | Có đối chứng công cụ/mô hình trên cùng mẫu, nhưng không phải prevalence CWE | Không đối chứng |
| **O** | Tỷ lệ bỏ sót/phát hiện **theo nhóm CWE ở mức hàm** | Theo CWE nhưng ở mức commit/tệp/đoạn/loại lỗi, hoặc chỉ đếm cảnh báo | Chỉ metric tổng (P/R/F1/accuracy) |

Cột "Khớp" = tổng 4 chữ (0–4). Điểm này **thấp hơn** cột "Gần RQ" của bảng gộp vì bảng gộp chấm lỏng (coi "có đo một metric bất kỳ" là khớp O). Điểm thấp không có nghĩa paper kém; nó chỉ nghĩa là paper không khớp RQ ở **đúng đơn vị đo**.

### 2.3 Câu gap — ghi TRƯỚC khi đếm (16:40, 15/12/2026)

> Trên một mẫu cố định 100 hàm C/C++ lỗ hổng của Big-Vul, **chưa có bài nào** báo cáo đồng thời (i) tỷ lệ hàm bị Flawfinder bỏ sót và (ii) phân bố nhóm CWE của tập bị bỏ sót so với phân bố của chính 100 hàm. Các bài hiện có hoặc có Big-Vul mà không chạy Flawfinder, hoặc chạy Flawfinder nhưng đo ở mức commit/tệp/đoạn trên benchmark khác.

Câu này được ghi trước khi đếm và **không sửa sau khi xem kết quả** ở mục 2.5.

### 2.4 Bảng đối chiếu P/I/C/O (29/29 bài)

Ký hiệu: **C** = Có · **MP** = Một phần · **K** = Không.

| # | Mã | P | I | C | O | Khớp | Hạn chế paper tự nêu (rút gọn) |
|---|---|---|---|---|---|---|---|
| 1 | E01 | MP | C | MP | MP | 2,5 | Kết quả có thể không khái quát ngoài 27 chương trình (§6, tr. 9) |
| 2 | E07 | MP | C | MP | MP | 2,5 | Rule mặc định; ánh xạ cảnh báo sang trụ CWE thủ công (§6, tr. 11) |
| 3 | R030 | MP | K | K | K | 0,5 | Chọn dataset/LLM hạn chế khái quát; LLM không tất định, 1 lần chạy (mục V) |
| 4 | E10 | MP | K | MP | K | 1,0 | Heuristic tối ưu cho Java; PrimeVul chưa chứng minh đủ mọi ngôn ngữ (tr. 28) |
| 5 | R315 | MP | K | MP | K | 1,0 | Phụ thuộc LLM; chỉ checker taint-style trong Linux kernel (VI-F) |
| 6 | R0204 | MP | C | MP | K | 2,0 | Chỉ 3 dự án + SARD; khó suy rộng sang nhóm CWE chưa thấy (tr. 8, 10) |
| 7 | R269 | C | K | MP | K | 1,5 | Nhiễu nhãn và thiên lệch chọn mẫu Big-Vul; phạm vi C/C++ (mục 6) |
| 8 | R0079 | MP | K | MP | K | 1,0 | Mỗi cấu hình LLM chạy 1 lần; cảnh báo đúng ngoài nhãn bị tính là FP (tr. 18) |
| 9 | R0500 | C | C | MP | MP | **3,0** | Chất lượng hàm và nhãn vị trí/mô tả ảnh hưởng phép đánh giá (tr. 10) |
| 10 | R0015 | MP | C | MP | K | 2,0 | Chỉ 5 dự án; ít lỗ hổng mỗi nhóm (tr. 10) |
| 11 | E14 | MP | C | MP | K | 2,0 | Diễn biến cảnh báo chỉ là chỉ dấu TP/FP, không chứng minh trạng thái thật (§3.8, tr. 29) |
| 12 | R0076 | MP | C | MP | K | 2,0 | Dữ liệu có thể có mục sai, mất cân bằng, chỉ C/C++ (tr. 9) |
| 13 | R0150 | MP | C | MP | K | 2,0 | Dừng sớm có thể bỏ sót lỗi khi tìm kiếm trì trệ (tr. 9–10) |
| 14 | R0478 | C | K | MP | K | 1,5 | Nhiễu nhãn; chọn số centroid ảnh hưởng kết quả (tr. 13) |
| 15 | E11 | MP | C | MP | MP | 2,5 | Chưa xác minh được phần hạn chế cho phép so TinyOS |
| 16 | E16 | MP | C | MP | K | 2,0 | Ít công cụ thương mại; giấy phép chặn phân tích toàn corpus (§4.6, tr. 17) |
| 17 | E19 | MP | C | MP | MP | 2,5 | Chỉ 1 triển khai tham chiếu (§6.1, tr. 22) |
| 18 | R0208 | MP | C | MP | MP | 2,5 | Loại lỗi cả nhóm công cụ bỏ sót; để lại cho nghiên cứu tiếp (tr. 7) |
| 19 | R0270 | K | MP | MP | MP | 1,5 | Gán nhãn ngôn ngữ chỉ phủ ~nửa CVE → thiên lệch độ bao phủ (tr. 10) |
| 20 | R0301 | MP | C | MP | K | 2,0 | Nhóm lỗ hổng ít mẫu; tệp lỗi/lành có nhiều chỉ số trùng (tr. 5–6) |
| 21 | E02 | MP | K | MP | K | 1,0 | Chỉ lỗi bộ đệm, chủ yếu SARD tổng hợp (tr. 8) |
| 22 | E03 | MP | K | MP | K | 1,0 | Chủ yếu SARD, độ sâu tối đa 4 (tr. 17) |
| 23 | E04 | MP | C | MP | MP | 2,5 | Checkmarx/FlawFinder phủ nhiều loại lỗi hơn CVDF (§4.3) |
| 24 | R0016 | C | K | MP | K | 1,5 | Không nêu (N/A trong bản gộp) |
| 25 | R0059 | MP | K | MP | K | 1,0 | Số mẫu chênh giữa lớp CWE ảnh hưởng kết quả từng lớp (tr. 12) |
| 26 | R0222 | MP | K | MP | K | 1,0 | SARD chủ yếu tổng hợp, khác lỗi công nghiệp thực (tr. 10) |
| 27 | R0323 | MP | C | MP | K | 2,0 | Không nêu (N/A trong bản gộp) |
| 28 | R0492 | MP | K | MP | K | 1,0 | Khả năng suy rộng phụ thuộc tập huấn luyện và mẫu lỗi (tr. 10) |
| 29 | R0506 | C | K | MP | K | 1,5 | Tìm siêu tham số bằng lấy mẫu; dữ liệu gắn C/C++ (tr. 10) |

### 2.5 Kết quả đếm (đối chiếu câu gap ở 2.3)

| Câu hỏi đếm | Kết quả | Ý nghĩa |
|---|---|---|
| Bài có **P = Có** (hàm thực, nhãn CWE) | **5/29** (R269, R0478, R0016, R0500, R0506) | Đều là Big-Vul hoặc tương đương |
| Bài có **I = Có** (chạy Flawfinder) | **15/29** | Flawfinder không phải hiếm |
| **P ∧ I** (vừa Big-Vul vừa Flawfinder) | **1/29** = R0500 | Nhưng ở **mức dòng**, không chia CWE |
| **O = Có** (bỏ sót theo nhóm CWE ở mức hàm) | **0/29** | Đây là lỗ hổng của RQ |
| **C = Có** (prevalence tham chiếu cùng mẫu) | **0/29** | Đây là lỗ hổng thứ hai |
| Khớp ≥ 2,0 điểm | 15/29 | Nửa bảng chỉ "chạm" RQ |
| Khớp ≥ 3 chữ Có (nguyên) | **0/29** | Không bài nào khớp 3 chữ ở đúng đơn vị |
| Điểm cao nhất | **3,0** (R0500) | Trần của bảng là 3/4 |

**Kết luận 1 trong 4 — "RQ đã có ai làm chưa?"**
→ **Chưa ai làm đúng RQ.** Đây là trường hợp **"chỉ có mảnh ghép rời, chưa có bài ghép đúng"**, không phải "đã có bài làm" cũng không phải "chưa ai chạm". Ba mảnh rời:

1. **R0500 (VulTeller)** — có Big-Vul × Flawfinder, nhưng mức dòng, precision 3,9% / recall 2,8%, **không theo CWE**.
2. **E07 (ISSTA 2024)** — có Flawfinder × nhóm CWE, nhưng mức commit trên 92 dự án, **không phải Big-Vul**.
3. **R0208 (2020)** — có bỏ sót theo loại lỗi của cả nhóm công cụ, nhưng trên **Juliet**, không phải hàm Big-Vul.

**Kết luận 2 — "gap mạnh hay yếu?"**
→ **Yếu** theo đúng quy tắc "gap mạnh khi ≥ 3 paper cùng nêu": chỉ **1/29 nêu trực tiếp** (R0208, tr. 7: "các loại lỗi mà cả nhóm công cụ bỏ sót… để lại cho nghiên cứu tiếp"). **4 paper chạm gián tiếp** (E07 §6, R0270 tr. 10, R0500 tr. 10, E01 §6) → nếu tính cả cận thì **5/29 = "yếu–vừa"**, vẫn không đủ để gọi là gap mạnh.

**Hệ quả:** RQ **không phải gap lý thuyết** mà là **gap tổ hợp** (dữ liệu × công cụ × đơn vị đo). Đóng góp chỉ có thể là **phép đo đầu tiên trên một mẫu cố định**, không được viết như "phát hiện khoảng trống lớn".

### 2.6 Loại gap (T/M/D/C)

**D — dữ liệu/thực nghiệm:** thiếu phép đo trên một bộ dữ liệu cụ thể (Big-Vul), không phải thiếu lý thuyết (T) hay thiếu phương pháp (M). Không phải gap C (bối cảnh) vì bối cảnh C/C++ + SAST đã rõ.
*Lưu ý: nhãn T/M/D/C lấy theo cách hiểu thông thường; đối chiếu lại bảng định nghĩa trong RBL-0 trước khi nộp.*

### 2.7 Paper đã gạch

**0 paper bị gạch vì "đã giải quyết đúng RQ"** — không có paper nào giải quyết. Nhưng gạch **3 mảnh đã có** (không tính là giải quyết RQ): Big-Vul × Flawfinder (R0500), Flawfinder × CWE (E07), bỏ sót theo loại lỗi (R0208). Khi viết gap phải nêu rõ 3 mảnh này để hội đồng thấy nhóm biết tài liệu.

---

## 3. Rà khả thi (bước 3 · bản cá nhân, số cụ thể)

### 3.1 Phần A — có kiểm định được không?

| Hạng mục | Số cụ thể của nhóm | Đánh giá |
|---|---|---|
| Đơn vị phân tích | 1 hàm = 1 dòng; 100 hàm cố định (vul=1, có CWE ID, fixed by commit id) | ✅ |
| Nhóm CWE | 6 nhóm theo trụ CWE-1000 (kiểu E07) + "khác"; **cần ≥ 10 hàm/nhóm** | ✅ nếu chia **quota 10/nhóm** khi lấy mẫu (stratified) |
| Kiểm định | Bảng 2×2 (thuộc nhóm CWE × bị Flawfinder bỏ sót) trên 100 hàm → **Fisher exact 2 phía**, **Holm** cho 6 test (α nhỏ nhất 0,05/6 = **0,0083**) | ✅ |
| Ngưỡng phát hiện (θ) | "0 cảnh báo" = không có hit nào ở risk level ≥ 1 trên dòng thuộc hàm; chốt bằng **pilot 10 hàm**. Chênh prevalence đáng kể về thực tế: **≥ 15 điểm %** | ✅ |
| Số cảnh báo tối thiểu để có ý nghĩa (nền 10%) | n = 5 → **3/5**; n = 10 → **4/10**; n = 15 → **5/15**; n = 20 → **6/20** | ✅ dùng làm θ trước khi chạy |
| Power (Fisher exact, α = 0,05, chưa hiệu chỉnh) | xem bảng dưới | ⚠️ n = 5 chỉ 0,37 |

| Số hàm/nhóm | 40% vs 10% | 30% vs 10% | 50% vs 10% |
|---|---|---|---|
| 5 | 0,37 | 0,21 | 0,54 |
| 10 | 0,61 | 0,37 | 0,81 |
| 15 | 0,76 | 0,49 | 0,92 |
| 20 | 0,83 | 0,55 | 0,96 |

*Cách tính: Fisher exact 2 phía, duyệt toàn bộ bảng 2×2 có thể xảy ra (script nội bộ, không dùng scipy). Đây là ước lượng theo nền 10% cố định; sau Holm, power thực thấp hơn bảng khoảng 10–15 điểm %. Vì vậy chỉ nên coi **4 nhóm là test chính**, 2 nhóm còn lại mô tả.*

### 3.2 Phần B — có đủ nguồn lực trong 2 tuần?

| Hạng mục | Số cụ thể | Có sẵn / Phải tạo | Đánh giá |
|---|---|---|---|
| Dữ liệu | Big-Vul CSV, 188.636 hàm (10.900 lỗ hổng); chỉ lọc `vul=1` + có CWE; không cần GPU | **Phải tải** (~1–2 GB) | ⚠️ ngày 1 |
| Công cụ | Flawfinder 2.0.x (Python, `pip install`), chạy 100 tệp nhỏ < 1 phút | **Phải cài + chạy thử** | ⚠️ ngày 1 |
| Nhân lực | 2 người × 2 tuần; ước **10–12 giờ công**: tách hàm + bọc tệp 3–4 h; chạy + map cảnh báo 2 h; gán nhóm CWE 1 h; phân tích 2 h; viết 3 h | Có sẵn | ✅ |
| Mẫu cố định | 100 hàm + quota 10/nhóm; seed và commit id ghi vào protocol | Phải tạo (1 h) | ✅ |
| Tái lập | Ghi version Flawfinder, câu lệnh, risk level, line range của từng hàm | Phải tạo | ✅ |

### 3.3 Rủi ro và cách chặn (có số)

| Rủi ro | Bằng chứng | Cách chặn (số cụ thể) |
|---|---|---|
| Nhiễu nhãn Big-Vul | R269: 0,8% hàm không parse được; thiên lệch chọn mẫu (mục 6) | Spot-check **10/100 hàm** với CVE gốc; báo cáo tỷ lệ lệch; không sửa nhãn |
| Map cảnh báo → hàm | E07 và Harzevili đều phải map thủ công | Bọc hàm + 3 dòng ngữ cảnh, ghi line range; kiểm tay **10 cảnh báo** |
| Bọc hàm làm đổi cảnh báo | Hạn chế của cách chạy theo hàm | Chạy đối chứng trên **10 hàm nguyên tệp** (nếu lấy được), so số cảnh báo |
| Flawfinder cần tệp "biên dịch được" | Công cụ lex-based, thiếu include vẫn chạy nhưng có thể mất cảnh báo cross-file | Ghi rõ giới hạn; chỉ kết luận trong phạm vi nội hàm |
| Đa kiểm định 6 nhóm | Holm | Chốt 4 test chính trước khi chạy, 2 nhóm mô tả |

### 3.4 Kết luận bước 3

- **Phần A: ✅** — kiểm định được, nhưng **chỉ khi chia quota ≥ 10 hàm/nhóm**; nếu lấy 100 hàm ngẫu nhiên thì 3–4 nhóm sẽ < 5 hàm và power < 0,4 → chỉ mô tả được.
- **Phần B: ⚠️ 2 việc ngày 1** (tải Big-Vul, cài + chạy thử Flawfinder). Không còn ❌.
- **Downscope đã chuẩn bị:** nếu Big-Vul không tải được trong ngày 1 → lùi sang **100 hàm từ PrimeVul** (đã có nhãn CVE/CWE) và **báo giảng viên vì đổi vế P**; không tự đổi.
- **Không chọn** phương án "human baseline" của RQ gốc: không có nguồn, không ai làm kịp trong 2 tuần → ❌.

