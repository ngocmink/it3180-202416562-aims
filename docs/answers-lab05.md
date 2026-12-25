# Câu hỏi thảo luận – Lab 05

## 1. Vì sao ở Phần A chưa gắn tag `v1.1.0`? (Slide 60)
- **Tag là bất biến** — một khi đã gắn và chia sẻ thì không xóa, không di chuyển.
- Ở Phần A, `release/lab05` mới được chuẩn bị nhưng chưa phát hành chính thức; do đó khi phát hiện lỗi `search_by_title` ảnh hưởng cả `release/lab05`, ta vẫn đưa bản sửa vào `release/lab05` rồi mới gắn tag `v1.1.0`.
- Nếu lỡ gắn tag `v1.1.0` trước đó rồi, bản vá tiếp theo bắt buộc phải nâng phiên bản thành **`v1.1.1`**.

## 2. Ưu, nhược điểm của *upstream first* (Microsoft Release Flow) so với *release first* (Lab học phần)? (Slide 64)
| Mô hình | Ưu điểm | Nhược điểm |
| --- | --- | --- |
| **Upstream first** (sửa trên `master`, cherry-pick xuống `release/*`) | Không bao giờ quên sửa trên nhánh chính (tránh hồi quy ở phiên bản sau); lịch sử `master` luôn đi đầu | Nếu cần vá khẩn cấp một bản cũ trong khi `master` đã đổi kiến trúc quá xa, việc tái hiện và backport khó hơn |
| **Release first** (sửa từ `release/*`, cherry-pick về `master` và các `release/*` khác) | Tái hiện & xác minh bản vá trực tiếp trên đúng môi trường bản đã phát hành; không dính tính năng chưa phát hành của `master` | Dễ **quên lan truyền** bản vá sang `master` hoặc các dòng release khác nếu thiếu bước kiểm toán |

## 3. Nếu quên lan truyền bản sửa sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện? (Slide 61 & 64)
- **`git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"`**: chỉ thấy 1 bản thay vì 2 (thiếu bản trên `release/lab05`).
- **`git cherry -v origin/release/lab05 origin/master`** (hoặc so với `origin/release/lab04`): liệt kê commit sửa lỗi vẫn còn dấu `+` (chưa có bản tương đương trong `release/lab05`).
- **Vòng lặp kiểm tra hành vi trên 3 ref** (`v1.0.1`, `v1.1.0`, `master`): `v1.1.0` sẽ in ra `0` thay vì `1`.
