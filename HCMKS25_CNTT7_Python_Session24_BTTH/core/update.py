def update(menu):
    while True:
            new_id = input('Nhập vào id sản phẩm cần cập nhật:  ').upper().strip()
            if new_id == "":
                print('id SP NOT NULL!')
                continue
            is_found = True
            for drink in menu:
                if new_id == drink.code:
                    is_found = False
                    drink.toggle_available()
                    print(f'Đã cập nhật trạng thái món: {new_id}')
                    print(f'Trạng thái hiện tại: {drink.is_available}')
                    break
            if is_found:
                print('Không tìm thấy sản phẩm!')
                continue
            break