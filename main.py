"""Chương trình menu dòng lệnh quản lý hạn dùng Pharmacity. Chạy: python main.py"""
from han_dung import make_lots, add_lot, sort_by_expiry, next_to_sell, expired


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    """Có sẵn. In từng lô "L04 | Siro ho | 2026-08-05"."""
    for code, drug, date in lots:
        print("%s | %s | %s" % (code, drug, date))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    lots = make_lots()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match(choice):
            case "1":
                # Xếp trên bản chép rồi in ra, không đổi thứ tự kho
                show_lots(sort_by_expiry(lots))

            case "2":
                try:
                    code_input = input("Mã lô: ")
                    drug_input = input("Tên thuốc: ")
                    date_input = input("Hạn dùng (YYYY-MM-DD): ")
                    new_code = add_lot(lots, code_input, drug_input, date_input)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Đã nhập lô {new_code}")

            case "3":
                try:
                    lot = next_to_sell(lots)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Xuất lô {lot[0]} ({lot[1]}, hạn {lot[2]})")

            case "4":
                try:
                    today_input = input("Ngày kiểm tra (YYYY-MM-DD): ")
                    rows = expired(lots, today_input)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                if len(rows) == 0:
                    print("Không có lô hết hạn")
                else:
                    show_lots(rows)

            case "5":
                print(f"Còn {len(lots)} lô trong kho. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
