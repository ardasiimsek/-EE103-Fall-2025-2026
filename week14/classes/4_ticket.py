class Ticket:
    def __init__(self, price):
        self.price = price

    def discounted(self, percent):
        return Ticket(self.price * (100 - percent) / 100)

    def apply_discount(self, percent):
        self.price = self.price * (100 - percent) / 100


a = Ticket(200)
b = a.discounted(25)
print(a.price, b.price)
print(a.apply_discount(10))
print(a.price, b.price)
