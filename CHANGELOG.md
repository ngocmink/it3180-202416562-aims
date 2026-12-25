# Changelog

Mọi thay đổi đáng chú ý của dự án **AIMS-mini** được ghi nhận theo chuẩn [Keep a Changelog](https://keepachangelog.com/vi/1.1.0/) và đánh số theo [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-25
### Added
- `Cart.sort_by_title()` và `Cart.sort_by_cost()` kèm unit test
- Hàm `search_by_category()` trong `aims/search.py` kèm unit test

## [1.0.1] - 2026-12-25
### Fixed
- `search_by_title()` không phân biệt hoa thường (#22)

## [1.0.0] - 2026-12-25
### Added
- Mẫu Pull Request `.github/pull_request_template.md` và sơ đồ use case `docs/use-case.md`
- `Cart.print_cart()` kèm xử lý trường hợp giỏ hàng trống
- Hàm `search_by_title()` trong `aims/search.py`
- `Cart.total_cost_with_discount(percent)` kèm kiểm tra miền giá trị `0..100`
- Bộ unit test `tests/test_cart.py` (4 tests)
- Việt hóa thông báo thêm đĩa vào giỏ hàng
- Tài liệu trả lời câu hỏi thảo luận `docs/answers-lab01.md` – `docs/answers-lab03.md`

### Fixed
- Lỗi off-by-one cho phép thêm đĩa DVD thứ 21 vào giỏ hàng (`MAX_NUMBERS_ORDERED = 20`, #8)
- Công thức tính tổng tiền sau giảm giá và xác thực phần trăm hợp lệ
