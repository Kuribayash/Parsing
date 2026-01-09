import requests #запит HTTP
from bs4 import BeautifulSoup as bs #робота з HTML


class BookScraper:
    def __init__(self, url):
        self.url = url
        self.header = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
        }
        self.books = []

    def bookSite(self):
        response = requests.get(self.url, headers=self.header)
        if response.status_code == 200:
            return bs(response.text, "html.parser")
        else:
            print("Не вдалося підключитися до сайту")
            return None

    def getInfo(self, limit=8):
        soup = self.bookSite()
        if not soup:
            return

        items = soup.find_all("article", class_="product_pod")[:limit]

        for book in items:
            name = book.find("h3").find("a")["title"]
            price = book.find("p", class_="price_color").get_text()
            rating_class = book.find("p", class_="star-rating")["class"][1]

            self.books.append({
                "name": name,
                "price": price,
                "rating": rating_class
            })

    def showInfo(self):
        print("\033[33m\n8 книг з books.toscrape.com\033[0m\n")
        for i, book in enumerate(self.books, start=1):
            print(i, book["name"])
            print("Ціна:", book["price"])
            print("Рейтинг:", book["rating"])
            print("=" * 30)


url = "http://books.toscrape.com"
obj = BookScraper(url)
obj.getInfo(8)
obj.showInfo()