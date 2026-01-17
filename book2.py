import requests
from bs4 import BeautifulSoup as bs


class BookScraper:
    def __init__(self, url):
        self.url = url
        self.header = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
        }
        self.books = []

    def bookSite(self):
        response = requests.get(self.url, headers=self.header)
        if response.status_code == 200:
            return bs(response.text, "html.parser")
        else:
            print("Не вдалося підключитися до сайту")
            return None

    def getInfo(self, limit=10):
        soup = self.bookSite()
        if not soup:
            return

        items = soup.find_all("article", class_="product_pod")[:limit]

        for book in items:
            name = book.find("h3").find("a")["title"]
            price_text = book.find("p", class_="price_color").get_text()
            price = float(price_text.replace("£", "").replace("Â", "")) * 50  # умовно в грн

            self.books.append({
                "name": name,
                "price": price
            })

    def showInfo(self):
        print("\nТОП-10 товарів:\n")
        for i, book in enumerate(self.books, start=1):
            print(f"{i}. {book['name']} — {int(book['price'])} грн")

    def buy(self):
        cart = []
        total = 0

        while True:
            choice = int(input("\nЯкий товар ви хочете придбати? (введіть номер): "))
            quantity = int(input("Скільки одиниць ви хочете купити?: "))

            product = self.books[choice - 1]
            cost = product["price"] * quantity

            cart.append((product["name"], quantity, cost))
            total += cost

            more = input("Хочете ще щось? (так/ні): ").lower()
            if more != "так":
                break

        print("\nВаше замовлення:")
        for item in cart:
            print(f"- {item[0]} x{item[1]} = {int(item[2])} грн")

        print(f"\nЗагальна сума до сплати: {int(total)} грн")


url = "http://books.toscrape.com"
shop = BookScraper(url)
shop.getInfo(10)
shop.showInfo()
shop.buy()