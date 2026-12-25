# Câu hỏi thảo luận – Lab 04

## 1. Vì sao chuẩn bị phát hành (nâng `__version__`, viết `CHANGELOG.md`) trên `master` trước, không sửa trực tiếp trên nhánh `release`? (Slide 47)
- `master` là nguồn sự thật duy nhất (single source of truth) cho quá trình phát triển tiếp theo; nếu chỉ nâng số phiên bản và viết `CHANGELOG` trên `release/lab04`, nhánh `master` sẽ bị thiếu ghi nhận lịch sử phát hành.
- Chuẩn bị trên `master` qua PR đảm bảo mọi thay đổi được review, kiểm thử và giúp `release/lab04` khi cắt ra là **ảnh chụp sạch (clean baseline)** đúng như trạng thái đã kiểm toán — không cần sửa thêm gì trên nhánh đóng băng.

## 2. Vì sao `release/*` không bao giờ merge ngược vào `master`? (Slide 9 & 52)
- Nhánh `release/*` đại diện cho **một dòng bảo trì riêng** (ví dụ `1.0.x`), có thể chứa các commit chỉ dành cho bản phát hành cũ (như `chore: bump version to 1.0.1`).
- Nếu merge ngược `release/*` vào `master` (đang ở `1.1.0`), số phiên bản và `CHANGELOG` trên `master` sẽ xung đột hoặc bị kéo lùi.
- Thay vào đó, mọi bản sửa lỗi trên `release/*` (hotfix) được đưa sang `master` bằng **`git cherry-pick -x`** chỉ lấy đúng commit sửa lỗi.

## 3. So sánh Release Flow (học phần) với GitFlow (Slide 52)
| Tiêu chí | Release Flow (học phần) | GitFlow |
| --- | --- | --- |
| Nhánh sống lâu dài | `master` + các `release/*` | `main` + `develop` |
| Nhánh tính năng tạo từ / merge vào | `master` / `master` | `develop` / `develop` |
| Mục đích `release/*` | Đóng băng baseline từng bản nộp, nhận hotfix | Chuẩn bị phát hành tạm thời rồi merge vào cả `main` và `develop` và xóa |
| Độ phức tạp | Gọn nhẹ, dễ áp dụng cho BTL/sprint | Nhiều nhánh song song hơn, phù hợp phát hành định kỳ phức tạp |

## 4. Vì sao lên `1.0.0` mà không phải `0.4.0`? (Slide 46 & 52)
- Theo **Semantic Versioning (SemVer)**, các phiên bản `0.y.z` (`v0.1.0`–`v0.3.0`) biểu thị giai đoạn phát triển đầu, API/cấu trúc chưa ổn định.
- Từ Lab 04, AIMS-mini đã có đầy đủ cấu trúc gói `aims/`, các chức năng cốt lõi (`Cart`, `print_cart`, `search_by_title`, `total_cost_with_discount`), bộ unit test tự động và quy trình phát hành ổn định -> nâng lên mốc **`1.0.0`** để đánh dấu baseline sản phẩm ổn định đầu tiên.
