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
