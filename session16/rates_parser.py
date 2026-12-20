import requests

# Адрес страницы с ежедневными курсами валют.
url = "https://www.cbr.ru/currency_base/daily/"

# Получаем ответ сервера. timeout ограничивает ожидание соединения и данных.
response = requests.get(url, timeout=10)
print(response.status_code)  # При успехе увидим 200.

# Если сервер ответил ошибкой, остановимся до разбора страницы.
response.raise_for_status()
response.encoding = "utf-8"
html = response.text
print(html[:1000])  # Срез от начала строки до символа с индексом 1000, не включая его.
