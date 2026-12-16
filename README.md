# SWT301

Hồ sơ nhánh đề xuất CWE trên Big-Vul với Flawfinder. [Đối chiếu IC/EC gốc](team-synthesis/ic-ec-source-note.md) ghi rõ thiết kế Accuracy hai công cụ ở workbook ban đầu và phần khác với nhánh CWE hiện có. [Tình trạng cấu trúc và phần còn thiếu](team-synthesis/repository-status.md) phân biệt tài liệu đã có, khung chuẩn bị và kết quả chưa thực hiện.

## Hồ sơ nghiên cứu

- RBL-1, [tiêu chí IC/EC](team-synthesis/ie_criteria.md), [review protocol](team-synthesis/review-protocol.md), [authorship](team-synthesis/authorship.md), [evidence gộp](team-synthesis/evidence-table-merged.md), [PRISMA lịch sử](team-synthesis/prisma-team.md), [bản đồ PICO](team-synthesis/rq-evidence-map.md).
- RBL-2, [RQ Validation](team-synthesis/rq-validation.md) và [bốn gap cùng lý do lựa chọn](team-synthesis/gap-proposals.md).
- RBL-3, [proposal Việt](team-synthesis/proposal.md) và [proposal Anh](team-synthesis/proposal_en.docx).
- Khung RBL-4, [nguồn dữ liệu](data/raw/README.md), [hướng dẫn script](scripts/README.md), [kết quả/log](results/README.md) và [quyết định kỹ thuật](notes.md).
- Khung RBL-5, [bản thảo LaTeX](paper/README.md), [figures](figures/README.md). [Trạng thái slide](presentation/README.md) theo yêu cầu hiện tại.

## Đóng góp qua GitHub

1. Tạo nhánh `feature/<ten-cong-viec>` từ `main` cho mỗi phần việc.
2. Commit với email Git đã liên kết với tài khoản GitHub của người thực hiện. Tiêu đề bắt đầu bằng `[FEAT]`, `[FIX]`, `[DOCS]`, `[TEST]`, `[REFACTOR]` hoặc `[CHORE]`, rồi ghi rõ việc đã làm và tài liệu hoặc phần nội dung liên quan. Ví dụ `[FIX] Sửa lệnh push trong README.md`.
3. Push nhánh và mở pull request vào `main`. Check **Check branch and commits** kiểm tra tên nhánh, tiêu đề từng commit và hiển thị các file đã thay đổi để nhóm review.

```sh
git switch main
git pull --ff-only
git switch -c feature/fix-readme
# Sau khi sửa file
git add -- README.md
git commit -m "[FIX] Sửa lệnh push trong README.md"
git push -u origin feature/fix-readme
```

Mỗi thành viên cần đạt ít nhất **10% số commit được tính trên `main`**. Sau khi pull request được merge, kiểm tra lại ở [Insights → Contributors](https://github.com/nhutruong47/SWT301/graphs/contributors). Khi một pull request có commit của nhiều thành viên, dùng **Create a merge commit** để giữ các commit gốc của từng người.
