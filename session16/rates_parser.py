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
print(soup.title.get_text(strip=True))  # Убираем теги и пробелы по краям.
