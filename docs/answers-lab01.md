# Câu hỏi thảo luận – Lab 01

## 1. Cấu hình `--global` được lưu ở đâu? Khác gì so với `--local`? (Slide 19)
- **`--global`** được lưu trong tệp cấu hình riêng của người dùng hệ điều hành (`~/.gitconfig`, trên Windows là `C:\Users\<user>\.gitconfig`). Cấu hình này áp dụng mặc định cho **mọi repository** của người dùng đó trên máy.
- **`--local`** (mặc định khi chạy `git config`) được lưu trong `.git/config` của **từng repository cụ thể**.
- **Độ ưu tiên:** `--local` ghi đè `--global` (và `--global` ghi đè `--system`). Do đó có thể đặt email cá nhân ở `--global` và đặt email trường (`@sis.hust.edu.vn`) ở `--local` cho repo môn học.

## 2. Vì sao dùng `git mv` thay vì xóa rồi tạo lại tệp? (Slide 26)
- `git mv dvd.py aims/dvd.py` thực hiện đồng thời đổi tên tệp trên working tree và đưa cả thao tác xóa cũ + thêm mới vào staging area.
- Git nhận diện chính xác trạng thái là **renamed** (đặc biệt trên tab *Files changed* của Pull Request thay vì xóa + thêm toàn bộ), giúp review rõ ràng hơn.
- Khi tra cứu lịch sử với `git log --follow -- aims/cart.py`, toàn bộ commit trước khi di chuyển vẫn được nối liền mạch (quan trọng cho kiểm toán cấu hình và `git blame`).

## 3. `release/lab01` có phải là baseline không? (Slide 26)
- **Có.** Trong Quản lý cấu hình phần mềm (SCM), *baseline* là một phiên bản đã được thống nhất/đóng băng để làm mốc bàn giao hoặc tham chiếu và chỉ thay đổi qua quy trình kiểm soát.
- Nhánh `release/lab01` được cắt ra từ `master` tại thời điểm nộp bài Lab 01 để đóng băng phiên bản đã nộp (sau đó ở Lab 04 sẽ được gắn thêm annotated tag bất biến `v0.1.0`). Lưu ý thêm: *nhánh* `release/lab01` có thể tiến lên nếu có `hotfix`, còn *tag* `v0.1.0` không bao giờ di chuyển.

## 4. Vì sao không commit thẳng lên `master` dù làm một mình? (Slide 26)
- **Giữ `master` luôn ở trạng thái ổn định** (có thể chạy/phát hành bất cứ lúc nào); mọi thử nghiệm hay chỉnh sửa đều được cô lập trên nhánh riêng (`refactor/*`, `feature/*`, `topic/*`).
- **Tạo lịch sử và bằng chứng thay đổi rõ ràng** thông qua mô tả Pull Request (mục đích, thay đổi, cách kiểm thử) và cho phép tự review lại diff trước khi merge.
- **Khả năng hoàn tác dễ dàng:** khi gộp qua merge commit, có thể `git revert -m 1 <sha>` cả một nhóm thay đổi chỉ bằng một lệnh.
- **Rèn thói quen quy trình chuẩn** sẵn sàng khi làm nhóm (nơi `master` luôn bật branch protection) và khi tích hợp CI/CD chạy test tự động trên mỗi PR.
