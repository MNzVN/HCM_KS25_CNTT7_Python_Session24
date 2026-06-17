"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================

1. Class Attributes (Thuộc tính Lớp):
   - _vat_rate
     Ý nghĩa: Thuế suất VAT áp dụng chung cho toàn bộ nhà hàng.
     Giá trị mặc định: 0.08 (8%).

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public:
     + table_id: Mã bàn ăn.
     + capacity: Sức chứa tối đa của bàn.

   - Quyền Private:
     + __current_bill: Tổng tiền tạm tính hiện tại của bàn.

3. Methods (Các Phương thức):
   - __init__(self, table_id, capacity)
     + Khởi tạo mã bàn, sức chứa.
     + Khởi tạo hóa đơn = 0.

   - @property:
     + current_bill: Trả về hóa đơn hiện tại.
     + status: Trả về trạng thái bàn.
     + final_payment: Tính tổng tiền gồm VAT.

   - Instance Methods:
     + order_dish(amount):
       Cộng tiền món ăn vào hóa đơn.

     + cancel_dish(amount):
       Giảm trừ hóa đơn.

     + checkout():
       Thanh toán và trả bàn về trạng thái trống.

   - Class Methods:
     + update_vat_rate(cls, new_rate):
       Cập nhật VAT cho toàn hệ thống.

   - Static Methods:
     + is_valid_table_id(table_id):
       Kiểm tra mã bàn hợp lệ.
