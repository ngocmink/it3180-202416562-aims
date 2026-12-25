# Câu hỏi thảo luận – Lab 04

## 1. Vì sao chuẩn bị phát hành trên `master` trước rồi mới tạo nhánh `release`?

Mỗi đợt release thường cần chỉnh số phiên bản (`__version__`) và cập nhật `CHANGELOG.md`. Nếu làm trực tiếp trên nhánh `release/lab04` thì `master` sẽ thiếu mất thông tin của bản phát hành đó, về sau rất dễ lệch giữa hai nhánh.

Làm bước này qua một PR trên `master` trước giúp kiểm tra, chạy test đàng hoàng rồi mới cắt `release/lab04`. Nhánh release tạo ra khi đó sạch ngay từ commit đầu, không phải sửa lặt vặt thêm nữa.

## 2. Vì sao `release/*` không merge ngược về `master`?

Một nhánh `release/*` đại diện cho một dòng phiên bản riêng đang được đóng băng hoặc bảo trì (ví dụ `1.0.x`). Về sau nó sẽ chứa những commit chỉ áp dụng cho dòng cũ, như commit đổi phiên bản lên `1.0.1` trong Lab 05. Nếu merge ngược cả nhánh đó về `master` (đang ở `1.1.0`), số phiên bản và changelog sẽ bị đè hoặc phát sinh conflict không đáng có.

Khi cần đưa một bản vá lỗi từ `release/*` sang `master`, cách chuẩn là dùng `git cherry-pick -x <FIX_SHA>` để chỉ lấy đúng phần sửa lỗi.

## 3. Khác biệt giữa Release Flow trong học phần và GitFlow

| Tiêu chí | Release Flow (học phần) | GitFlow |
| --- | --- | --- |
| Nhánh duy trì lâu dài | `master` và các nhánh `release/*` | `main` và `develop` |
| Nhánh tính năng tách từ / merge về | `master` | `develop` |
| Vai trò của `release/*` | Chốt baseline từng lần nộp và bảo trì riêng từng phiên bản | Nhánh chuẩn bị phát hành tạm, merge vào `main` & `develop` rồi xóa |
| Mức độ phức tạp | Gọn, dễ dùng cho BTL và các sprint ngắn | Nhiều nhánh song song hơn, hợp sản phẩm phát hành định kỳ phức tạp |

## 4. Vì sao Lab 04 nâng lên `1.0.0` mà không phải `0.4.0`?

Theo Semantic Versioning, dải phiên bản `0.y.z` (như `v0.1.0` đến `v0.3.0` ở Lab 01–03) dùng cho giai đoạn đầu khi cấu trúc gói và các hàm vẫn còn thay đổi liên tục. Đến Lab 04, AIMS-mini đã ổn định về cấu trúc package `aims/`, có đủ các hàm cơ bản (`print_cart`, `search_by_title`, `total_cost_with_discount`), có bộ unit test chạy ổn định và quy trình đóng gói rõ ràng nên em đánh mốc `1.0.0` cho bản ổn định đầu tiên.
