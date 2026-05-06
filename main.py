class Shop:
    def __init__(self, name):
        self.name = name


class Product(Shop):
    def __init__(self, name, price, stock):
        super().__init__(name)
        self._price = price
        self._stock = stock

    def buy(self, n):
        self._stock -= n

    def discount(self, x):
        self._price -= x

    def info(self):
        print(f"Stock:{self._stock}")
        print(f"Price:{self._price}")


p1 = Product("Milk", 100, 10)

p1.buy(1)
p1.info()

p1.discount(10)
p1.info()
