class FedExCarrier:

    def ship_package(
            self,
            product,
            quantity):

        print(
            f"[FedEx] Đang tiếp nhận "
            f"{product.product_code}"
        )

        product.export_stock(quantity)


class DHLCarrier:

    def ship_package(
            self,
            product,
            quantity):

        print(
            f"[DHL] Đang tiếp nhận "
            f"{product.product_code}"
        )

        product.export_stock(quantity)