cart_items = [
    {"id": "P001", "name": "Dien thoai iPhone 15", "number": 1, "price": 25000000},
    {"id": "P002", "name": "Op lung Silicon", "number": 2, "price": 150000}
]

def view_cart():
    if not cart_items:
        print("Giỏ hàng trống.")
        return
    print("{:<10} {:<25} {:<10} {:<15}".format("ID", "Tên sản phẩm", "Số lượng", "Đơn giá"))
    total_quantity = 0
    total_price = 0
    for item in cart_items:
        print("{:<10} {:<25} {:<10} {:<15}".format(item["id"], item["name"], item["number"], item["price"]))
        total_quantity += item["number"]
        total_price += item["number"] * item["price"]
    print(f"Tổng số lượng: {total_quantity}")
    print(f"Tổng tiền: {total_price} VND")

def add_item():
    product_id = input("Nhập mã sản phẩm: ")
    name = input("Nhập tên sản phẩm: ")
    try:
        number = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))
    except ValueError:
        print("Số lượng và đơn giá phải là số nguyên.")
        return
    if number <= 0 or price < 0:
        print("Lỗi: số lượng phải > 0 và đơn giá >= 0.")
        return
    for item in cart_items:
        if item["id"] == product_id:
            item["number"] += number
            print("Đã cập nhật số lượng sản phẩm.")
            return
    cart_items.append({"id": product_id, "name": name, "number": number, "price": price})
    print("Đã thêm sản phẩm mới vào giỏ hàng.")

def update_item():
    product_id = input("Nhập mã sản phẩm cần cập nhật: ")
    try:
        new_number = int(input("Nhập số lượng mới: "))
    except ValueError:
        print("Số lượng phải là số nguyên.")
        return
    if new_number <= 0:
        print("Lỗi: số lượng phải > 0.")
        return
    for item in cart_items:
        if item["id"] == product_id:
            item["number"] = new_number
            print("Đã cập nhật số lượng sản phẩm.")
            return
    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

def remove_item():
    product_id = input("Nhập mã sản phẩm cần xóa: ")
    for item in cart_items:
        if item["id"] == product_id:
            cart_items.remove(item)
            print("Đã xóa sản phẩm khỏi giỏ hàng.")
            return
    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

def main():
    while True:
        print("\n--- MENU ---")
        print("1. Xem giỏ hàng và tổng tiền")
        print("2. Thêm sản phẩm mới / Tăng số lượng")
        print("3. Cập nhật số lượng sản phẩm")
        print("4. Xóa sản phẩm khỏi giỏ hàng")
        print("5. Thoát chương trình")
        choice = input("Nhập lựa chọn (1-5): ")
        if choice == "1":
            view_cart()
        elif choice == "2":
            add_item()
        elif choice == "3":
            update_item()
        elif choice == "4":
            remove_item()
        elif choice == "5":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1-5.")

if __name__ == "__main__":
    main()
