from pathlib import Path

from bs4 import BeautifulSoup

# Ищем HTML рядом с программой, даже если терминал открыт в другой папке.
folder = Path(__file__).parent
html = (folder / "quotes.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# Одна карточка объединяет фразу и её автора.
cards = soup.find_all("div", class_="quote")
print(len(cards))
print(cards[0])
