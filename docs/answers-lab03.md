# Câu hỏi thảo luận – Lab 03

## 1. Merge base là gì? (Slide 43)
- **Merge base** (tổ tiên chung gần nhất) của hai nhánh `A` và `B` là commit gần nhất mà cả `A` và `B` cùng xuất phát (có thể tìm bằng `git merge-base A B`).
- Git thực hiện *three-way merge* bằng cách so sánh cả nhánh `A` lẫn nhánh `B` với **merge base**:
  - Dòng chỉ thay đổi ở một bên -> tự động nhận thay đổi đó.
  - Dòng thay đổi **khác nhau ở cả hai bên** so với merge base -> xảy ra **merge conflict**.

## 2. Vì sao trên `master` và `release/*` phải dùng `git revert` thay vì `git reset`? (Slide 42–43)
- `master` và `release/*` là các nhánh công khai/chia sẻ và được bảo vệ bằng branch protection (chặn force push).
- **`git reset`** dời con trỏ nhánh về trước và **viết lại lịch sử** -> phá vỡ lịch sử chung của cả nhóm, đòi hỏi `push --force` và làm mất dấu kiểm toán (audit trail) trong SCM.
- **`git revert`** tạo ra một **commit mới** đảo ngược thay đổi của commit cũ -> **không viết lại lịch sử**, giữ nguyên bằng chứng quá trình thay đổi, an toàn khi đẩy qua Pull Request (với merge commit phải dùng `git revert -m 1 <sha>` để chỉ định mainline parent).

## 3. Phân biệt `reset --soft`, `--mixed`, `--hard` và `git reflog`
| Lệnh | Tác động | Phạm vi dùng |
| --- | --- | --- |
| `git reset --soft HEAD~1` | Bỏ commit, giữ thay đổi ở **Staging area** | Sửa/gộp commit chưa push |
| `git reset --mixed HEAD~1` (mặc định) | Bỏ commit, đưa thay đổi về **Working directory** | Chọn lại file cần add trước khi commit |
| `git reset --hard HEAD~1` | Bỏ commit và **xóa luôn thay đổi** ở Staging & Working dir | Hủy hẳn commit nháp cục bộ |
| `git reflog` | Xem nhật ký di chuyển của `HEAD` | Cứu lại commit "đã mất" sau `reset --hard` |
