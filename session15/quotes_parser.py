from pathlib import Path

from bs4 import BeautifulSoup

# Ищем HTML рядом с программой, даже если терминал открыт в другой папке.
folder = Path(__file__).parent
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
