import requests
from bs4 import BeautifulSoup

URL = "https://bank.gov.ua/ua/markets/exchangerates"

class CurrencyTable:
    def __init__(self):
        self.rows = []

    def fetch(self):
        headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
        response = requests.get(URL, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")
        table = soup.find("table")
        if not table:
            return
        for tr in table.find_all("tr")[1:]:
            cols = tr.find_all("td")
            if len(cols) >= 5:
                self.rows.append({
                    "code_num": cols[0].get_text(strip=True),
                    "code_lit": cols[1].get_text(strip=True),
                    "name":     cols[3].get_text(strip=True),
                    "rate":     cols[4].get_text(strip=True),
                })

if __name__ == "__main__":
    ct = CurrencyTable()
    ct.fetch()
    print(ct.rows)