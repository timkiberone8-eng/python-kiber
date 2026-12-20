import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# Адрес страницы с ежедневными курсами валют.
url = "https://www.cbr.ru/currency_base/daily/"

# Получаем ответ сервера. timeout ограничивает ожидание соединения и данных.
response = requests.get(url, timeout=10)

# Если сервер ответил ошибкой, остановимся до разбора страницы.
response.raise_for_status()
response.encoding = "utf-8"
html = response.text

# Разбираем строку HTML, чтобы искать элементы по тегам.
soup = BeautifulSoup(html, "html.parser")

# Ищем первую таблицу с классом data. class — служебное слово Python.
table = soup.find("table", class_="data")
if table is None:
    raise SystemExit("Таблица не найдена. Проверь HTML и класс таблицы.")

# tr — строка таблицы. В число строк входит и шапка.
rows = table.find_all("tr")
rates = {}  # По коду валюты сможем найти цену одной единицы.
for row in rows:
    # В заголовке стоят th. Если ячеек td нет, переходим к следующей строке.
    cells = row.find_all("td")
    if not cells:
        continue

    # Нумерация с нуля. Во второй ячейке код, в четвёртой название.
    code = cells[1].get_text(strip=True)
    name = cells[3].get_text(strip=True)

    # Количество единиц может содержать пробелы. В цене меняем запятую на точку.
    units = int("".join(cells[2].get_text().split()))
    price = float(cells[4].get_text(strip=True).replace(",", "."))

    # Если за 100 единиц дают 60 рублей, одна стоит 60 / 100 = 0,6 рубля.
    value = price / units
    rates[code] = value

print("Валют найдено", len(rates))
print("Одна иена в рублях", rates.get("JPY"))

# Сохраняем рядом со скриптом. При повторном запуске файл обновляется.
path = Path(__file__).with_name("currency_rates.csv")
with path.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Код", "Рублей за единицу"])
    for code, value in rates.items():
        # Запятая нужна для таблиц с русскими настройками.
        writer.writerow([code, str(round(value, 6)).replace(".", ",")])
print("Таблица сохранена", path)

# Меняй сумму и код. Делим рубли на стоимость одной единицы валюты.
rubles = 1000
currency = "JPY"
if currency in rates:
    result = rubles / rates[currency]
    print(rubles, "рублей =", round(result, 2), currency)
else:
    print("Нет такого кода в таблице", currency)
