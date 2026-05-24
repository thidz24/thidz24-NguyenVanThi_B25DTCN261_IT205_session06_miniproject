laptop = 0
phone = 0
tablet = 0

while True:
    try:
        choice = int(input("""
--------- MENU -------------
1. Xem báo cáo tồn kho
2. Nhập kho
3. Xuất kho
4. Cảnh báo hàng tồn kho thấp
5. Thoát chương trình
-----------------------------
Mời nhập vào lựa chọn của bạn: 
"""))
        match choice:
            case 1:
                print(f"\nLaptop ({laptop}): ", end="")
                for i in range(laptop):
                    print("*", end="")
                print()

                print(f"Phone ({phone}): ", end="")
                for i in range(phone):
                    print("*", end="")
                print()

                print(f"Tablet ({tablet}): ", end="")
                for i in range(tablet):
                    print("*", end="")
                print()

            case 2:
                while True:
                    choose = input(
                        "\nNhập mặt hàng muốn nhập "
                        "(1-Laptop, 2-Phone, 3-Tablet): "
                    )

                    if choose not in ["1", "2", "3"]:
                        print("Mặt hàng không hợp lệ!")
                        continue

                    while True:
                        quantityToImport = int(
                            input("Nhập số lượng hàng cần nhập: ")
                        )

                        if quantityToImport < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")

                        elif quantityToImport == 0:
                            print("Số lượng giữ nguyên")
                            break

                        else:
                            match choose:
                                case "1":
                                    laptop += quantityToImport
                                    print(
                                        f"Đã nhập thêm {quantityToImport} laptop - "
                                        f"Kho hiện có {laptop} cái"
                                    )
                                case "2":
                                    phone += quantityToImport
                                    print(
                                        f"Đã nhập thêm {quantityToImport} điện thoại - "
                                        f"Kho hiện có {phone} cái"
                                    )
                                case "3":
                                    tablet += quantityToImport
                                    print(
                                        f"Đã nhập thêm {quantityToImport} máy tính bảng - "
                                        f"Kho hiện có {tablet} cái"
                                    )
                            break
                    break

            case 3:
                while True:
                    choose = input(
                        "\nNhập mặt hàng muốn xuất "
                        "(1-Laptop, 2-Phone, 3-Tablet): "
                    )

                    if choose not in ["1", "2", "3"]:
                        print("Mặt hàng không hợp lệ!")
                        continue

                    while True:
                        quantityToExport = int(
                            input("Nhập số lượng hàng cần xuất: ")
                        )

                        if quantityToExport < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")

                        elif quantityToExport == 0:
                            print("Số lượng giữ nguyên")
                            break

                        else:
                            match choose:
                                case "1":
                                    if quantityToExport > laptop:
                                        print("Không đủ hàng")
                                    else:
                                        laptop -= quantityToExport
                                        print(
                                            f"Đã xuất {quantityToExport} laptop - "
                                            f"Kho còn {laptop} cái"
                                        )
                                        break
                                case "2":
                                    if quantityToExport > phone:
                                        print("Không đủ hàng")
                                    else:
                                        phone -= quantityToExport
                                        print(
                                            f"Đã xuất {quantityToExport} điện thoại - "
                                            f"Kho còn {phone} cái"
                                        )
                                        break
                                case "3":
                                    if quantityToExport > tablet:
                                        print("Không đủ hàng")
                                    else:
                                        tablet -= quantityToExport
                                        print(
                                            f"Đã xuất {quantityToExport} máy tính bảng - "
                                            f"Kho còn {tablet} cái"
                                        )
                                        break
                    break

            case 4:
                if laptop < 10:
                    print(
                        f"[CẢNH BÁO] Mặt hàng Laptop sắp hết "
                        f"(Chỉ còn {laptop} sản phẩm)"
                    )
                if phone < 10:
                    print(
                        f"[CẢNH BÁO] Mặt hàng Phone sắp hết "
                        f"(Chỉ còn {phone} sản phẩm)"
                    )
                if tablet < 10:
                    print(
                        f"[CẢNH BÁO] Mặt hàng Tablet sắp hết "
                        f"(Chỉ còn {tablet} sản phẩm)"
                    )

            case 5:
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:
                print("Lựa chọn không phù hợp!")

    except ValueError:
        print("Vui lòng nhập số hợp lệ!")