import requests

# Адрес страницы с ежедневными курсами валют.
url = "https://www.cbr.ru/currency_base/daily/"

# Получаем ответ сервера. timeout ограничивает ожидание соединения и данных.
response = requests.get(url, timeout=10)
print(response.status_code)  # При успехе увидим 200.
