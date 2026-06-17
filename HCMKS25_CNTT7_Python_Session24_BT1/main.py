# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Private Attribute

    # Thêm món vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Property chỉ cho phép đọc
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính tổng tiền sau VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Class Method cập nhật VAT cho toàn hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


# ===== KỊCH BẢN KIỂM CHỨNG =====

# Tạo hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# Thử gian lận sửa tổng tiền
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp tổng tiền hóa đơn!")

# Cập nhật VAT xuống 8% cho toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

# In kết quả
print(f"\nTổng tiền gốc Bàn 1: {order_table1.total_amount:,.0f} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill():,.0f} VNĐ")

print(f"\nTổng tiền gốc Bàn 2: {order_table2.total_amount:,.0f} VNĐ")
print(f"Tổng tiền Bàn 2 (sau VAT): {order_table2.calculate_final_bill():,.0f} VNĐ")

print(f"\nThuế VAT Bàn 1: {order_table1.vat_rate * 100:.0f}%")
print(f"Thuế VAT Bàn 2: {order_table2.vat_rate * 100:.0f}%")