from datetime import date, timedelta

from bs4 import BeautifulSoup
from sample import sample_html

codes = ["USD", "EUR", "JPY"]


def get_rates(day):
    html = sample_html(day)
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table", class_="data")
    if table is None:
        raise SystemExit(f"За {day} таблица не найдена")

    rates = {}
    for row in table.find_all("tr"):
        cells = row.find_all("td")
        if not cells:
            continue  # У шапки таблицы есть th, но нет ячеек td.
        if len(cells) < 5:
            raise SystemExit(f"{day} · в строке меньше пяти ячеек")
        code = cells[1].get_text(strip=True)
        if code not in codes:
            continue
        # В номинале бывают пробелы между разрядами. Собираем цифры обратно.
        units = int("".join(cells[2].get_text().split()))
        # На странице десятичная запятая, а float ожидает точку.
        price = float(cells[4].get_text(strip=True).replace(",", "."))
        if units <= 0 or price <= 0:
            raise SystemExit(f"{day} · проверь номинал и курс {code}")
        # Если в строке цена ста иен, делим её на сто.
        rates[code] = price / units

    # Вернём весь словарь после цикла. Внутри цикла вышли бы на первой валюте.
    return rates


end = date(2026, 12, 27)
dates = []
# Идём от шести дней назад к нулю. Правая граница range не входит в результат.
for days_ago in range(6, -1, -1):
    day = end - timedelta(days=days_ago)
    dates.append(day.strftime("%d.%m.%Y"))

history = {}
for code in codes:
    history[code] = []  # Каждой валюте нужен свой список.

for day in dates:
    # В одной таблице уже есть все коды. Загружаем её до цикла по валютам.
    rates = get_rates(day)
    for code in codes:
        # Если пропустить день только у одной валюты, её значения сдвинутся.
        if code not in rates:
            raise SystemExit(f"{day} · нет кода {code}")
        history[code].append(rates[code])

changes = {}
for code in codes:
    values = history[code]
    # У каждой валюты свой старт. Он один и тот же для всех семи её точек.
    start = values[0]
    changes[code] = []
    for value in values:
        percent = (value - start) / start * 100
        changes[code].append(percent)
    # Берём последний процент и показываем знак и два знака после запятой.
    print(f"{code} · {changes[code][-1]:+.2f}%")
