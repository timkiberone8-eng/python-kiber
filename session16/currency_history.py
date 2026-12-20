from datetime import datetime, timedelta

import requests
from bs4 import BeautifulSoup

today = datetime.now()
dates = []
# От шести дней назад до сегодняшнего дня включительно.
for days_ago in range(6, -1, -1):
    day = today - timedelta(days=days_ago)
    dates.append(day.strftime("%d.%m.%Y"))
print(dates)

url = "https://www.cbr.ru/currency_base/daily/"
# Имена параметров взяты из формы выбора даты на сайте ЦБ.
params = {
    "UniDbQuery.Posted": "True",
    "UniDbQuery.To": dates[0]  # Сначала проверим самый ранний день.
}
response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"
print(response.url)  # Проверь дату в адресе и открой ссылку в браузере.
