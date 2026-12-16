# Pipeline thực nghiệm Flawfinder

Python 3.10 trở lên. Các script mới chuẩn bị pipeline cho RQ trong proposal, chưa chạy mẫu nghiên cứu chính. test_api.py giữ tên của mẫu học phần và kiểm Flawfinder CLI tại máy, không gọi API LLM.

## Cài môi trường

Từ repo root, dùng môi trường ảo riêng nếu cần. Cài dependency rồi kiểm công cụ bằng mã tổng hợp vô hại.

~~~powershell
python -m pip install -r scripts/requirements.txt
python scripts/test_api.py
python -m unittest discover -s scripts/tests -v
python scripts/audit_repository.py --write
~~~

Mốc công cụ là Flawfinder 2.0.20 theo proposal. test_api.py in JSON có mode=synthetic_environment_smoke, không ghi số vào results/. Matplotlib dùng để xuất hình khi đã có dữ liệu thật; mỗi lần nghiên cứu phải lưu phiên bản dependency thực tế.

## Chuẩn bị sample và nhãn

Hoàn tất [nguồn raw](../data/raw/README.md), [schema sample/ground truth](../data/README.md) và phê duyệt thiết kế trước khi chạy mẫu chính. CSV hiện tại chỉ có header. Runner yêu cầu metadata, hash mã đúng, một CVE/hàm theo pool đã lọc và 100 hàm khi split=main. Manifest pilot và main phải tách hash.

Các script không tự tìm và gán nhãn cho 100 hàm. Việc chọn snapshot, chuyển schema, chọn mẫu và kiểm nhãn cần được lưu trong data/ cùng provenance. File nguồn chỉ được đọc để phân tích tĩnh.

## Chạy pilot rồi tính metric

Các lệnh dưới chỉ thực hiện được sau khi có dữ liệu và manifest thật. Template rỗng sẽ bị từ chối trước khi tạo output nghiên cứu.

~~~powershell
python scripts/run_experiment.py --sample data/pilot_sample.csv --split pilot --output results/pilot_llm_output.csv --log results/pilot_api_log.txt --minlevels 1
python scripts/compute_metric.py --ground-truth data/pilot_ground_truth.csv --input results/pilot_llm_output.csv --output results/pilot_summary.csv
~~~

## Chạy mẫu chính sau khi thiết kế được duyệt

~~~powershell
python scripts/run_experiment.py --sample data/full_sample.csv --split main --output results/full_llm_output.csv --log results/full_api_log.txt --minlevels 1 0 3
python scripts/compute_metric.py --ground-truth data/full_ground_truth.csv --input results/full_llm_output.csv --output results/summary.csv
python scripts/plot_results.py
~~~

Tên llm_output/api_log là tên tương thích cây học phần. Log ghi đúng executable và command Flawfinder. Mỗi run có run_id UTC, hash manifest, phiên bản Python/công cụ, stdout/stderr của từng hàm và số giây xử lý. Ba mức dùng cùng input, kết quả ghép bằng function_id.

## Kiểm tra và bảo toàn kết quả

- valid_zero cần exit code 0, schema CSV đúng và số cảnh báo bằng 0. valid_warning cần cùng điều kiện và có cảnh báo. execution_error, timeout và invalid_output được giữ riêng.
- Output thật đã có dữ liệu sẽ được bảo vệ khỏi ghi đè. Khi chạy lại sau sửa môi trường, chọn file output/log mới và giữ hai run_id để đối chiếu. Ghi lý do vào notes.md rồi chọn bản dùng để phân tích có truy vết.
- Metric yêu cầu mỗi minlevel có đúng tập ID ground truth, một run_id và một phiên bản công cụ. Tệp raw được bảo vệ khỏi ghi bởi hàm xuất CSV.
- Công thức chính là Δ=100×(m_g/M−n_g/N), kèm N_valid và Δ theo baseline hợp lệ. Khi M=0, các ô cần mẫu số M để trống. Nhiều CWE trên cùng hàm được tính một lần mỗi mã.
- Script hiện tính thống kê mô tả. Fisher/Holm, CI của OR, kiểm tra độ ổn định mẫu và bootstrap cấu hình trong proposal cần được triển khai, rà giả định và kiểm riêng trước khi diễn giải suy luận.

Các phép thử tự động kiểm mẫu số, trường hợp không có hàm 0 cảnh báo, nhiều nhãn, ID trùng/thiếu, bảo toàn output và schema Flawfinder. Chúng dùng dữ liệu tổng hợp trong thư mục tạm, không tạo số liệu nghiên cứu.
