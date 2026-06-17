def show_menu(menu):
    if len(menu) == 0:
        print('DANH SÁCH RỖNG!')
        return
    print('DANH SÁCH ĐỒ UỐNG')
    for drink in menu:
        print(f'MÃ ĐỒ UỐNG: {drink.code:<4} | Tên Đồ Uống: {drink.name:<10} | Giá: {drink.price:<5} | Trạng thái: {"ĐANG BÁN" if drink.is_available else 'Ngừng bán'} ')