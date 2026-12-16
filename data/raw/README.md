# Nguồn và license dữ liệu raw

Trạng thái 16/12/2026, chưa tải snapshot thực nghiệm chính vào thư mục này. `sources.json` là danh mục nguồn và các trường provenance cần hoàn tất, các giá trị null chưa phải một snapshot đã khóa.

Nguồn gốc là [Big-Vul của Fan và cộng sự](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset). README mô tả `all_c_cpp_release2.0.csv`, CVE/CWE, commit và mã trước/sau sửa. Repo công bố [LICENSE MIT](https://github.com/ZeoVan/MSR_20_Code_vulnerability_CSV_Dataset/blob/master/LICENSE), được kiểm qua trang repo ngày 16/12/2026. Khi lưu đoạn mã nguồn, ghi thêm dự án gốc và license của dự án đó trong provenance.

Pilot cũ dùng [bản phân phối bstee615/bigvul](https://huggingface.co/datasets/bstee615/bigvul). Revision của lượt pilot chưa có trong biên bản. Không coi bản đó tự động đồng nhất với CSV release2.0. Snapshot chính cần xác nhận các trường `func_before`, `vul`, CWE và CVE; CSV gốc có thể dùng schema khác và cần bước chuyển đổi được lưu riêng.

Mỗi lần tải phải lưu URL, Git revision hoặc dataset revision, ngày tải theo UTC, tên file, byte size, SHA-256, license nguồn và cách chuyển schema. Giữ nguyên tệp tải về. Ghi các lỗi thiếu trường, trùng hash hoặc thiếu license vào [notes.md](../../notes.md).

Mẫu chính chưa có phê duyệt trong bộ hồ sơ. Thư mục này hiện cung cấp thông tin nguồn để chuẩn bị dữ liệu, không chứa raw hoặc nhãn thực nghiệm được tạo giả.
