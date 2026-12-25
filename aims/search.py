"""Các hàm tìm kiếm DVD trong AIMS-mini."""


def search_by_category(items, category):
    """Tìm các đĩa DVD theo thể loại (không phân biệt hoa thường)."""
    target = category.lower()
    return [dvd for dvd in items if dvd.category.lower() == target]


def search_by_title(items, keyword):
    """Tìm các đĩa DVD có tiêu đề chứa từ khóa."""
    return [dvd for dvd in items if keyword.lower() in dvd.title.lower()]
