orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

def show_orders(order_list):
    if not order_list:
        print("[Lỗi]: Danh sách đơn hàng đang trống!")
        return

    print("-" * 75)
    print(f"{'MÃ ĐƠN':<10}{'TÊN ĐẠI LÝ':<25}{'GIÁ TRỊ':<20}{'TRẠNG THÁI':<10}")
    print("-" * 75)

    for o in order_list:
        print(f"{o['id']:<10}{o['name']:<25}{o['price']:<20}{o['status']:<10}")

    print("-" * 75)


def create_order(order_list):
    order_id = input("Nhập mã đơn hàng: ").strip()

    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    for o in order_list:
        if o['id'] == order_id:
            print("[Lỗi-ERR-01]: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên đại lý: ").strip()

    if not name:
        print("[Lỗi]: Tên đại lý không được để trống!")
        return

    while True:
        try:
            price = float(input("Nhập giá trị đơn hàng: "))
            if price <= 0:
                print("[Lỗi-ERR-02]: Giá trị đơn hàng phải > 0!")
            else:
                break
        except:
            print("[Lỗi]: Vui lòng nhập số hợp lệ!")

    order_list.append({
        'id': order_id,
        'name': name,
        'price': price,
        'status': 'Unpaid'
    })

    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo!")


def update_payment_status(order_list):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for o in order_list:
        if o['id'] == order_id:
            if o['status'] == 'Paid':
                print("[Lỗi-ERR-04]: Đơn hàng này đã được thanh toán trước đó!")
                return

            o['status'] = 'Paid'
            print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật ĐÃ THANH TOÁN!")
            return

    print(f"Không tìm thấy đơn hàng nào có mã {order_id}!")


def calculate_financials(order_list):
    total = 0

    for o in order_list:
        if o['status'] == 'Paid':
            total += o['price']

    if total >= 100_000_000:
        percent = 5
    else:
        percent = 0

    discount = total * percent / 100

    return total, percent, discount


def main():
    while True:
        try:
            choice = int(input("""
            ==== QUẢN LÝ ĐƠN HÀNG - AGENT ORDER ====
            1. Xem danh sách đơn hàng hiện có
            2. Tạo mới đơn hàng đại lý
            3. Cập nhật trạng thái thanh toán
            4. Tính tổng doanh thu & Chiết khấu
            5. Thoát chương trình
            Mời chọn chức năng (1-5):
            """))            
        except:
            print("Vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                show_orders(orders)
            case 2:
                create_order(orders)
            case 3:
                update_payment_status(orders)
            case 4:
                total, percent, discount = calculate_financials(orders)
                print(f"Tổng doanh thu: {total}")
                print(f"Chiết khấu: {percent}%")
                print(f"Số tiền chiết khấu: {discount}")
            case 5:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập 1-5!")
main()