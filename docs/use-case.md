# Sơ đồ Use Case – AIMS-mini

Tài liệu mô tả các chức năng chính của ứng dụng AIMS-mini.

```mermaid
flowchart LR
    Customer(["Khách hàng"])
    UC1["Thêm DVD vào giỏ hàng"]
    UC2["Xóa DVD khỏi giỏ hàng"]
    UC3["Xem chi tiết giỏ hàng (print_cart)"]
    UC4["Tính tổng tiền (có / không giảm giá)"]
    UC5["Tìm kiếm DVD theo tiêu đề"]
    UC6["Tìm kiếm DVD theo thể loại"]
    UC7["Sắp xếp giỏ hàng"]

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
    Customer --> UC5
    Customer --> UC6
    Customer --> UC7
```

## Mô tả ngắn
- **Thêm/xóa DVD:** tối đa `MAX_NUMBERS_ORDERED = 20` đĩa trong mỗi giỏ hàng.
- **Xem giỏ hàng:** hiển thị danh sách và tổng tiền, hoặc thông báo khi giỏ rỗng.
- **Tìm kiếm & sắp xếp:** hỗ trợ tra cứu theo tiêu đề/thể loại và sắp xếp theo tiêu đề/giá.
