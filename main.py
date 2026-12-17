
"""Chương trình menu đơn thuốc An Khang."""

from don_thuoc import (
    make_book,
    add_order,
    orders_of,
    top_medicine,
    cancel_order
)


def show_menu():
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    book = make_book()

    while True:
        show_menu()

        try:
            choice = int(input("Chọn chức năng (1-4): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
            continue

        if choice == 1:
            phone = input("Số điện thoại: ")
            thuoc = input("Thuốc: ")

            try:
                ma_don = add_order(book, phone, thuoc)
                print(f"Đã tạo đơn {ma_don}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 2:
            phone = input("Số điện thoại: ")
            print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")

            try:
                sub_choice = int(input("Chọn: "))
            except ValueError:
                print("Lựa chọn không hợp lệ.")
                continue

            try:
                if sub_choice == 1:
                    ds_don = orders_of(book, phone)
                    print("Các đơn:", ", ".join(ds_don))

                elif sub_choice == 2:
                    result = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {result[0]} ({result[1]})")

                else:
                    print("Lựa chọn không hợp lệ.")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 3:
            ma_don = input("Mã đơn cần hủy: ")

            try:
                phone = cancel_order(book, ma_don)
                print(f"Đã hủy đơn của khách {phone}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 4:
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
