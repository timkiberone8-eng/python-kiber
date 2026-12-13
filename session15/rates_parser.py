from pathlib import Path

from bs4 import BeautifulSoup

# Ищем HTML рядом с программой, даже если терминал открыт в другой папке.
folder = Path(__file__).parent
html = (folder / "rates.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

table = soup.find("table", class_="data")
for row in table.find_all("tr"):
    cells = row.find_all("td")
    if not cells:  # В шапке только th. Пропускаем её.
        continue
    code = cells[1].get_text(strip=True)
    name = cells[3].get_text(strip=True)
    print(code, name)
