# Занятие 17 · Три валюты за неделю

[Открыть график и начать занятие](https://timkiberone8-eng.github.io/python-kiber/session17/) · [Вернуться к шагам 14–19](../session16/README.md#history) · [Таблица ЦБ](https://www.cbr.ru/currency_base/daily/)

**Начни с шага 20.** Создай новую папку. Сохрани в неё два файла со страницы [старта](https://timkiberone8-eng.github.io/python-kiber/session17/#start) или скопируй их с GitHub — [compare.py](https://github.com/timkiberone8-eng/python-kiber/blob/fd7e59f91602c7356b024bcfe02a7e6f25e1e57f/session17/compare.py) и [sample.py](https://github.com/timkiberone8-eng/python-kiber/blob/fd7e59f91602c7356b024bcfe02a7e6f25e1e57f/session17/sample.py). Открой папку в VS Code. Дальше меняй только compare.py. В основной ветке уже виден последний шаг.

```sh
python compare.py
```

Если библиотек ещё нет, установи их тем же Python через `python -m pip install beautifulsoup4 matplotlib requests`. До шага 29 достаточно Beautiful Soup. Учебные цены вымышлены, запросы к сайту включаются отдельно в конце.

**Номер шага** открывает изменения. **Название** открывает весь файл на этом шаге. Вопрос сначала попробуй решить без кода. Экраны 1–6 относятся к сегодняшнему интерактиву.

### [Экран 1 · Прогноз и первая таблица](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-1)

- [**20**](https://github.com/timkiberone8-eng/python-kiber/commit/fd7e59f91602c7356b024bcfe02a7e6f25e1e57f) · [Разбираем таблицу за один день](https://github.com/timkiberone8-eng/python-kiber/blob/fd7e59f91602c7356b024bcfe02a7e6f25e1e57f/session17/compare.py) · Что означают два числа у JPY?

### [Экран 2 · Цена одной единицы](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-2)

- [**21**](https://github.com/timkiberone8-eng/python-kiber/commit/c75f559a48527831d7c7ef399a15e62fc01f4368) · [Отбираем три кода и учитываем номинал](https://github.com/timkiberone8-eng/python-kiber/blob/c75f559a48527831d7c7ef399a15e62fc01f4368/session17/compare.py) · Что проверить, если одна иена стоит 60 рублей?
- [**22**](https://github.com/timkiberone8-eng/python-kiber/commit/60e9487e452eb6fa0b12b5ceb7b297ec07df152a) · [Возвращаем словарь за день](https://github.com/timkiberone8-eng/python-kiber/blob/60e9487e452eb6fa0b12b5ceb7b297ec07df152a/session17/compare.py) · Почему return стоит после цикла?

### [Экран 3 · Из семи таблиц в три списка](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-3)

- [**23**](https://github.com/timkiberone8-eng/python-kiber/commit/3ae8aa573fbd5ebc614470b61e3739aa6883a7d7) · [Получаем семь дат по порядку](https://github.com/timkiberone8-eng/python-kiber/blob/3ae8aa573fbd5ebc614470b61e3739aa6883a7d7/session17/compare.py) · Что изменится, если остановить range на нуле?
- [**24**](https://github.com/timkiberone8-eng/python-kiber/commit/0c85863e887f1fee9a72eedcc1c0b731d2c0166c) · [Раскладываем курсы по спискам](https://github.com/timkiberone8-eng/python-kiber/blob/0c85863e887f1fee9a72eedcc1c0b731d2c0166c/session17/compare.py) · Сколько таблиц понадобится для трёх валют за неделю?
- [**25**](https://github.com/timkiberone8-eng/python-kiber/commit/4182e597ac5d62e2f412efe51ff040ded6b859c4) · [Проверяем пропавший код](https://github.com/timkiberone8-eng/python-kiber/blob/4182e597ac5d62e2f412efe51ff040ded6b859c4/session17/compare.py) · Подставь XYZ вместо JPY, потом верни JPY. Видна ли дата ошибки?

### [Экран 4 · Изменение к первому дню](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-4)

- [**26**](https://github.com/timkiberone8-eng/python-kiber/commit/fd15866b031c4a76e3b2f4ebfdb51614a6f557ae) · [Сравниваем последний день с первым](https://github.com/timkiberone8-eng/python-kiber/blob/fd15866b031c4a76e3b2f4ebfdb51614a6f557ae/session17/compare.py) · Какая валюта выросла сильнее в процентах?
- [**27**](https://github.com/timkiberone8-eng/python-kiber/commit/e9c1d29119a0a770449e8049f605e1f3536c2d78) · [Считаем проценты для каждой точки](https://github.com/timkiberone8-eng/python-kiber/blob/e9c1d29119a0a770449e8049f605e1f3536c2d78/session17/compare.py) · Почему все линии начинаются с нуля?

### [Экран 5 · CSV и график](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-5)

- [**28**](https://github.com/timkiberone8-eng/python-kiber/commit/c791bffcb5f21882770c9d64608248ec4781b57d) · [Записываем дату, код, цену и процент в CSV](https://github.com/timkiberone8-eng/python-kiber/blob/c791bffcb5f21882770c9d64608248ec4781b57d/session17/compare.py) · Найди в таблице иену за 23 декабря. Какой у неё индекс дня?
- [**29**](https://github.com/timkiberone8-eng/python-kiber/commit/fd806e042d4963ee55d671d7cef89251abd82dd2) · [Строим три линии на одном графике](https://github.com/timkiberone8-eng/python-kiber/blob/fd806e042d4963ee55d671d7cef89251abd82dd2/session17/compare.py) · Как проверить одну точку по CSV? Добавь CNY одной правкой.

### [Экран 6 · Проверка с ЦБ](https://timkiberone8-eng.github.io/python-kiber/session17/#slide-6)

- [**30**](https://github.com/timkiberone8-eng/python-kiber/commit/2b6523ef6847b777bb754a5a783018ee81b5b71c) · [Подключаем таблицы Банка России](https://github.com/timkiberone8-eng/python-kiber/blob/2b6523ef6847b777bb754a5a783018ee81b5b71c/session17/compare.py) · Чем день запроса может отличаться от даты действия курса?

## Самостоятельная проверка

На шаге 29 добавь CNY в список кодов. Предскажи число загрузок, строк данных и линий. Сделай один запуск и проверь прогноз. Выбери точку и найди ту же дату и код в CSV.

На шаге 30 верни три кода. При `ONLINE = False` остаются учебные данные. Для семи календарных дней по сегодняшнюю дату поставь `ONLINE = True`. Учебные результаты сохраняются под именем practice_week, данные ЦБ — cbr_week. Закрой CSV в Excel перед повторным запуском.
