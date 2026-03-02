
class Order:
    _ALLOWED_STATUSES = ("new", "paid", "shipped", "completed", "cancelled")

    def __init__(self, order_id: int, price: float, status: str = "new"):
        self.order_id = order_id
        self.price = price
        self.status = status

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not self.validate_price(value):
            raise ValueError("Цена должна быть положительным числом")
        self._price = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.get_allowed_statuses():
            raise ValueError(f"Недопустимый статус: {value}")
        self._status = value

    def get_details(self):
        return f"Заказ #{self.order_id} | Статус: {self._status} | Цена: {self._price}₽"

    def __str__(self):
        return self.get_details()

    @classmethod
    def get_allowed_statuses(cls):
        return cls._ALLOWED_STATUSES

    @staticmethod
    def validate_price(price):
        return isinstance(price, (int, float)) and price > 0


class OnlineOrder(Order):
    def __init__(self, order_id, price, email):
        super().__init__(order_id, price)
        self.email = email

    def get_details(self):
        return f"{super().get_details()} | Онлайн | Email: {self.email}"


class StoreOrder(Order):
    def __init__(self, order_id, price, store_address):
        super().__init__(order_id, price)
        self.store_address = store_address

    def get_details(self):
        return f"{super().get_details()} | Магазин: {self.store_address}"


class Notifier:
    def notify(self, message):
        return f"[УВЕДОМЛЕНИЕ] {message}"


class PremiumOrder(OnlineOrder, Notifier):
    def premium_bonus(self):
        return "Премиум-бонус применён"


if __name__ == "__main__":
    orders = [
        OnlineOrder(1, 1500, "user@mail.com"),
        StoreOrder(2, 3200, "Москва, ТЦ Центр"),
        PremiumOrder(3, 9999, "vip@mail.com"),
    ]

    for order in orders:
        print(order.get_details())

    print(str(orders[0]))

    orders[0].status = "paid"
    orders[0].price = 1800
    print(orders[0])

    print(Order.get_allowed_statuses())
    print(Order.validate_price(100))
    print(Order.validate_price(-50))

    premium = orders[2]
    print(premium.get_details())
    print(premium.notify("Ваш заказ отправлен"))
    print(premium.premium_bonus())
