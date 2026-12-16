# Dữ liệu thực nghiệm

Trạng thái 16/12/2026, các CSV mới chỉ có header. Chưa có sample chính được khóa hoặc ground truth kiểm độc lập. Kết quả pilot 10 hàm đã có ở [hồ sơ cũ](../team-synthesis/validation-support/pilot-record.json), nhưng hồ sơ đó chưa có snapshot revision và toàn bộ mã input để dựng lại manifest mới.

| File | Schema và vai trò |
|---|---|
| pilot_sample.csv | function_id, source_path, sha256, cwe_ids, cve_id, commit_id, language, split |
| full_sample.csv | Cùng schema, split=main. Manifest cần khóa trước khi chạy. |
| pilot_ground_truth.csv | function_id, cwe_ids, vulnerability_label, evidence_url, audit_status, reviewer, notes |
| full_ground_truth.csv | Cùng schema, nhãn công bố là mốc chính, tình trạng kiểm nhãn lưu riêng. |

`source_path` tính từ repo root, trỏ tới tệp mã hàm gốc đã lưu. `sha256` là hash bytes của chính tệp này. `cwe_ids` dùng mã CWE cụ thể, nhiều nhãn cách nhau bằng dấu `;`. `vulnerability_label` của mẫu hiện tại phải bằng `1`. `audit_status` dùng published_only, supported, conflicting hoặc insufficient. Không tự chuyển một ca chưa rõ thành sai nhãn.

Sample phải có ID duy nhất, CVE duy nhất trong split, code hash duy nhất và đủ metadata; pilot/main không được trùng hash. Quy tắc lấy mẫu và seed chính nằm trong [proposal §5](../team-synthesis/proposal.md). Các script kiểm các điều kiện sẵn có, còn lựa chọn snapshot và sample cần người phụ trách thực hiện rồi lưu manifest.

Đọc [raw/README.md](raw/README.md) trước khi tải dữ liệu. Không sửa raw tại chỗ. Khi tạo mẫu, lưu bản dẫn xuất và provenance. Các CSV template rỗng sẽ bị runner/metric từ chối với thông báo chưa có dữ liệu.
