def menu():
    print("=" * 60)
    print("1. Xem danh sách hàng tồn kho\n" +
          "2. Nhập thông tin hàng hóa mới\n" +
          "3. Cập nhật số lượng tồn kho theo ID\n" +
          "4. Thoát chương trình")
    print("=" * 60)

def validate_input(prompt: str, input_type: str = "string"):
    current_prompt = prompt
    while True:
        pro_input = input(current_prompt)
        if not pro_input:
            print("Mã hàng hóa không được để trống! Nhập lại: ", end="")
            current_prompt = ""
            continue
        if input_type == "quantity":
            try:
                value = int(pro_input)
                if value <= 0:
                    print("Số lượng phải lớn hơn 0! Nhập lại: ", end="")
                    current_prompt = ""
                    continue
                return value
            except ValueError:
                print("Số lượng phải lớn hơn 0! Nhập lại: ", end="")
                current_prompt = ""
                continue
        return pro_input

def show_inventory(inventory_list):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return
    print("\n----- DANH SÁCH HÀNG TỒN KHO -----")
    print(f"{'ID':<10} | {'Tên hàng hóa':<20} | {'Số lượng tồn':<12}")
    print("-" * 50)
    for item in inventory_list:
        print(f"{item['id'].upper():<10} | {item['name']:<20} | {item['quantity']:<12}")
    print("-" * 50)

def add_item(inventory_list):
    print("—— NHẬP HÀNG HÓA MỚI ——")
    while True:
        item_id = validate_input("Nhập mã hàng hóa (ID): ")
        if item_id is None:
            continue
        for item in inventory_list:
            if item_id.lower() == item.get("id").lower():
                print("Mã hàng hóa trùng lặp! Nhập lại: ", end="")
                break
        else:
            item_name = validate_input("Nhập tên hàng hóa: ")
            quantity = validate_input("Nhập số lượng tồn kho: ", "quantity")
            new_item = {"id": item_id,"name": item_name, "quantity": quantity}
            inventory_list.append(new_item)
            print("Thêm hàng hóa vào kho thành công!")
            break


def main():
    inventory = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]
    while True:
        menu()
        choice = input("Mời bạn chọn chức năng (1-4): ")
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                print()
            case "4":
                print("Thoát chương trình")
                break  
            case _:  
                print("Lựa chọn không hợp lệ!")

main()