from kho_pnj import add_product, lookup_product, make_stock


def print_menu():
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def show_stock(items):
    if not items:
        print("Kho trống")
        return
    for i, (code, name) in enumerate(items):
        print(f"{i}. {code} | {name}")


def main():
    items = make_stock()
    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break
        if choice == "1":
            show_stock(items)
        elif choice == "2":
            try:
                raw_code = input("Mã sản phẩm: ")
            except EOFError:
                break
            ok, message = lookup_product(items, raw_code)
            if ok:
                print(message)
            else:
                print(f"Lỗi: {message}")
        elif choice == "3":
            try:
                raw_code = input("Mã sản phẩm: ")
                raw_name = input("Tên sản phẩm: ")
            except EOFError:
                break
            ok, _, message = add_product(items, raw_code, raw_name)
            if ok:
                print(message)
            else:
                print(f"Lỗi: {message}")
        elif choice == "4":
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lỗi: Vui lòng chọn từ 1 đến 4")
        print()


if __name__ == "__main__":
    main()
