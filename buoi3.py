order_list = ["GE001", "GE002", "GE003"]
while True:
    print("--- HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ---")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    if choice == 1:
        print("--- Danh sách đơn hàng hiện tại ---")
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            count = 1
            for order_code in order_list:
                print(f"{count}. {order_code}")
                count = count + 1
    elif choice == 2:
        new_id = input("Nhập mã đơn hàng mới: ")
        new_order = new_id.strip().upper()
        if new_order == "":
            print("Lỗi: Mã đơn hàng không được để trống!")
        else:
            order_list.append(new_order)
            print(f"Thành công: Đã thêm đơn hàng {new_order} vào hệ thống.")
    elif choice == 3:
        delete_id = input("Nhập mã đơn hàng cần xóa: ")
        cancel_order = delete_id.strip().upper()
        if cancel_order in order_list:
            order_list.remove(cancel_order)
            print(f"Thành công: Đã xóa đơn hàng {cancel_order} khỏi hệ thống.")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
    elif choice == 4:
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")