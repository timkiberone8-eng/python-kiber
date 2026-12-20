import csv
from pathlib import Path
from datetime import datetime, timedelta

import matplotlib.pyplot as plt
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

# Отдельный файл для недели. При запуске заменяем его целиком.
path = Path(__file__).with_name("currency_history.csv")
with path.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["День", "Код", "Рублей за единицу"])
    # zip соединяет первую дату с первым курсом, вторую со вторым и так далее.
    for date, value in zip(dates, values):
        writer.writerow([date, currency, str(round(value, 6)).replace(".", ",")])
print("Таблица сохранена", path)

# По горизонтали идут дни по порядку, по вертикали — рубли за одну единицу.
plt.figure(figsize=(10, 5))
plt.plot(dates, values, marker="o")
plt.title(f"Курс {currency} за 7 дней")
plt.xlabel("День")
plt.ylabel(f"Рублей за 1 {currency}")
plt.grid(alpha=0.3)
plt.xticks(rotation=30)
plt.tight_layout()  # Оставляем место для подписей.
plt.savefig(path.with_suffix(".png"))  # Сохраняем картинку до открытия окна.
plt.show()
