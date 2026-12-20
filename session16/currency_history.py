from datetime import datetime

import requests
from bs4 import BeautifulSoup

# Получаем дату компьютера и записываем её в формате день.месяц.год.
today = datetime.now()
date = today.strftime("%d.%m.%Y")
print(date)

url = "https://www.cbr.ru/currency_base/daily/"
# Имена параметров взяты из формы выбора даты на сайте ЦБ.
params = {
    "UniDbQuery.Posted": "True",
    "UniDbQuery.To": date
}
response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"
print(response.url)  # Проверь дату в адресе и открой ссылку в браузере.
