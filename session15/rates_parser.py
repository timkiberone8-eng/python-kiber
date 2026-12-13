import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# Ищем HTML рядом с программой, даже если терминал открыт в другой папке.
folder = Path(__file__).parent
# Для работы без сети поставь False. Дальше разбор одинаковый.
online = True
if online:
    response = requests.get("https://www.cbr.ru/currency_base/daily/", timeout=8)
    response.raise_for_status()  # Проверяем ответ до разбора страницы.
    html = response.content.decode("utf-8")
else:
    html = (folder / "rates.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

table = soup.find("table", class_="data")
rows = []
for row in table.find_all("tr"):
    cells = row.find_all("td")
    if not cells:  # В шапке только th. Пропускаем её.
        continue
    code = cells[1].get_text(strip=True)
    name = cells[3].get_text(strip=True)
    # В номинале могут быть пробелы, в курсе запятая вместо точки.
    units = int("".join(cells[2].get_text().split()))
    price = float(cells[4].get_text(strip=True).replace(",", "."))
    # Например, 60 рублей за 100 иен дают 0,6 рубля за одну.
    value = round(price / units, 6)
    print(code, name, value)
    rows.append([code, name, str(value).replace(".", ",")])

# utf-8-sig помогает Excel распознать кириллицу.
with (folder / "currency_rates.csv").open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Код", "Валюта", "Рублей за единицу"])
    writer.writerows(rows)
