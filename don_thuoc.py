
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""
import re

def make_book():
    """Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}

    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)

    return book



def parse_items(text):
    """Chuyển chuỗi thuốc thành list (mã thuốc, số lượng)."""
    result = []
    seen = set()

    for item in text.split(","):
        item = item.strip()

        # Định dạng: MÃ_THUỐC x SỐ_LƯỢNG
        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)",
            item
        )

        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        ma_thuoc = match.group(1).upper()
        so_luong = int(match.group(2))

        if not 1 <= so_luong <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        if ma_thuoc in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {ma_thuoc}")

        seen.add(ma_thuoc)
        result.append((ma_thuoc, so_luong))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả về mã đơn."""
    # Xóa toàn bộ khoảng trắng trong số điện thoại
    phone = "".join(phone_text.split())

    # Kiểm tra số điện thoại
    if len(phone) != 10 or not phone.startswith("0") or not phone.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    # Kiểm tra thuốc trước khi cấp mã
    items = parse_items(items_text)

    # Chỉ cấp mã khi dữ liệu hợp lệ
    ma_don = f"DT{book['next']:04d}"

    book["orders"][ma_don] = {
        "phone": phone,
        "items": items
    }

    book["by_phone"].setdefault(phone, []).append(ma_don)

    book["next"] += 1

    return ma_don


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo."""
    phone = "".join(phone_text.split())

    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return list(book["by_phone"][phone])


def top_medicine(book, phone_text):
    """Trả về thuốc mua nhiều nhất và tổng số lượng."""
    phone = "".join(phone_text.split())
    order_ids = book["by_phone"].get(phone, [])

    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}

    for ma_don in order_ids:
        thong_tin = book["orders"][ma_don]

        for ma_thuoc, so_luong in thong_tin["items"]:
            if ma_thuoc not in totals:
                totals[ma_thuoc] = 0

            totals[ma_thuoc] += so_luong

    return max(totals.items(), key=lambda item: item[1])


def cancel_order(book, order_text):
    """Hủy đơn và trả về số điện thoại khách."""
    ma_don = order_text.strip().upper()

    if ma_don not in book["orders"]:
        raise ValueError(f"Không có đơn {ma_don}")

    thong_tin = book["orders"].pop(ma_don)
    phone = thong_tin["phone"]

    book["by_phone"][phone].remove(ma_don)

    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
