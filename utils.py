def show_product(product):

    print(
        "\n--- THÔNG TIN "
        "SẢN PHẨM HIỆN TẠI ---"
    )

    print(
        "Loại sản phẩm:",
        type(product).__name__
    )

    print(
        "Chuỗi kho:",
        product.warehouse_name
    )

    print(
        "Mã sản phẩm:",
        product.product_code
    )

    print(
        "Tên sản phẩm:",
        product.product_name
    )

    print(
        "Tồn kho:",
        product.stock_quantity
    )

    if hasattr(
            product,
            "required_temperature"):

        print(
            "Nhiệt độ:",
            product.required_temperature,
            "độ C"
        )

    if hasattr(
            product,
            "max_safety_limit"):

        print(
            "Giới hạn an toàn:",
            product.max_safety_limit
        )


def show_mro(product):

    print("\nMRO:")

    for cls in type(product).mro():
        print(cls.__name__)