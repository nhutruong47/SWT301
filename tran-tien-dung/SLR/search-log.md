# Search log — cá nhân (bản tạm)

## RQ
Trong 100 hàm C/C++ lỗ hổng cố định từ Big-Vul, tỷ lệ xuất hiện (%) của từng nhóm CWE trong số hàm Flawfinder không cảnh báo có lệch so với tỷ lệ của nhóm đó trên toàn bộ 100 hàm theo nhãn CWE công bố không?

## Search
- Google Scholar; năm 2020–2026; ngày tìm kiếm: xem Retrieved At trong CSV.
- Query: `("Big-Vul" OR BigVul) AND ("static analysis" OR SAST) AND ("false negatives" OR "detection rate")` (theo nhật ký trao đổi).
- Thu thập 263, bỏ trùng 3, còn 260 (số ban đầu theo nhật ký, không có raw trong workbook).
- V1: 13 INCLUDE, 247 EXCLUDE, 0 Unsure. V2: 6 INCLUDE, 2 EXCLUDE, 5 chưa có quyết định.

## IC/EC
IC-Y: 2020–2026; IC-L: tiếng Anh; IC-T: conference/journal đã xuất bản; IC-P: đối tượng phù hợp; IC-I: kỹ thuật phù hợp; IC-E: bằng chứng định lượng. EC-D: trùng; EC-A: không lấy được full-text sau khi thử; EC-O: ngoài phạm vi.

## Seed và snowballing
R030, IEEE ICST 2025, DOI 10.1109/ICST62969.2025.10988968; INCLUDE, P I O (3/4). Semantic Scholar: 75 references, 172 citations (theo nhật ký). Citation/năm theo quy ước 172/(2026-2025+1)=86. Chỉ một lượt.

| Hướng | Tổng nguồn | Số đã lướt xác nhận từ JSON | Ứng viên ưu tiên | INCLUDE tạm |
|---|---:|---:|---:|---:|
| BW | 75 | 75 | 6 | 1 |
| FW | 172 | 100 | 6 | 1 |

Giới hạn 12 ứng viên theo yêu cầu cá nhân, không phải IC/EC; cần giảng viên chấp thuận. Phần FW còn lại có ảnh nhưng chưa xác minh toàn bộ. V1 snowball: 5 EXCLUDE, 7 Unsure. V2: 2 INCLUDE, 2 EXCLUDE, 1 Unsure IC-T, 2 chưa có báo.

## AI và kiểm tra
ChatGPT hỗ trợ rà soát, phân tích PICO, trích xuất và tạo file. Người nghiên cứu cần kiểm tra quyết định, DOI, IC-T và đối chiếu độc lập Evidence Table với đồng đội. R199 cần xác minh IC-T. Tổng INCLUDE tạm 8. Không khẳng định hoàn thành SLR.


## Rà tính mới ngày 15/12/2026

Phạm vi ưu tiên bài từ 15/12/2025 đến 15/12/2026, theo thứ tự gần bài toán hoặc metric, quy mô benchmark hoặc chất lượng venue, rồi độ mới. Công cụ tìm kiếm web dùng để tìm đầu mối, sau đó đọc toàn văn ở trang tác giả, nhà xuất bản hoặc arXiv. Lượt này có danh sách kết quả xếp hạng, chưa có tổng số hồ sơ theo kiểu truy vấn thư mục.

| Truy vấn đã chạy | Mục đích |
| --- | --- |
| `2026 C C++ static analyzers 20,000 cases Fixed Detectors Moving Code arxiv 2611.03742 Big-Vul` | Kiểm tra benchmark SAST gần đây có ghi cả trường hợp không cảnh báo hoặc lỗi chạy. |
| `2026 C C++ BigVul static analyzer benchmark Flawfinder CWE dataset Data and context matter code vulnerability detection journal` | Tìm nghiên cứu gần đối tượng Big-Vul và vấn đề về nhãn. |
| `Flawfinder Big-Vul benchmark 2026 function level warning CWE paper TempoVul arXiv 2026` | Tìm nghiên cứu có cùng công cụ và dữ liệu, rồi kiểm cách báo kết quả. |
| `site:arxiv.org ("Big-Vul" OR BigVul) Flawfinder ("negative result" OR "did not improve" OR "fails") CWE` | Tra kết quả âm. Trong các đầu mối đã kiểm chưa thấy thử nghiệm công bố đúng cả bốn yếu tố của RQ. |

**Ba bài chọn bổ sung** theo quy mô và khả năng đối chiếu dễ truy vết.

1. **Fixed Detectors, Moving Code** ưu tiên vì đánh giá trực tiếp ba SAST trên 20.000 ca và tách lỗi chạy khỏi kết quả phát hiện. Có khác biệt về công cụ và corpus. [arXiv v2, 29/11/2026](https://arxiv.org/abs/2611.03742)
2. **Data and Context Matter** ưu tiên vì có kết quả ở cấp hàm trên Big-Vul và đối chiếu với bộ VulGate 236.663 mẫu. Phép đo của bài là F1 và khả năng tổng quát hóa mô hình. [International Journal of Information Security, 2026](https://link.springer.com/article/10.1007/s10207-026-01282-6)
3. **Beyond Accuracy** ưu tiên vì kiểm trực tiếp độ tin cậy nhãn Big-Vul trong bốn benchmark và thử ảnh hưởng của 827 hàm có nhãn mâu thuẫn. Bài làm rõ chất lượng dữ liệu của P, với metric accuracy cho mô hình. [Symmetry, 2026](https://www.mdpi.com/2073-8994/18/11/1768)

**Ứng viên xem xét thêm.** Mind the Gap đã có trong bảng nhóm dưới mã R0270 nên chỉ tính một lần. TempoVul dùng Flawfinder và dữ liệu từ Big-Vul, Juliet và Devign. Repo hiện ghi bản thảo đang sửa và chưa có bản bài đủ để xác nhận C/O, nên chỉ lưu đầu mối. VulMPFF và HGVul dùng Big-Vul và có Flawfinder, nhưng xuất bản ngoài cửa sổ 12 tháng. Các đầu mối này chưa được tính vào 3 bài bổ sung. [R0270](https://doi.org/10.1145/3832783.3837435) · [TempoVul](https://github.com/qsamson/TempoVul) · [VulMPFF](https://doi.org/10.1049/2024/4313185) · [HGVul](https://doi.org/10.1155/2022/1919907)

**Kết quả âm gần chủ đề.** Fixed Detectors mô tả các trường hợp 0 cảnh báo do sai phạm vi, thiếu độ phủ phân tích hoặc quy tắc chưa bao phủ. VulTeller báo recall cấp dòng của Flawfinder là 2,8% trên mẫu test từ Big-Vul. Cả hai là căn cứ để ghi trạng thái quét và giữ kết quả âm hợp lệ, kể cả khi phân bố CWE không có chênh lệch rõ. [Fixed Detectors, §7.3](https://arxiv.org/html/2611.03742v2#S7.SS3) · [VulTeller, Bảng II](https://zhangj111.github.io/files/ASE23_VulTeller.pdf#page=7)
