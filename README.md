# SWT301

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