===================================================================
"""


class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.table_id = table_id.upper()
        self.capacity = capacity
        self.__current_bill = 0

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        return (
            "Có khách"
            if self.__current_bill > 0
            else "Đang trống"
        )

    @property
    def final_payment(self):
        return int(
            self.__current_bill * (1 + BistroTable._vat_rate)
        )

    def order_dish(self, amount):
        if amount <= 0:
            return False

        self.__current_bill += amount
        return True

    def cancel_dish(self, amount):
        if amount <= 0:
            return -1

        if amount > self.__current_bill:
            return 0

        self.__current_bill -= amount
        return 1

    def checkout(self):
        total = self.final_payment
        subtotal = self.__current_bill
        self.__current_bill = 0
        return subtotal, total

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls._vat_rate = new_rate

    @staticmethod
    def is_valid_table_id(table_id):
        table_id = table_id.upper()
        return table_id.startswith("TB") and len(table_id) >= 3


table_records = [
    BistroTable("TB01", 4),
    BistroTable("TB02", 2),
    BistroTable("TB03", 8)
]


def find_table(table_id):
    table_id = table_id.upper()

    if not BistroTable.is_valid_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return None

    for table in table_records:
        if table.table_id == table_id:
            return table

    print("Không tìm thấy bàn!")
    return None


def show_tables():
    print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")

    for index, table in enumerate(table_records, start=1):
        print(
            f"{index}. Mã bàn: {table.table_id} | "
            f"Sức chứa: {table.capacity} người | "
            f"Tạm tính: {table.current_bill:,}đ | "
            f"Trạng thái: {table.status}"
        )

    print("----------------------------------")


def order_dish_menu():
    print("\n--- GỌI MÓN MỚI ---")

    table_id = input("Nhập mã bàn gọi món: ").strip().upper()
    table = find_table(table_id)

    if not table:
        return

    try:
        amount = int(
            input("Nhập giá tiền món ăn mới: ")
        )

        if amount <= 0:
            print(
                "Vui lòng nhập số tiền là một số nguyên dương!"
            )
            return

    except ValueError:
        print(
            "Vui lòng nhập số tiền là một số nguyên dương!"
        )
        return

    table.order_dish(amount)

    print(
        f">> Thành công: Đã ghi nhận món ăn "
        f"{amount:,}đ vào Bàn '{table.table_id}'."
    )
    print(
        f">> Số tiền tạm tính hiện tại của bàn: "
        f"{table.current_bill:,}đ."
    )


def cancel_dish_menu():
    print("\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---")

    table_id = input(
        "Nhập mã bàn cần hủy món: "
    ).strip().upper()

    table = find_table(table_id)

    if not table:
        return

    try:
        amount = int(
            input(
                "Nhập giá trị món muốn giảm trừ: "
            )
        )

        if amount <= 0:
            print(
                "Vui lòng nhập số tiền là một số nguyên dương!"
            )
            return

    except ValueError:
        print(
            "Vui lòng nhập số tiền là một số nguyên dương!"
        )
        return

    result = table.cancel_dish(amount)

    if result == 0:
        print(
            "Lỗi: Số tiền giảm trừ vượt quá giá trị "
            "hóa đơn hiện tại!"
        )
        return

    print(
        f">> Thành công: Đã giảm trừ "
        f"{amount:,}đ khỏi Bàn '{table.table_id}' "
        f"do sự cố bếp."
    )

    print(
        f">> Số tiền tạm tính còn lại: "
        f"{table.current_bill:,}đ."
    )

    if table.current_bill == 0:
        print(
            f">> Bàn '{table.table_id}' hiện đã "
            f"chuyển về trạng thái Đang trống."
        )


def update_vat_menu():
    print(
        "\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---"
    )

    print(
        f"[HỆ THỐNG] Thuế suất VAT hiện tại là: "
        f"{BistroTable._vat_rate * 100:.0f}% "
        f"({BistroTable._vat_rate})"
    )

    try:
        new_rate = float(
            input(
                "Nhập thuế suất VAT mới "
                "(ví dụ: 0.1 cho 10%): "
            )
        )

        if not (0 <= new_rate <= 0.2):
            raise ValueError

    except ValueError:
        print("Tỷ lệ thuế không hợp lệ!")
        return

    BistroTable.update_vat_rate(new_rate)

    print(
        f"\n>> Thông báo: Rikkei Bistro cập nhật "
        f"thuế suất VAT mới ở mức "
        f"{new_rate * 100:.0f}% thành công!"
    )


def checkout_menu():
    print("\n--- THANH TOÁN HÓA ĐƠN ---")

    table_id = input(
        "Nhập mã bàn thanh toán: "
    ).strip().upper()

    table = find_table(table_id)

    if not table:
        return

    if table.current_bill == 0:
        print(
            "Lỗi: Bàn này hiện đang trống, "
            "không có hóa đơn để thanh toán!"
        )
        return

    subtotal, total = table.checkout()

    print(
        f"\n--- HÓA ĐƠN THANH TOÁN "
        f"BÀN {table.table_id} ---"
    )

    print(f"Số tiền món ăn: {subtotal:,}đ")

    print(
        f"Thuế suất VAT áp dụng: "
        f"{BistroTable._vat_rate * 100:.0f}%"
    )

    print(
        f"Tổng tiền cần thanh toán "
        f"(gồm thuế): {total:,}đ"
    )

    print("-----------------------------------")

    print(
        f">> Thanh toán thành công! "
        f"Bàn '{table.table_id}' đã được dọn sạch "
        f"và chuyển sang trạng thái Đang trống."
    )


def main():
    while True:
        print(
            "\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - "
            "RIKKEI BISTRO ====="
        )
        print(
            "1. Hiển thị sơ đồ & Trạng thái bàn ăn"
        )
        print(
            "2. Gọi món mới (Tăng tiền hóa đơn)"
        )
        print(
            "3. Hủy món / Giảm trừ hóa đơn "
            "(Sự cố nhà bếp)"
        )
        print(
            "4. Cập nhật thuế suất VAT "
            "toàn nhà hàng"
        )
        print(
            "5. Thanh toán hóa đơn & "
            "Trả bàn trống"
        )
        print("6. Thoát chương trình")
        print(
            "====================================="
            "================"
        )

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        if choice == "1":
            show_tables()

        elif choice == "2":
            order_dish_menu()

        elif choice == "3":
            cancel_dish_menu()

        elif choice == "4":
            update_vat_menu()

        elif choice == "5":
            checkout_menu()

        elif choice == "6":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "điều phối bàn ăn Rikkei Bistro!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()