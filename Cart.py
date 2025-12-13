import random

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self, money ):
        self.money = money
        self.products = []

    def buy_products(self, products):
        for product in products:
            if self.money >= product.price:
                self.products.append(product)
                self.money -= product.price
                print(f"Куплено: {product.name}")
            else:
                print(f"Не вистачає грошей на {product.name}")

    def info(self):
        if self.products:
            print("У кошику:")
            for p in self.products:
                print(f"- {p.name} ({p.price} грн)")
        else:
            print("Кошик порожній")
        print("Залишок грошей:", self.money)

money = random.randint(10, 135)
print("Грошей є:", money)

products = [
    Product("Хліб", 20),
    Product("Молоко", 35),
    Product("Сир", 80),
    Product("Сік", 25)
]

cart = Cart(money)
cart.buy_products(products)
cart.info()