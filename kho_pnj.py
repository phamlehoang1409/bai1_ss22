def make_stock():
    return [
        ("PNJ1003", "Nhẫn vàng 18K"),
        ("PNJ1008", "Dây chuyền bạc"),
        ("PNJ1012", "Bông tai kim cương"),
        ("PNJ1017", "Lắc tay vàng trắng"),
        ("PNJ1021", "Mặt dây ngọc trai"),
        ("PNJ1026", "Nhẫn cưới 14K"),
        ("PNJ1030", "Vòng tay bạc"),
    ]


def normalize_code(raw_code):
    if not isinstance(raw_code, str):
        return None
    code = raw_code.strip().upper()
    if len(code) == 7 and code.startswith("PNJ") and code[3:].isascii() and code[3:].isdigit():
        return code
    return None


def binary_search(items, raw_code):
    code = normalize_code(raw_code)
    if code is None:
        return None, 0
    lo = 0
    hi = len(items) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        cur = items[mid][0]
        if cur == code:
            return mid, steps
        elif cur < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, steps


def lookup_product(items, raw_code):
    code = normalize_code(raw_code)
    if code is None:
        return False, "Mã sản phẩm phải có dạng PNJ và 4 chữ số"
    idx, steps = binary_search(items, code)
    if idx == -1:
        return True, f"Không có {code} ({steps} lần xét)"
    found_code, found_name = items[idx]
    return True, f"Tìm thấy {found_code} | {found_name} ở vị trí {idx} ({steps} lần xét)"


def add_product(items, raw_code, raw_name):
    code = normalize_code(raw_code)
    if code is None:
        return False, -1, "Mã sản phẩm phải có dạng PNJ và 4 chữ số"
    lo = 0
    hi = len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        cur = items[mid][0]
        if cur == code:
            return False, -1, f"Mã sản phẩm đã có: {code}"
        elif cur < code:
            lo = mid + 1
        else:
            hi = mid - 1
    name = raw_name.strip() if isinstance(raw_name, str) else ""
    if not (1 <= len(name) <= 30):
        return False, -1, "Tên sản phẩm phải có từ 1 đến 30 ký tự"
    items.insert(lo, (code, name))
    return True, lo, f"Đã thêm {code} ở vị trí {lo}"
