from core.show import show_menu
from core.add_product import add_product
from core.update import update
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__pride = price
        self.is_available = True


    @property
    def price(self):
        return self.__pride
    

    
    def toggle_available(self):
        self.is_available = False


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

# CHỨC NĂNG 1


# CHỨC NĂNG 2





while True:
    title = f'=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ==='
    choice = input(f"""
{title}
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình
{'=' * len(title)}
Chọn chức năng: """)
    match choice:
        case "1":
            show_menu(menu)
        case "2":
            add_product(menu, Drink)
        case "3":
            update(menu)
        case "4":
            print('Cảm ơn bạn đã sử dụng tính năng')
            break
        case _:
            print('Lựa chọn không hợp lệ vui lòng nhập lại!')