import re


class MenuItem:
    # Class Attribute
    service_charge = 0.0

    def __init__(self, item_code, item_name, base_price):
        self.item_code = item_code
        self.item_name = item_name.title()
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available

    @property
    def status(self):
        return "Đang bán" if self.__is_available else "Hết hàng"

    def get_listed_price(self):
        return int(
            self.__base_price +
            (self.__base_price * MenuItem.service_charge)
        )

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    @staticmethod
    def is_valid_item_id(item_code):
        return bool(re.fullmatch(r"[A-Z]{2}\d{2}", item_code))

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate


menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]


def find_item(item_code):
    for item in menu_db:
        if item.item_code == item_code:
            return item
    return None


def view_menu():
    print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")

    for index, item in enumerate(menu_db, start=1):
        print(
            f"{index}. Mã: {item.item_code} | "
            f"Tên: {item.item_name:<15} | "
            f"Trạng thái: {item.status:<10} | "
            f"Giá niêm yết: {item.get_listed_price():,} VNĐ"
        )


def add_new_item():
    print("\n--- THÊM MÓN MỚI VÀO MENU ---")

    item_code = input("Nhập mã món: ").strip().upper()

    if not MenuItem.is_valid_item_id(item_code):
        print("\nMã món không hợp lệ!")
        print(
            "Mã món phải gồm 2 chữ cái in hoa "
            "và 2 chữ số. Ví dụ: CF01."
        )
        return

    if find_item(item_code):
        print("\nMã món đã tồn tại!")
        return

    item_name = input("Nhập tên món: ").strip()

    try:
        base_price = int(input("Nhập giá gốc: "))
    except ValueError:
        print("Giá tiền không hợp lệ!")
        return

    if base_price <= 0:
        print("Giá tiền phải lớn hơn 0!")
        return

    new_item = MenuItem(item_code, item_name, base_price)
    menu_db.append(new_item)

    print("\nThêm món mới thành công!")


def update_status():
    print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")

    item_code = input("Nhập mã món cần cập nhật: ").strip().upper()

    item = find_item(item_code)

    if not item:
        print("Không tìm thấy món!")
        return

    item.toggle_availability()

    if item.is_available:
        print(
            f">> Đã cập nhật {item.item_name} "
            f"thành ĐANG BÁN!"
        )
    else:
        print(
            f">> Đã cập nhật {item.item_name} "
            f"thành HẾT HÀNG!"
        )


def update_price():
    print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")

    item_code = input("Nhập mã món cần đổi giá: ").strip().upper()

    item = find_item(item_code)

    if not item:
        print("Không tìm thấy món!")
        return

    try:
        new_price = int(input("Nhập giá tiền mới: "))
    except ValueError:
        print("Giá tiền không hợp lệ!")
        return

    old_price = item.base_price

    item.base_price = new_price

    if item.base_price != old_price:
        print("Cập nhật giá gốc thành công!")


def update_service_charge():
    print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")

    print(
        f"Phụ phí hiện tại: "
        f"{MenuItem.service_charge * 100:.0f}%"
    )

    try:
        new_rate = float(
            input(
                "Nhập phụ phí mới. "
                "Ví dụ 0.1 tương ứng 10%: "
            )
        )
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    if new_rate < 0:
        print("Phụ phí không được âm!")
        return

    MenuItem.update_service_charge(new_rate)

    print("Cập nhật phụ phí dịch vụ thành công!")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            view_menu()

        elif choice == "2":
            add_new_item()

        elif choice == "3":
            update_status()

        elif choice == "4":
            update_price()

        elif choice == "5":
            update_service_charge()

        elif choice == "6":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "Rikkei Coffee!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()