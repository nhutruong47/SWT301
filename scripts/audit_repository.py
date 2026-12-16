"""Inventory course deliverables without treating templates as completed research."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
from urllib.parse import quote
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MEMBERS = [
    ("Tống Vỹ Thuận", "SenmaticScholar_[Tong Vy Thuan_SE194643]"),
    ("Nguyễn Hoàng Kha", "ACM_[Nguyen Hoang Kha_SE192375]/SLR"),
    ("Trương Thái Như", "OpenAlex_[Truong Thai Nhu_SE180082]/SLR"),
    ("Lê Đức Dần", "IEEE Xplore [SE180750 - Le Duc Dan]"),
    ("Trần Tiến Dũng", "tran-tien-dung/SLR"),
    ("Vũ Ngọc Dương", "arxiv_submission/Group7/VuNgocDuong/SLR"),
]
DELIVERABLES = {
    "team-synthesis/ie_criteria.md": "Đã đối chiếu bộ gốc, IC-Y từ 2020",
    "team-synthesis/ic-ec-source-note.md": "Nguồn gốc tiêu chí và khác biệt Accuracy/CWE tại B3",
    "team-synthesis/review-protocol.md": "Quy trình đề xuất, chưa chứng nhận các bước con người",
    "team-synthesis/authorship.md": "Có bảng đóng góp, còn xác nhận vai trò/tác giả",
    "team-synthesis/evidence-table-merged.md": "Đã có, 29 hàng evidence là phạm vi trích xuất",
    "team-synthesis/prisma-team.md": "Lịch sử, chưa hòa giải toàn bộ số liệu",
    "team-synthesis/rq-evidence-map.md": "Đã có",
    "team-synthesis/rq-validation.md": "Đã có, thiết kế chờ phê duyệt",
    "team-synthesis/proposal.md": "Đã có bản dự thảo",
    "team-synthesis/proposal_en.docx": "Bản Word v0.2, đọc kèm đối chiếu IC/EC gốc mới nhận; chưa chuyển thiết kế nghiên cứu",
    "data/raw/README.md": "Có nguồn và thông tin license; chưa tải snapshot",
    "data/raw/sources.json": "Provenance template, revision/hash chính chưa khóa",
    "data/pilot_sample.csv": "CSV",
    "data/full_sample.csv": "CSV",
    "data/pilot_ground_truth.csv": "CSV",
    "data/full_ground_truth.csv": "CSV",
    "scripts/test_api.py": "Kiểm môi trường Flawfinder CLI",
    "scripts/run_experiment.py": "Runner phân tích tĩnh, cần manifest thật",
    "scripts/compute_metric.py": "Metric mô tả, chưa triển khai Fisher/Holm",
    "results/pilot_llm_output.csv": "CSV",
    "results/pilot_api_log.txt": "LOG",
    "results/pilot_analysis.ipynb": "NB",
    "results/full_llm_output.csv": "CSV",
    "results/full_api_log.txt": "LOG",
    "results/full_analysis.ipynb": "NB",
    "results/summary.csv": "CSV",
    "figures/fig1_distribution.png": "Chưa sinh, cần dữ liệu thật",
    "figures/fig2_comparison.png": "Chưa sinh, cần dữ liệu thật",
    "paper/main.tex": "Khung LaTeX, chưa có kết quả chính",
    "paper/references.bib": "Nguồn nền đã dùng trong proposal",
    **{f"paper/sections/{name}.tex": "Khung bản thảo" for name in ["00-abstract", "01-introduction", "02-related-work", "03-method", "04-results", "05-discussion", "06-threats", "07-conclusion"]},
    "paper/output/paper_final.pdf": "Chưa tạo bản cuối, cần hoàn tất nghiên cứu",
    "paper/quality/ai_check_log.md": "Ghi hỗ trợ thực tế, chưa có kiểm tra detector",
    "presentation/slides_proposal.pptx": "Ngoài phạm vi theo yêu cầu bỏ slide",
    "presentation/slides_proposal.pdf": "Ngoài phạm vi theo yêu cầu bỏ slide",
    "presentation/slides_final.pptx": "Ngoài phạm vi theo yêu cầu bỏ slide",
    "presentation/slides_final.pdf": "Ngoài phạm vi theo yêu cầu bỏ slide",
    "notes.md": "Đã lập sổ quyết định/lỗi",
}


def legacy_csv(path):
    text = path.read_text(encoding="utf-8-sig").lstrip("\r\n")
    first = text.splitlines()[0] if text else ""
    delimiter = "\t" if "\t" in first else ","
    reader = csv.DictReader(text.splitlines(keepends=True), delimiter=delimiter)
    rows = list(reader)
    columns = {h.strip().casefold() for h in reader.fieldnames or []}
    malformed = sum(None in row or any(value is None for value in row.values()) for row in rows)
    return rows, columns, delimiter, malformed


def link(path):
    return quote(str(path).replace("\\", "/"), safe="/-._")


def member_inventory():
    result = []
    for name, relative in MEMBERS:
        folder = ROOT / relative
        counts, missing_columns, delimiters = {}, set(), set()
        missing_files = []
        for filename in ["01_all_records.csv", "02_after_screening_v1.csv", "03_final_included.csv"]:
            path = folder / filename
            if not path.exists():
                path = folder / "search-data" / filename
            if not path.exists():
                missing_files.append(filename)
                continue
            rows, columns, delimiter, malformed = legacy_csv(path)
            counts[filename] = len(rows)
            delimiters.add("TSV" if delimiter == "\t" else "CSV")
            if filename == "01_all_records.csv":
                missing_columns |= {"record_id", "source", "seed"} - columns
            if malformed:
                missing_files.append(f"{filename}, {malformed} hàng cần kiểm cấu trúc")
        for filename in ["search-log.md", "prisma-flow.md", "evidence-table.md", "crosscheck.md", "rq-check.md"]:
            if not (folder / filename).exists():
                missing_files.append(filename)
        pdfs = len(list(folder.rglob("*.pdf")))
        archive_entries, lfs_pending = 0, 0
        for archive in folder.rglob("*.zip"):
            with archive.open("rb") as handle:
                pointer = handle.read(80).startswith(b"version https://git-lfs.github.com/spec/v1")
            if pointer:
                lfs_pending += 1
            elif zipfile.is_zipfile(archive):
                with zipfile.ZipFile(archive) as bundle:
                    archive_entries += sum(name.lower().endswith(".pdf") for name in bundle.namelist())
        crosscheck = folder / "crosscheck.md"
        crosscheck_state = "chưa có"
        if crosscheck.exists():
            content = crosscheck.read_text(encoding="utf-8-sig")
            crosscheck_state = "khung PENDING" if "Trạng thái PENDING" in content else "có hồ sơ, cần đọc kết luận"
        result.append({"name": name, "folder": relative, "counts": counts, "missing_columns": sorted(missing_columns), "missing_files": missing_files, "format": "/".join(sorted(delimiters)), "pdfs": pdfs, "archive_pdfs": archive_entries, "lfs_pending": lfs_pending, "crosscheck": crosscheck_state})
    return result


def deliverable_state(path, description):
    if not path.exists():
        return description if description.startswith(("Chưa", "Ngoài")) else "THIẾU FILE"
    if description == "CSV":
        rows, _, _, malformed = legacy_csv(path)
        return f"Có {len(rows)} hàng dữ liệu, {malformed} hàng cần kiểm" if rows else "Khung CSV, 0 hàng dữ liệu"
    if description == "LOG":
        return "PENDING, chưa có log chạy" if path.read_text(encoding="utf-8").startswith("PENDING") else "Có log, cần đối chiếu provenance"
    if description == "NB":
        notebook = json.loads(path.read_text(encoding="utf-8"))
        ran = any(cell.get("execution_count") is not None or cell.get("outputs") for cell in notebook["cells"] if cell["cell_type"] == "code")
        return "Có output notebook, cần kiểm provenance" if ran else "Khung notebook, chưa chạy"
    return description


def render():
    date = datetime.now(timezone(timedelta(hours=7))).strftime("%d/%m/%Y")
    lines = ["# Tình trạng cấu trúc hồ sơ nghiên cứu", "", f"Ngày kiểm {date}. Sinh bằng scripts/audit_repository.py trên checkout hiện tại. Số hàng CSV là inventory hiện vật, không phải số included đã dedup chung. Có file template không đồng nghĩa hoàn thành học phần.", "", "## Hồ sơ từng thành viên", "", "| Thành viên và đường dẫn hiện hành | Hàng 01 / 03 | Cột chuẩn còn thiếu ở 01 | PDF lưu trong repo | Crosscheck |", "|---|---|---|---|---|"]
    members = member_inventory()
    for member in members:
        count = member["counts"]
        paper = f"{member['pdfs']} PDF trực tiếp, {member['archive_pdfs']} PDF trong ZIP"
        if member["lfs_pending"]:
            paper += f", {member['lfs_pending']} ZIP mới là LFS pointer"
        lines.append(f"| [{member['name']}](../{link(member['folder'])}/) | {count.get('01_all_records.csv', '?')} / {count.get('03_final_included.csv', '?')} | {', '.join(member['missing_columns']) or 'Đủ tên cột, chưa xác minh mọi ô'} | {paper} | {member['crosscheck']} |")
    lines += ["", "Thư mục cá nhân đang dùng tên lịch sử gồm nguồn, MSSV hoặc nhiều cấp. Cây mẫu yêu cầu tên thật không dấu và /SLR; lần bổ sung này giữ các đường dẫn đã có để tránh đổi hàng loạt liên kết. CSV của Dũng ở search-data/, PDF của Dần ở paper/paper/, ZIP của Thuận nằm trong papers/. Các đường dẫn này được rà như hiện vật tương đương, không nhân bản corpus.", "", "Audit nhận biết tên cột lịch sử không phân biệt hoa/thường, ví dụ Source tương ứng source; tên cột chính xác và giá trị từng ô vẫn cần đồng bộ khi khóa dữ liệu nhóm. Các tên rq_check.md của Thuận/Dần có file rq-check.md dẫn về nguyên bản. Bản rq-check Dương được bổ sung từ đúng file nguồn nhóm đã nhận.", "", "## Vấn đề cá nhân còn mở", ""]
    for member in members:
        issues = list(member["missing_files"])
        if member["missing_columns"]:
            issues.append("cần đồng bộ cột " + ", ".join(member["missing_columns"]) + " có truy vết")
        if member["pdfs"] + member["archive_pdfs"] == 0:
            issues.append("chưa có PDF đọc được trong checkout; danh mục/URL và LFS pointer cần kiểm riêng")
        if member["crosscheck"] == "khung PENDING":
            issues.append("chưa có kết quả kiểm chéo độc lập")
        if member["format"] == "TSV":
            issues.append("dữ liệu phân cách tab dù đuôi .csv")
        lines.append(f"- {member['name']}: {'; '.join(issues) if issues else 'đã có các tên file cơ bản; nội dung và kết luận vẫn cần xác nhận.'}")
    lines += ["", "## Hiện vật theo các mốc RBL", "", "| Đường dẫn | Trạng thái |", "|---|---|"]
    for relative, description in DELIVERABLES.items():
        path = ROOT / relative
        state = deliverable_state(path, description)
        target = f"[{relative}](../{link(relative)})" if path.exists() else relative
        lines.append(f"| {target} | {state} |")
    lines += ["", "## Các việc cần dữ liệu hoặc xác nhận thật", "", "1. Áp IC/EC gốc từ workbook: IC-Y từ 2020, IC-T và EC-N đúng định nghĩa; rà các quyết định lệch và hòa giải PRISMA theo ID/DOI.", "2. Hoàn tất cột provenance còn thiếu và biên bản kiểm chéo độc lập, xác nhận khả năng đọc PDF từng bài.", "3. Xác nhận phiên bản RQ: B3 workbook gốc là Accuracy Flawfinder/Cppcheck trên 50 cặp, draft hiện có là CWE; cần hồ sơ đổi nếu giữ nhánh CWE, rồi khóa thiết kế và manifest.", "4. Chạy pipeline, đối chiếu số đếm và mẫu số, hoàn thiện kiểm định thăm dò Fisher/Holm, xuất figures từ kết quả thật.", "5. Viết kết quả/thảo luận, kiểm nguồn và xuất paper cuối. Slide tiếp tục ngoài phạm vi hiện tại.", "", "Các mục trên chưa được đánh dấu hoàn tất chỉ bằng cách tạo một file cùng tên.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    text = render()
    if args.write:
        output = ROOT / "team-synthesis/repository-status.md"
        output.write_text(text, encoding="utf-8")
        print(f"Saved {output}")
    else:
        print(text)
