class Order:
    def __init__(self, price: float, discount: int = 0):
        self.price = price
        self.discount = discount

    def final_price(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative")

        if not 0 <= self.discount <= 100:
            raise ValueError("Invalid discount")

        return self.price * (1 - self.discount / 100)