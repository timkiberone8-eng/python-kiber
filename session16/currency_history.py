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
currency = "USD"


def get_rate(date):
    # Один вызов функции получает курс на один выбранный день.
    params = {"UniDbQuery.Posted": "True", "UniDbQuery.To": date}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", class_="data")
    if table is None:
        raise SystemExit(f"За {date} таблица не найдена")

    for row in table.find_all("tr"):
        cells = row.find_all("td")
        if not cells or cells[1].get_text(strip=True) != currency:
            continue  # Пропускаем шапку и другие валюты.
        units = int("".join(cells[2].get_text().split()))
        price = float(cells[4].get_text(strip=True).replace(",", "."))
        return price / units  # Нашли нужную строку и вышли из функции.

    raise SystemExit(f"За {date} нет кода {currency}")


# У даты и её курса одинаковый индекс. В выходные курс может повторяться.
values = []
for date in dates:
    value = get_rate(date)
    values.append(value)
    print(date, currency, value)
