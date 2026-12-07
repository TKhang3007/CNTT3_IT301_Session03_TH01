"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total = 0
    # Cộng tiền thu hộ của tất cả đơn
    for order in orders:
        total += order[3]
    return len(orders), total


def find_order(orders, code):
    """Tìm đơn theo mã, không phân biệt hoa thường.
    Trả về (đơn tìm thấy hoặc None, số lần so sánh mã).
    """
    target_code = code.strip().upper()
    comparisons = 0
    # Tìm kiếm tuần tự từ đầu danh sách
    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == target_code:
            return order, comparisons
    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn mới. Nếu dữ liệu sai thì báo ValueError."""
    # Chuẩn hóa dữ liệu
    new_code = code.strip().upper()
    new_name = name.strip()
    new_district = district.strip()
    # Kiểm tra mã đơn trống
    if not new_code:
        raise ValueError("Mã đơn không được để trống")
    # Kiểm tra mã đơn đã tồn tại
    for order in orders:
        if order[0].strip().upper() == new_code:
            raise ValueError(f"Mã đơn {new_code} đã tồn tại")
    # Kiểm tra người nhận
    if not new_name:
        raise ValueError("Người nhận không được để trống")
    # Kiểm tra quận
    if not new_district:
        raise ValueError("Quận không được để trống")
    # Kiểm tra và chuyển tiền thu hộ sang số nguyên
    try:
        cod = int(cod_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    # Chỉ thêm khi tất cả dữ liệu hợp lệ
    new_order = [new_code, new_name, new_district, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Đếm số đơn theo quận, không phân biệt hoa thường."""
    target_district = district.strip().casefold()
    count = 0
    for order in orders:
        if order[2].strip().casefold() == target_district:
            count += 1
    return count
