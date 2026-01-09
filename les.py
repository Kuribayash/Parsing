import requests #запит HTTP
from bs4 import BeautifulSoup as bs #робота з HTML

class AutoRia:
    def __init__(self, url):
        self.url = url
        self.header = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
        }
        self.soup=None
        self.car=[]

    def auditSite(self): #завантеження запиту на спробу парсингу
        response = requests.get(self.url)#відправка GET запиту ++
        if response.status_code == 200:
            # self.soup = bs(response.text, "html.parser")
            return bs(response.text, "html.parser")
        else:
            print("Не вдалося підключитися до сайту")
            return None

    def getInfo(self): #парсинг даних (зчитування необхідної інфи)
        soup = self.auditSite() #отримуємо HTML сторінку
        if not soup: # якщо сторінка не завантажилась — вихід
            return
        teg=soup.find_all("section", class_="proposition")
        for k in teg:
            name=k.find("h3",class_="proposition_name")
            link=k.find("a")
            priceUSD=k.find("span",class_="tooltip-price")
            priceGRN=k.find("span",class_="size16")
            city=k.find("span",class_="region")#item flex f-center gap-8 region
            if priceUSD:
                num = int(''.join(i for i in priceUSD.get_text() if i.isdigit()))  #з рядка беремо лише число 🔥 77 666 $ → 77666
            else:
                num=0 # якщо ціну не вказано
            self.car.append({
                "name":name.get_text() if name else "Назви немає",
                "link":link.get("href") if link else "Посилання немає",
                "priceUSD":priceUSD.get_text().replace(" ","") if priceUSD else "Немає ціни у $",
                "priceGRN":priceGRN.get_text().replace(" ","") if priceGRN else "Немає ціни у ₴",
                "city":city.get_text() if city else "Не вказано місто",
                "num":num
            })

    def sortPrice(self,limit=5):
        self.car.sort(key=lambda x:x["num"],reverse=True)
        self.car=self.car[:limit] #зрізи списка 0 до 5

    def showInfo(self):
        if not self.car:
            print("Дані по авто не знайдено")
            return
        print("\033[33m\nТОП 5 найдорожчих джипів в Україні\033[0m\n")
        for ind,i in enumerate(self.car,start=1):
            print(ind,i['name'])
            print("Місто:", i['city'])
            print("Ціна:", i['priceUSD'])
            print("Ціна:", i['priceGRN'])
            print("Посилання:", i['link'])
            print('\033[33m='*30,'\033[0m')
            print()


url="https://auto.ria.com/uk/newauto/marka-jeep/"
obj = AutoRia(url)
obj.getInfo()
obj.sortPrice(5)
obj.showInfo()