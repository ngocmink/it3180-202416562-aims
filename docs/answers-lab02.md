# Câu hỏi thảo luận – Lab 02

## 1. Vì sao cần đồng bộ với `master` trước khi gửi Pull Request?

Trong lúc mình code trên nhánh riêng, các thành viên khác có thể đã merge thêm PR vào `master`. Nếu không `git fetch origin` rồi cập nhật (`merge` hoặc `rebase`) từ `origin/master` trước, PR rất dễ dính conflict hoặc chạy lỗi khi ghép chung với code mới của nhóm.

Đồng bộ sớm giúp tự xử lý xung đột trên máy mình và chạy lại test trên đúng trạng thái sắp được merge, đỡ mất công người review phải đợi mình sửa đi sửa lại.

## 2. Khi nào không được dùng `git rebase`?

Không nên rebase các nhánh dùng chung như `master`, `release/*`, hoặc nhánh tính năng mà người khác cũng đang checkout về làm chung. Lý do là rebase viết lại lịch sử và tạo ra toàn bộ commit SHA mới. Nếu đẩy lên bằng `push --force`, lịch sử giữa các máy sẽ lệch nhau, dễ đè mất commit của bạn cùng nhóm.

Em chỉ dùng rebase trên các commit cục bộ chưa push, hoặc nhánh cá nhân mình chắc chắn chỉ một mình mình đụng tới (và khi push thì dùng `--force-with-lease`).

## 3. Nhánh `feature/*` khác `topic/*` như thế nào?

Nhánh `feature/*` dành cho các chức năng trực tiếp của phần mềm, có ảnh hưởng đến hành vi chạy và thường cần thêm unit test (ví dụ `feature/cart-print`, `feature/search-by-title`, `feature/discount`).

Nhánh `topic/*` dành cho các đầu việc hỗ trợ không phải tính năng sản phẩm, chẳng hạn cấu hình repo, viết tài liệu, tạo template PR, chuẩn bị release hay thiết lập CI (ví dụ `topic/pr-template`, `topic/use-case-diagram`, `topic/ci-unit-tests`). Cả hai loại đều tạo từ `master` và merge lại vào `master` qua PR.

## 4. So sánh ba kiểu merge trên GitHub

| Tiêu chí | Merge commit | Squash and merge | Rebase and merge |
| --- | --- | --- | --- |
| Giữ từng commit chi tiết | Có | Không (gộp lại thành 1 commit) | Có (nhưng đổi SHA mới) |
| Lịch sử tuyến tính | Không (có nhánh rẽ) | Có | Có |
| Revert cả tính năng | 1 lệnh (`git revert -m 1 <sha>`) | 1 lệnh (`git revert <sha>`) | Phải revert từng commit lẻ |
