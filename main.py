"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_list(customers):
    """Menu phụ xem danh sách: toàn bộ hoặc một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    way = input("Chọn cách xem: ").strip()
    if way == "1":
        print(customers.to_text())
        print("Tổng: " + str(customers.count()) + " khách")
    elif way == "2":
        start_text = input("Từ vị trí: ")
        for position, code in page(customers, start_text):
            print(str(position) + ". " + code)
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # hết dữ liệu nhập: thoát gọn, không báo lỗi
            break

        if choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        try:
            if choice == "1":
                view_list(customers)
            elif choice == "2":
                code, position = deposit(customers, input("Mã khách: "))
                print("Đã nhận cọc của " + code + ", vị trí " + str(position) + ".")
            elif choice == "3":
                text = input("Mã khách: ")
                position_text = input("Vị trí chèn: ")
                code, position = prioritize(customers, text, position_text)
                print("Đã chèn " + code + " vào vị trí " + str(position) + ".")
            elif choice == "4":
                code, position = cancel_at(customers, input("Vị trí cần hủy: "))
                print("Đã hủy suất của " + code + " (vị trí " + str(position) + ").")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # lỗi dữ liệu nhập: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi: " + str(error))
        except EOFError:
            break


if __name__ == "__main__":
    main()
