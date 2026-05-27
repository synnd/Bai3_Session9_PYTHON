# input 
# Danh sách mặc định ban đầu: order_list = ["GE001", "GE002", "GE003"].
# lựa chọn người dùng : choice
# chuỗi hóa đơn thêm / xóa do người dùng nhập
# ouput
# giao diện menu
#  danh sách đơn hàng 
# thông báo mỗi khi lỗi

# LUỒNG CHƯƠNG TRÌNH
# Bước 1: Khởi tạo danh sách order_list
# Bước 2: Dùng vòng lặp while True để hiển thị menu 4 chức năng , và cho người dùng nhập lựa chọn
# Bước 3: Sử dụng cấu trúc match choice: kiểm tra lựa chọn
# case 1: Kiểm tra nếu độ dài danh sách bằng 0 thì báo trống. Ngược lại, duyệt qua danh sách và in ra kèm số thứ tự
# case 2 : : Nhận mã đơn hàng mới, làm sạch bằng .strip().upper(). Thêm vào cuối danh sách bằng phương thức .append().
# case 3: Nhận mã đơn hàng cần xóa, làm sạch bằng .strip().upper() ,
        # Sử dụng toán tử in để kiểm tra: Nếu có trong danh sách thì dùng .remove() để xóa; nếu không có thì in thông báo lỗi.
# case 4 : thoát chương trình
# case _ : báo lỗi lựa chọn không hợp lệ

order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    match choice:
        case "1":
            if len(order_list) == 0:
                print("\nDanh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")
                for order, name in enumerate(order_list,1):
                    print(f"{order}. {name}")
                    
        case "2":
            new_order = input("\nNhập mã đơn hàng mới: ")
            new_order = new_order.strip().upper()
            order_list.append(new_order)
            print(f"Đã thêm đơn hàng {new_order} thành công!")
            
        case "3":
            delete_order = input("\nNhập mã đơn hàng cần xóa: ")
            delete_order = delete_order.strip().upper()
            
            if delete_order in order_list:
                order_list.remove(delete_order)
                print(f"Đã xóa đơn hàng {delete_order} thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
                
        case "4":
            print("\nThoát chương trình.")
            break 
            
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
