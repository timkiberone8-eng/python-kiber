from pathlib import Path

import requests
from bs4 import BeautifulSoup

# Ищем HTML рядом с программой, даже если терминал открыт в другой папке.
folder = Path(__file__).parent
# Для работы без сети поставь False. Дальше разбор одинаковый.
online = True
if online:
    response = requests.get("https://quotes.toscrape.com/", timeout=8)
    response.raise_for_status()  # Проверяем ответ до разбора страницы.
    html = response.content.decode("utf-8")
else:
    html = (folder / "quotes.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# Одна карточка объединяет фразу и её автора.
cards = soup.find_all("div", class_="quote")
lines = []
for card in cards:
    # Ищем внутри текущей карточки, иначе пропуск сдвинет все имена.
    text = card.find("span", class_="text").get_text(strip=True)
    tag = card.find("small", class_="author")
    if tag is None:
        name = "Без автора"
    else:
        name = tag.get_text(strip=True)
    lines.append(f"{text} — {name}")

for line in lines:
    print(line)

# Склеиваем строки через перенос. При повторном запуске файл обновится.
(folder / "quotes.txt").write_text("\n".join(lines), encoding="utf-8")
