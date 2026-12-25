# Câu hỏi thảo luận – Lab 05

## 1. Vì sao ở Phần A chưa gắn tag `v1.1.0` ngay khi tạo `release/lab05`?

Tag một khi đã đẩy lên GitHub thì xem như cố định, không xóa hay dời sang commit khác. Lúc mới cắt `release/lab05` ở Phần A, bản này chưa phát hành chính thức nên chưa vội gắn tag. Nhờ vậy khi phát hiện lỗi `search_by_title` ảnh hưởng cả `release/lab05`, em vẫn kịp cherry-pick bản sửa vào nhánh đó rồi mới gắn tag `v1.1.0`. Nếu lỡ gắn tag sớm thì sau khi vá bắt buộc phải nâng lên `v1.1.1`.

## 2. Ưu và nhược điểm của upstream first so với release first

| Cách làm | Ưu điểm | Nhược điểm |
| --- | --- | --- |
| Upstream first (sửa trên `master` trước, cherry-pick xuống `release/*`) | Không sợ quên sửa trên nhánh chính nên tránh bị lặp lại lỗi cũ ở bản sau | Khi `master` đã đổi cấu trúc quá xa so với bản cũ, việc tái hiện lỗi và backport xuống release cũ khá vất vả |
| Release first (sửa trên `release/*` trước, cherry-pick về `master` và nhánh khác) | Tái hiện và kiểm tra bản vá ngay trên đúng phiên bản người dùng đang chạy, không vướng code tính năng mới | Dễ bỏ sót việc đưa bản sửa sang `master` hoặc nhánh release khác nếu không kiểm tra kỹ sau đó |

## 3. Nếu quên đưa bản sửa sang `release/lab05`, lệnh nào sẽ phát hiện ra?

Có ba cách kiểm tra nhanh:

- Chạy `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"`: nếu đủ thì phải thấy 2 bản (một trên `master`, một trên `release/lab05`); thiếu trên nhánh nào sẽ thấy ngay.
- Chạy `git cherry -v origin/release/lab05 origin/release/lab04` (hoặc đối chiếu với `origin/master`): commit sửa lỗi chưa có ở `release/lab05` sẽ vẫn mang dấu `+`.
- Chạy vòng lặp kiểm tra trực tiếp hành vi tìm `"lion"` trong `"The Lion King"` trên 3 ref `v1.0.1`, `v1.1.0` và `master`: nhánh nào quên vá sẽ in ra `0` thay vì `1`.
