# Câu hỏi thảo luận – Lab 02

## 1. Vì sao phải đồng bộ `master` trước khi gửi Pull Request? (Slide 35)
- Nhánh tính năng thường được tạo từ một commit `master` cũ hơn; trong lúc phát triển song song, đồng đội có thể đã merge các thay đổi khác vào `master`.
- Đồng bộ (`git fetch origin && git merge origin/master` hoặc `git rebase origin/master`) giúp **phát hiện và giải quyết xung đột (conflict) ngay trên máy cá nhân**, đồng thời **kiểm thử tích hợp** với phiên bản mới nhất trước khi reviewer mất thời gian duyệt.
- Đảm bảo nguyên tắc SCM: *"thứ được review & test chính là thứ sẽ được tích hợp vào `master`"*.

## 2. Khi nào KHÔNG được dùng `git rebase`? (Slide 35)
- **Không bao giờ rebase các nhánh công khai/đã chia sẻ** như `master`, `release/*`, hoặc nhánh tính năng đang có người khác cùng pull và phát triển tiếp.
- Lý do: `rebase` tạo ra các **commit SHA mới** (viết lại lịch sử), làm lệch lịch sử giữa máy bạn và các thành viên khác, buộc phải `push --force` và dễ gây mất commit hoặc xung đột dây chuyền.
- Chỉ nên `rebase` trên commit/nhánh cục bộ chưa chia sẻ (hoặc nhánh cá nhân riêng biệt và cập nhật bằng `--force-with-lease`).

## 3. Nhánh `feature/*` khác `topic/*` như thế nào? (Slide 35)
- **`feature/*`** dùng cho các **tính năng chức năng của sản phẩm** (ví dụ: `feature/cart-print`, `feature/search-by-title`, `feature/discount`), thường có tác động trực tiếp đến hành vi phần mềm và cần unit test.
- **`topic/*`** dùng cho các **công việc chủ đề phi tính năng** như tài liệu, cấu hình, mẫu PR, CI/CD, chuẩn bị phát hành (ví dụ: `topic/pr-template`, `topic/use-case-diagram`, `topic/prepare-release-1.0.0`, `topic/ci-unit-tests`).
- Cả hai đều được cắt từ `master` và merge trở lại `master` qua Pull Request.

## 4. So sánh 3 kiểu merge trên GitHub (Slide 34)
| Tiêu chí | Merge commit | Squash and merge | Rebase and merge |
| --- | --- | --- | --- |
| Giữ commit chi tiết | Có | Không (gộp thành 1 commit) | Có (SHA mới) |
| Lịch sử tuyến tính | Không (có nhánh rẽ) | Có | Có |
| Revert cả tính năng | 1 lệnh (`git revert -m 1 <sha>`) | 1 lệnh (`git revert <sha>`) | Phải revert từng commit |
