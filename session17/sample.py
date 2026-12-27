"""Семь вымышленных таблиц для проверки парсера без сети."""

# В каждой строке цены за 1 USD, 1 EUR, 100 JPY и 1 CNY.
prices = {
    "21.12.2026": (90, 100, 60, 12),
    "22.12.2026": (90.9, 102, 59.4, 12.06),
    "23.12.2026": (89.1, 101, 61.2, 12.12),
    "24.12.2026": (91.8, 99, 60.6, 11.88),
    "25.12.2026": (92.7, 98, 62.4, 12.24),
    "26.12.2026": (91.8, 97, 63, 12.12),
    "27.12.2026": (91.8, 97, 63, 12.12),
}


def sample_html(day):
    # Порядок полей такой же, как в таблице Банка России.
    currencies = [
        ("840", "USD", 1, "Доллар США"),
        ("978", "EUR", 1, "Евро"),
        ("392", "JPY", 100, "Японских иен"),
        ("156", "CNY", 1, "Китайский юань"),
    ]
    rows = []
    # zip соединяет описание валюты с ценой на ту же дату.
    for currency, price in zip(currencies, prices[day]):
        number, code, units, name = currency
        price_text = f"{price:.4f}".replace(".", ",")
        rows.append(
            f"<tr><td>{number}</td><td>{code}</td><td>{units}</td>"
            f"<td>{name}</td><td>{price_text}</td></tr>"
        )

    # Меняем порядок строк, чтобы парсер искал валюту по коду.
    shift = list(prices).index(day) % len(rows)
    rows = rows[shift:] + rows[:shift]
    header = "<tr><th>Номер</th><th>Код</th><th>Единиц</th><th>Валюта</th><th>Курс</th></tr>"
    return '<table class="data">' + header + "".join(rows) + "</table>"
