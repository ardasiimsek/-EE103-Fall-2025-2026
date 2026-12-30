class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.products = []

    def add(self, product):
        self.products.append(product)

    def total(self):
        return sum([product.price for product in self.products])

    def __len__(self):
        return len(self.products)

    def most_expensive(self):
        best = self.products[0]
        for product in self.products:
            if product.price > best.price:
                best = product
        return best


c = Cart()
c.add(Product("breadboard", 90))
c.add(Product("multimeter", 450))
c.add(Product("LED pack", 60))
print(len(c), c.total())
print(c.most_expensive().name)
