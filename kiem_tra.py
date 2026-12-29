import os
import random
import subprocess
import sys
import time

from kho_pnj import add_product, binary_search, lookup_product, make_stock


def check_lookup_and_bounds():
    items = make_stock()
    ok, msg = lookup_product(items, "PNJ1017")
    assert ok and msg == "Tìm thấy PNJ1017 | Lắc tay vàng trắng ở vị trí 3 (1 lần xét)"

    ok, msg = lookup_product(items, "pnj1003")
    assert ok and msg == "Tìm thấy PNJ1003 | Nhẫn vàng 18K ở vị trí 0 (3 lần xét)"

    ok, msg = lookup_product(items, "  pnj1030 ")
    assert ok and msg == "Tìm thấy PNJ1030 | Vòng tay bạc ở vị trí 6 (3 lần xét)"

    ok, msg = lookup_product(items, "PNJ1020")
    assert ok and msg == "Không có PNJ1020 (3 lần xét)"

    ok, msg = lookup_product(items, "PNJ0001")
    assert ok and msg == "Không có PNJ0001 (3 lần xét)"

    ok, msg = lookup_product(items, "PNJ9999")
    assert ok and msg == "Không có PNJ9999 (3 lần xét)"

    ok, msg = lookup_product([], "PNJ1003")
    assert ok and msg == "Không có PNJ1003 (0 lần xét)"

    ok, msg = lookup_product(items, "ABC1234")
    assert not ok and msg == "Mã sản phẩm phải có dạng PNJ và 4 chữ số"
    print("Đạt mục 1: Tra cứu đầu, giữa, cuối, không có và kho rỗng")


def check_add_sorted():
    empty = []
    ok, pos, msg = add_product(empty, "pnj1010", "Nhẫn bạc")
    assert ok and pos == 0 and msg == "Đã thêm PNJ1010 ở vị trí 0"
    assert empty == [("PNJ1010", "Nhẫn bạc")]

    items = make_stock()
    ok, pos, msg = add_product(items, "PNJ1000", "Lắc chân")
    assert ok and pos == 0 and msg == "Đã thêm PNJ1000 ở vị trí 0"

    ok, pos, msg = add_product(items, "PNJ9999", "Dây vàng")
    assert ok and pos == 8 and msg == "Đã thêm PNJ9999 ở vị trí 8"

    ok, pos, msg = add_product(items, "PNJ1020", "Khuyên tai")
    assert ok and pos == 5 and msg == "Đã thêm PNJ1020 ở vị trí 5"

    ok, pos, msg = add_product(items, "pnj1003", "Trùng")
    assert not ok and pos == -1 and msg == "Mã sản phẩm đã có: PNJ1003"

    ok, pos, msg = add_product(items, "PNJ2000", "   ")
    assert not ok and pos == -1 and msg == "Tên sản phẩm phải có từ 1 đến 30 ký tự"

    ok, pos, msg = add_product(items, "PNJ2000", "A" * 31)
    assert not ok and pos == -1 and msg == "Tên sản phẩm phải có từ 1 đến 30 ký tự"

    ok, pos, msg = add_product(items, "PNJ12", "Tên")
    assert not ok and pos == -1 and msg == "Mã sản phẩm phải có dạng PNJ và 4 chữ số"

    codes = [code for code, _ in items]
    assert codes == sorted(codes)
    print("Đạt mục 2: Thêm giữ đúng thứ tự và chặn dữ liệu sai")


def check_performance():
    items = [(f"PNJ{i:04d}", f"SP {i}") for i in range(1000, 10000)]
    rng = random.Random(42)
    queries = [f"PNJ{rng.randint(900, 10100):04d}" for _ in range(20000)]
    start = time.perf_counter()
    max_steps = 0
    for q in queries:
        _, steps = binary_search(items, q)
        if steps > max_steps:
            max_steps = steps
    elapsed = time.perf_counter() - start
    assert max_steps <= 14
    assert elapsed < 2.0
    print(f"Đạt mục 3: 20.000 lần tra trên 9.000 mã trong {elapsed:.3f}s, tối đa {max_steps} lần xét")


def check_cli():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    main_path = os.path.join(base_dir, "main.py")
    script_input = "\n".join([
        "1",
        "2", "PNJ1017",
        "2", "pnj1003",
        "2", "PNJ1030",
        "2", "PNJ1020",
        "2", "BAD12",
        "3", "pnj1000", "Lắc chân",
        "3", "PNJ1003", "Trùng",
        "3", "PNJ1050", "",
        "9",
        "4",
        "",
    ])
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [sys.executable, main_path],
        input=script_input,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env,
        timeout=10,
    )
    assert result.returncode == 0
    out = result.stdout
    expected_texts = [
        "0. PNJ1003 | Nhẫn vàng 18K",
        "6. PNJ1030 | Vòng tay bạc",
        "Tìm thấy PNJ1017 | Lắc tay vàng trắng ở vị trí 3 (1 lần xét)",
        "Tìm thấy PNJ1003 | Nhẫn vàng 18K ở vị trí 0 (3 lần xét)",
        "Tìm thấy PNJ1030 | Vòng tay bạc ở vị trí 6 (3 lần xét)",
        "Không có PNJ1020 (3 lần xét)",
        "Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số",
        "Đã thêm PNJ1000 ở vị trí 0",
        "Lỗi: Mã sản phẩm đã có: PNJ1003",
        "Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự",
        "Kho có 8 sản phẩm. Tạm biệt!",
    ]
    for text in expected_texts:
        assert text in out, f"Thiếu: {text}"
    print("Đạt mục 4: Chạy thử giao diện main.py")


if __name__ == "__main__":
    check_lookup_and_bounds()
    check_add_sorted()
    check_performance()
    check_cli()
    print("Hoàn thành cả 4 mục kiểm tra")
