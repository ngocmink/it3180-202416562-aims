# Câu hỏi thảo luận – Lab 01

## 1. Cấu hình `--global` được lưu ở đâu và khác gì so với `--local`?

Cấu hình `--global` được lưu trong file `.gitconfig` ở thư mục người dùng (trên Windows là `C:\Users\<tên-user>\.gitconfig`) và áp dụng cho toàn bộ repo của người đó trên máy. Còn `--local` (mặc định khi gõ `git config`) chỉ nằm trong `.git/config` của đúng repo hiện tại.

Về thứ tự ưu tiên, `--local` ghi đè `--global` và `--global` ghi đè `--system`. Nhờ vậy em có thể để email cá nhân ở mức global, còn các repo bài tập trên trường thì cấu hình riêng email `@sis.hust.edu.vn` ở mức local cho khỏi nhầm.

## 2. Vì sao nên dùng `git mv` thay vì xóa rồi tạo lại file?

Khi chạy `git mv dvd.py aims/dvd.py`, Git vừa đổi vị trí file trong thư mục làm việc vừa đưa sẵn cả thay đổi cũ và mới vào staging area. Trên tab Files changed của Pull Request, Git sẽ ghi nhận đây là thao tác đổi tên (renamed) chứ không phải xóa hết rồi thêm lại cả file, nhìn dễ review hơn hẳn.

Quan trọng hơn là giữ được lịch sử. Khi chạy `git log --follow -- aims/cart.py`, em vẫn xem tiếp được các commit từ thời file còn nằm ở thư mục gốc. Nếu xóa đi tạo lại bằng tay rồi chỉnh sửa nhiều, rất dễ bị đứt mạch lịch sử khi cần truy vết bằng `git blame`.

## 3. `release/lab01` có phải là baseline không?

Có. Trong quản lý cấu hình phần mềm, baseline là phiên bản đã chốt lại ở một mốc bàn giao để làm tham chiếu, không tùy tiện sửa trực tiếp. Ở đây nhánh `release/lab01` được tạo từ `master` lúc nộp bài Lab 01 nên chính là baseline của bài này.

Có một điểm cần phân biệt giữa nhánh release và tag: sau này ở Lab 04 em có gắn thêm annotated tag `v0.1.0` tại đầu `release/lab01`. Nếu có lỗi cần vá gấp thì nhánh `release/lab01` vẫn có thể tiến thêm commit hotfix qua PR, còn tag `v0.1.0` thì giữ nguyên cố định, không bao giờ dời đi.

## 4. Vì sao làm một mình vẫn không nên commit thẳng lên `master`?

Lý do chính là giữ `master` luôn ở trạng thái chạy được. Mọi chỉnh sửa dù nhỏ em đều tách ra nhánh riêng (`refactor/*`, `feature/*`, `topic/*`), kiểm tra lại diff qua Pull Request rồi mới merge vào. Cách này giúp mình tự soát lại code trước khi gộp, đồng thời sau này muốn bỏ cả một phần thay đổi chỉ cần `git revert -m 1 <sha>` của merge commit đó là xong.

Ngoài ra, lúc làm bài tập lớn theo nhóm hay dùng CI/CD, `master` kiểu gì cũng bị khóa branch protection. Tập quen quy trình tạo nhánh và mở PR ngay từ bài cá nhân giúp đỡ lúng túng khi ghép nhóm.
