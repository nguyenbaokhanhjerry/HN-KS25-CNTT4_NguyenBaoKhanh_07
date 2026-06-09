transactions = [
    {
        "id": "TX001",
        "content": "Thu tien ban hang",
        "type": "Thu",
        "amount": 25000000,
        "tax": 10,
        "real_amount": 27500000,
        "category": "Lon"
    }
]

while True:
    print("\n===== QUAN LY GIAO DICH =====")
    print("1. Them giao dich")
    print("2. Hien thi danh sach")
    print("3. Tim giao dich theo ma")
    print("4. Xoa giao dich")
    print("5. Tong tien thu")
    print("6. Tong tien chi")
    print("7. Thoat")

    choice = input("Nhap lua chon: ")

    match choice:
        case "1":
            id = input("Nhap ma giao dich: ")
            content = input("Nhap noi dung: ")
            type = input("Nhap loai (Thu/Chi): ")
            amount = float(input("Nhap so tien: "))
            tax = float(input("Nhap thue (%): "))
            real_amount = amount + amount * tax / 100

            if real_amount >= 20000000:
                category = "Lon"
            elif real_amount >= 10000000:
                category = "Vua"
            else:
                category = "Nho"

            transactions.append({
                "id": id,
                "content": content,
                "type": type,
                "amount": amount,
                "tax": tax,
                "real_amount": real_amount,
                "category": category
            })

            print("Them giao dich thanh cong")

        case "2":
            if not transactions:
                print("Danh sach rong")
            else:
                for transaction in transactions:
                    print(transaction)

        case "3":
            search_id = input("Nhap ma giao dich can tim: ")
            found = False

            for transaction in transactions:
                if transaction["id"] == search_id:
                    print(transaction)
                    found = True
                    break

            if not found:
                print("Khong tim thay giao dich")

        case "4":
            delete_id = input("Nhap ma giao dich can xoa: ")

            for transaction in transactions:
                if transaction["id"] == delete_id:
                    transactions.remove(transaction)
                    print("Xoa thanh cong")
                    break
            else:
                print("Khong tim thay giao dich")

        case "5":
            total = 0

            for transaction in transactions:
                if transaction["type"].lower() == "thu":
                    total += transaction["real_amount"]

            print("Tong tien thu:", total)

        case "6":
            total = 0

            for transaction in transactions:
                if transaction["type"].lower() == "chi":
                    total += transaction["real_amount"]

            print("Tong tien chi:", total)

        case "7":
            print("Tam biet")
            break

        case _:
            print("Lua chon khong hop le")