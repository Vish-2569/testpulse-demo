class Cart:
    def __init__(self):
        self._subtotals = {}
        self._discount = 0

    def add_item(self, name, price, qty):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if qty < 0:
            raise ValueError("Quantity cannot be negative")
        self._subtotals[name] = self._subtotals.get(name, 0) + price * qty

    def remove_item(self, name):
        self._subtotals.pop(name, None)

    def total(self):
        subtotal = sum(self._subtotals.values())
        subtotal -= subtotal * self._discount / 100
        return subtotal * (100 - self._discount) / 100

    def apply_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount = percent
