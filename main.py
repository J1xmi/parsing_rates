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

    def print(self):
        if not self.rows:
            print("Дані відсутні")
            return

        col_widths = {
            "code_num": 14,
            "code_lit": 14,
            "name":     60  ,
            "rate":     16,
        }

        def fmt_row(r):
            return (
                f"| {r['code_num']:^{col_widths['code_num']}} "
                f"| {r['code_lit']:^{col_widths['code_lit']}} "
                f"| {r['name']:<{col_widths['name']}} "
                f"| {r['rate']:>{col_widths['rate']}} |"
            )

        header = fmt_row({
            "code_num": "Код цифровий",
            "code_lit": "Код літерний",
            "name":     "Назва валюти",
            "rate":     "Офіційний курс",
        })

        separator = "-" * len(header)
        print(header)
        print(separator)
        for row in self.rows:
            print(fmt_row(row))


if __name__ == "__main__":
    ct = CurrencyTable()
    ct.fetch()
    ct.print()