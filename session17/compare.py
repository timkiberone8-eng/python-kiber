import csv
from datetime import date, timedelta
from pathlib import Path

import matplotlib.pyplot as plt
from bs4 import BeautifulSoup

ONLINE = False
codes = ["USD", "EUR", "JPY"]


def load_html(day):
    if not ONLINE:
        from sample import sample_html
        return sample_html(day)

    import requests

    # params добавит дату в адрес. Один вызов функции получает одну таблицу.
    url = "https://www.cbr.ru/currency_base/daily/"
    params = {"UniDbQuery.Posted": "True", "UniDbQuery.To": day}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Проверяем ответ до разбора HTML.
    except requests.RequestException as error:
        raise SystemExit(f"Не удалось получить {day}. Верни ONLINE = False. {error}") from error
    response.encoding = "utf-8"
    return response.text


def get_rates(day):
    # Источник изменился, а разбор таблицы остался прежним.
    html = load_html(day)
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


end = date.today() if ONLINE else date(2026, 12, 27)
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

# with_name меняет только имя файла. Таблица окажется рядом с программой.
# Оставляем учебную таблицу на месте при загрузке реальных курсов.
name = "cbr_week" if ONLINE else "practice_week"
path = Path(__file__).with_name(name + ".csv")
# utf-8-sig помогает Excel распознать кириллицу. Переносами строк управляет csv.
with path.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["День запроса", "Код", "Рублей за единицу", "К первому дню, %"])
    # enumerate даёт и дату, и её номер. По этому номеру берём курс и процент.
    for i, day in enumerate(dates):
        for code in codes:
            rate = f"{history[code][i]:.6f}".replace(".", ",")
            change = f"{changes[code][i]:.2f}".replace(".", ",")
            writer.writerow([day, code, rate, change])
print("Таблица сохранена", path)

plt.figure(figsize=(10, 5))
markers = ["o", "s", "^", "D"]
for i, code in enumerate(codes):
    # Остаток от деления позволяет снова брать первый маркер, когда закончатся формы.
    marker = markers[i % len(markers)]
    plt.plot(dates, changes[code], marker=marker, label=code)

# По разные стороны нуля видны рост и снижение относительно первого дня.
plt.axhline(0, color="gray", linestyle="--")
source = "ЦБ РФ" if ONLINE else "Учебные данные"
plt.title(f"{source} · изменение курса к первому дню")
plt.ylabel("Изменение, %")
plt.xticks(rotation=25)
plt.grid(alpha=0.25)
plt.legend()  # Подписи возьмутся из label каждой линии.
plt.tight_layout()
# Меняем расширение CSV на PNG и сохраняем рисунок до открытия окна.
plt.savefig(path.with_suffix(".png"), dpi=140)
plt.show()
