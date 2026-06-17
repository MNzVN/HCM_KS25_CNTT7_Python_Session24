def add_product(menu, Drink):
    while True:
        new_id = input('Nhập mã mới: ').strip().upper()
        if new_id == "":
            print('id không được để trống!')
            continue
        is_found = True
        for drink in menu:
            if new_id == drink.code:
                is_found = False
                break
        if is_found == False:
            print('Mã sản phẩm bị trùng với sản phẩm có trong menu!')
            continue

        new_name = input('Nhập tên món: ')
        while True:
            new_price = input('Nhập giá bán mới: ')
            if new_price == "":
                print('Giá không được để trống!')
                continue 
            try:
                new_price = int(new_price)
                if new_price < 0:
                    print('Giá bán phải lớn hơn 0!')
                    continue
            except ValueError:
                print('Giá phải là số nguyên!')
                continue
            break

        new_menu = Drink(new_id, new_name, new_price)
        menu.append(new_menu)
        print('Thêm thành công')
        break