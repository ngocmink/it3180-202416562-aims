# Câu hỏi thảo luận – Lab 03

## 1. Merge base là gì?

Merge base là commit tổ tiên chung gần nhất mà hai nhánh cùng tách ra, có thể xem nhanh bằng lệnh `git merge-base <nhánh-A> <nhánh-B>`.

Khi merge, Git so sánh thay đổi ở cả nhánh A lẫn nhánh B với merge base (three-way merge). Nếu một dòng chỉ có một bên sửa thì Git tự gộp; nếu cả hai bên đều sửa khác nhau trên cùng dòng (hoặc vùng dòng sát nhau) so với merge base thì sẽ phát sinh merge conflict để người lập trình tự quyết định.

## 2. Vì sao trên `master` và `release/*` phải dùng `git revert` thay vì `git reset`?

`master` và `release/*` là các nhánh chung đã chia sẻ cho cả nhóm (và thường bật branch protection chặn force push). Lệnh `git reset` lùi con trỏ nhánh về sau, tức là xóa bớt lịch sử cũ; nếu dùng trên nhánh chung sẽ làm lệch lịch sử với các máy khác và mất dấu vết đã từng có thay đổi đó.

Trong khi đó, `git revert` giữ nguyên lịch sử cũ và tạo thêm một commit mới đảo ngược lại thay đổi trước đó. Cách này đi qua Pull Request bình thường và không ảnh hưởng tới ai đang pull code. Với merge commit cần thêm cờ `-m 1` để báo Git biết nhánh chính là parent thứ nhất.

## 3. Phân biệt nhanh các chế độ `git reset` và `git reflog`

| Lệnh | Thay đổi nằm ở đâu sau khi chạy | Trường hợp thường dùng |
| --- | --- | --- |
| `git reset --soft HEAD~1` | Giữ lại trong staging area | Bỏ commit gần nhất để sửa message hoặc gộp commit |
| `git reset --mixed HEAD~1` (mặc định) | Đưa về working directory | Muốn chọn lọc lại file cần `git add` |
| `git reset --hard HEAD~1` | Xóa cả ở staging và working directory | Bỏ hẳn thay đổi nháp trên nhánh cục bộ |
| `git reflog` | Không đổi code, chỉ liệt kê lịch sử di chuyển của `HEAD` | Tìm lại SHA commit lỡ tay làm mất sau `reset --hard` |
