from products import (
    BaseProduct,
    ColdStorageProduct,
    HazardousProduct,
    HybridPremiumProduct
)

from carriers import (
    FedExCarrier,
    DHLCarrier
)

from shipping import dispatch_to_carrier

from utils import (
    show_product,
    show_mro
)

products = []

current_product = None

while True:

    print("\n===== AMAZON INVENTORY SYSTEM =====")
    print("1. Đăng ký sản phẩm")
    print("2. Xem thông tin & MRO")
    print("3. Nhập / Xuất kho")
    print("4. Tính chi phí bảo quản")
    print("5. Đồng bộ & So sánh tồn kho")
    print("6. Giao hàng qua đối tác")
    print("7. Thoát")
    print("===================================")

    choice = input("Chọn chức năng: ")

    if choice == "1":

        print("\n1. Cold Storage Product")
        print("2. Hazardous Product")
        print("3. Hybrid Premium Product")

        product_type = input(
            "Chọn loại sản phẩm: "
        )

        product_code = input(
            "Nhập mã sản phẩm: "
        )

        if not BaseProduct.validate_product_code(
                product_code):

            print(
                "Mã sản phẩm không hợp lệ."
            )

            continue

        product_name = input(
            "Nhập tên sản phẩm: "
        )

        try:

            if product_type == "1":

                required_temperature = float(
                    input(
                        "Nhiệt độ bảo quản: "
                    )
                )

                current_product = (
                    ColdStorageProduct(
                        product_code,
                        product_name,
                        required_temperature
                    )
                )

            elif product_type == "2":

                max_safety_limit = int(
                    input(
                        "Giới hạn an toàn: "
                    )
                )

                current_product = (
                    HazardousProduct(
                        product_code,
                        product_name,
                        max_safety_limit
                    )
                )

            elif product_type == "3":

                required_temperature = float(
                    input(
                        "Nhiệt độ bảo quản: "
                    )
                )

                max_safety_limit = int(
                    input(
                        "Giới hạn an toàn: "
                    )
                )

                current_product = (
                    HybridPremiumProduct(
                        product_code,
                        product_name,
                        required_temperature,
                        max_safety_limit
                    )
                )

            else:

                print(
                    "Loại sản phẩm không hợp lệ."
                )

                continue

            products.append(
                current_product
            )

            print(
                "\nĐăng ký sản phẩm thành công."
            )

        except Exception as error:

            print(error)

    elif choice == "2":

        if current_product is None:

            print(
                "Chưa có sản phẩm."
            )

        else:

            show_product(
                current_product
            )

            show_mro(
                current_product
            )

    elif choice == "3":

        if current_product is None:

            print(
                "Chưa có sản phẩm."
            )

            continue

        print("\n1. Nhập kho")
        print("2. Xuất kho")

        action = input(
            "Chọn thao tác: "
        )

        try:

            quantity = int(
                input(
                    "Nhập số lượng: "
                )
            )

            if quantity <= 0:

                raise ValueError(
                    "Số lượng phải lớn hơn 0."
                )

            if action == "1":

                current_product.import_stock(
                    quantity
                )

                print(
                    "Nhập kho thành công."
                )

            elif action == "2":

                current_product.export_stock(
                    quantity
                )

                print(
                    "Xuất kho thành công."
                )

            else:

                print(
                    "Thao tác không hợp lệ."
                )

            print(
                "Tồn kho hiện tại:",
                current_product.stock_quantity
            )

        except Exception as error:

            print(error)

    elif choice == "4":

        if isinstance(
                current_product,
                (ColdStorageProduct,
                 HybridPremiumProduct)
        ):

            cost = (
                current_product
                .apply_cooling_cost()
            )

            print(
                "Chi phí làm lạnh:",
                f"{cost:,.0f} VNĐ"
            )

        else:

            print(
                "Sản phẩm này không cần "
                "bảo quản lạnh."
            )

    elif choice == "5":

        if len(products) < 2:

            print(
                "Cần ít nhất 2 sản phẩm."
            )

            continue

        print(
            "\nDanh sách sản phẩm:"
        )

        for index, product in enumerate(products):

            print(
                f"{index + 1}. "
                f"{product.product_code} - "
                f"{product.product_name}"
            )

        try:

            choice_product = int(
                input(
                    "Chọn sản phẩm đối ứng: "
                )
            )

            other_product = (
                products[
                    choice_product - 1
                ]
            )

            if current_product < other_product:

                print(
                    "Tồn kho hiện tại nhỏ hơn."
                )

            else:

                print(
                    "Tồn kho hiện tại lớn hơn "
                    "hoặc bằng."
                )

            total = (
                current_product
                + other_product
            )

            print(
                "Tổng tồn kho:",
                total
            )

        except Exception as error:

            print(error)

    elif choice == "6":

        if current_product is None:

            print(
                "Chưa có sản phẩm."
            )

            continue

        print("\n1. FedEx")
        print("2. DHL")

        carrier_choice = input(
            "Chọn đối tác: "
        )

        quantity = int(
            input(
                "Số lượng giao: "
            )
        )

        if carrier_choice == "1":

            carrier = FedExCarrier()

        elif carrier_choice == "2":

            carrier = DHLCarrier()

        else:

            carrier = object()

        dispatch_to_carrier(
            carrier,
            current_product,
            quantity
        )

    elif choice == "7":

        print(
            "\nCảm ơn đã sử dụng hệ thống."
        )

        break

    else:

        print(
            "Chức năng không hợp lệ."
        )