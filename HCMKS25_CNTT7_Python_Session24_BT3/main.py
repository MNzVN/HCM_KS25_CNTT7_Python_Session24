import re


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000
        self.__points += earned_points

        upgraded = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned_points, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value


def find_card(cards, card_id):
    for card in cards:
        if card.card_id == card_id:
            return card
    return None


def show_members(cards):
    print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

    if not cards:
        print("Chưa có thành viên nào.")
        return

    for index, card in enumerate(cards, start=1):
        print(
            f"{index}. Mã: {card.card_id} | "
            f"Tên: {card.name:<20} | "
            f"Điểm: {card.points:<3} | "
            f"Hạng: {card.tier}"
        )


def register_member(cards):
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip().upper()

    if find_card(cards, card_id):
        print("\nMã thẻ đã tồn tại trong hệ thống!")
        print("Vui lòng kiểm tra lại.")
        return

    if not MemberCard.is_valid_card_id(card_id):
        print("\nMã thẻ không hợp lệ!")
        print("Định dạng đúng: RC01, RC02, RC99...")
        return

    name = input("Nhập tên khách hàng: ").strip()

    new_card = MemberCard(card_id, name)
    cards.append(new_card)

    print("\nĐăng ký thẻ thành viên thành công!")
    print(f"Mã thẻ: {new_card.card_id}")
    print(f"Tên khách hàng: {new_card.name}")
    print(f"Điểm ban đầu: {new_card.points}")
    print(f"Hạng thẻ: {new_card.tier}")


def earn_points_menu(cards):
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip().upper()

    card = find_card(cards, card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    earned_points, upgraded = card.earn_points(bill_amount)

    print(f"\nKhách hàng: {card.name}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm được tích: {earned_points}")
    print(f"Tổng điểm hiện tại: {card.points}")

    if upgraded:
        print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

    print(f"Hạng thẻ hiện tại: {card.tier}")


def redeem_points_menu(cards):
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    card_id = input("Nhập mã thẻ: ").strip().upper()

    card = find_card(cards, card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    success, discount = card.redeem_points(points_to_use)

    if success:
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(
            f"Khách hàng được giảm giá "
            f"{discount:,} VNĐ vào hóa đơn!"
        )
        print(f"Số điểm còn lại: {card.points}")
        print(f"Hạng thẻ hiện tại: {card.tier}")
    else:
        print("\nKhông thể đổi điểm!")
        print(
            "Số điểm muốn sử dụng vượt quá "
            "số điểm hiện có."
        )
        print(f"Điểm hiện tại của khách: {card.points}")
        print("Điểm cũ được giữ nguyên:")
        print(f"Số điểm sau giao dịch: {card.points}")


def update_point_value_menu():
    print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    try:
        new_value = int(
            input("Nhập tỷ giá mới cho 1 điểm: ")
        )
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    if new_value <= 0:
        print("Tỷ giá phải lớn hơn 0!")
        return

    MemberCard.update_point_value(new_value)

    print("\nCập nhật tỷ giá thành công!")
    print(
        f"Tỷ giá mới: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )


def main():
    cards = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]

    cards[0]._MemberCard__points = 150
    cards[0]._MemberCard__tier = "VIP"

    cards[1]._MemberCard__points = 20

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            show_members(cards)

        elif choice == "2":
            register_member(cards)

        elif choice == "3":
            earn_points_menu(cards)

        elif choice == "4":
            redeem_points_menu(cards)

        elif choice == "5":
            update_point_value_menu()

        elif choice == "6":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "thẻ thành viên Rikkei Coffee!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()