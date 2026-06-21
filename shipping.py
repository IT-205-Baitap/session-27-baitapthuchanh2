def dispatch_to_carrier(
        carrier_agent,
        product,
        quantity):

    try:

        carrier_agent.ship_package(
            product,
            quantity
        )

        print(
            "Xác thực đối tác bằng "
            "Duck Typing thành công!"
        )

    except AttributeError:

        print(
            "Đơn vị vận chuyển "
            "không hợp lệ hoặc "
            "chưa ký kết hợp đồng kỹ thuật."
        )

    except Exception as error:

        print(error)