class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
    def raise_price(self, amount):
        self.price += amount
        return self.price
a = Product( "Тетрадь", 7)
b = Product("Ручка", 4)
print(a.name, a.price)
print(b.name, b.price)
print(a.raise_price(3))
print(a.price, b.price)