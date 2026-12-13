# Занятие 15 · Бабочка, каталог Django и веб-парсинг

13 декабря 2026 · [Повторение фильтров](../session11/README.md) · [Цитаты](https://quotes.toscrape.com/) · [Таблица ЦБ](https://www.cbr.ru/currency_base/daily/)

Нажми номер шага для просмотра изменений. Ссылки справа открывают полные файлы именно на этом шаге. Можно набирать код в своём проекте, оставаясь на текущей ветке. Если файл уже есть, добавляй только нужные строки.

## Б1–Б4 · Отладка бабочки

Открой файл шага Б1. В учебном фрагменте оставлены родительский класс, бабочка и её вызовы. Первые три шага специально завершаются ошибкой. На каждом шаге сначала прочитай последнюю строку сообщения. С Б2 вводи скорость 2 и высоту 3 по очереди. В последней версии butterfly.py уже лежит решение.

| Изменения | Вопрос | Код |
|---|---|---|
| [Б1 · Воспроизводим ошибку](https://github.com/timkiberone8-eng/python-kiber/commit/111a1a38739d2f3600cee2b1aad0e7e551d36714) | Как называется поле скорости в последней строке ошибки? | [Открыть файл](https://github.com/timkiberone8-eng/python-kiber/blob/111a1a38739d2f3600cee2b1aad0e7e551d36714/session15/butterfly.py) |
| [Б2 · Исправляем две опечатки](https://github.com/timkiberone8-eng/python-kiber/commit/40461e2f0359d9832afbc03479e053a6cfed8536) | Введи 2 и 3. Какое имя теперь ищет Python? | [Открыть файл](https://github.com/timkiberone8-eng/python-kiber/blob/40461e2f0359d9832afbc03479e053a6cfed8536/session15/butterfly.py) |
| [Б3 · Смотрим поля через vars](https://github.com/timkiberone8-eng/python-kiber/commit/eaa63e6603bad27cb1c938df5d028cde83be2659) | Сравни _Can_fly__name в выводе с _Babochka__name в ошибке. | [Открыть файл](https://github.com/timkiberone8-eng/python-kiber/blob/eaa63e6603bad27cb1c938df5d028cde83be2659/session15/butterfly.py) |
| [Б4 · Читаем имя через get_name()](https://github.com/timkiberone8-eng/python-kiber/commit/fdf13b0abeaf4ef98d28761bd8cf02ad33d1ea0d) | Почему родительский метод видит имя? Проверь повторный взлёт и посадку. | [Открыть файл](https://github.com/timkiberone8-eng/python-kiber/blob/fdf13b0abeaf4ef98d28761bd8cf02ad33d1ea0d/session15/butterfly.py) |

## 01–05 · Каталог

Запусти свой настроенный проект из папки с manage.py командой `python manage.py runserver`. Проверь три товара в админке, например ручку за 30, тетрадь за 100 и рюкзак за 500. Модель не меняется. Шаблон лежит в catalog/templates/products_list.html. Имя в render должно совпадать с именем файла. Если у тебя уже есть стили, сохрани их и попробуй изменить только градиент, тень и форму.

## 06–12 · Парсинг

Перейди в папку session15. Эти программы запускаются отдельно от Django. Для Windows с Python 3.13 выполни команды по одной. Если окружение уже готово, переходи к запуску программы.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe quotes_parser.py
~~~

Начиная с шага 10 запускай `.\.venv\Scripts\python.exe rates_parser.py`. Файлы TXT и CSV перезаписываются при каждом запуске. Закрой CSV в Excel перед повтором.

| Шаг и изменения | Что проверить | Код на этом шаге |
|---|---|---|
| [01 · Открываем каталог и сортируем по цене](https://github.com/timkiberone8-eng/python-kiber/commit/32695669b86c21b738b95bde96f1e5b45347446c) | На / видны все товары. Проверь порядок цен. | [views.py](https://github.com/timkiberone8-eng/python-kiber/blob/32695669b86c21b738b95bde96f1e5b45347446c/mysite/catalog/views.py) · [products_list.html](https://github.com/timkiberone8-eng/python-kiber/blob/32695669b86c21b738b95bde96f1e5b45347446c/mysite/catalog/templates/products_list.html) |
| [02 · Читаем бюджет из адреса и проверяем ввод](https://github.com/timkiberone8-eng/python-kiber/commit/f3f3d523964e89588de774975c2793700a41dc11) | Сравни /?max_price=100, /?max_price=0 и /?max_price=abc. Товар за 100 проходит при лимите 100. | [views.py](https://github.com/timkiberone8-eng/python-kiber/blob/f3f3d523964e89588de774975c2793700a41dc11/mysite/catalog/views.py) · [products_list.html](https://github.com/timkiberone8-eng/python-kiber/blob/f3f3d523964e89588de774975c2793700a41dc11/mysite/catalog/templates/products_list.html) |
| [03 · Добавляем форму и сброс бюджета](https://github.com/timkiberone8-eng/python-kiber/commit/a9cacf4ba5bc935269c6b3b944eaab68cc9b9781) | Попробуй 0 при положительных ценах. Найди форму и верни все товары. | [products_list.html](https://github.com/timkiberone8-eng/python-kiber/blob/a9cacf4ba5bc935269c6b3b944eaab68cc9b9781/mysite/catalog/templates/products_list.html) |
| [04 · Рисуем градиент и раскладываем карточки](https://github.com/timkiberone8-eng/python-kiber/commit/d338ad976cd621d987e227d8877f921e59851a18) | Измени угол на 45deg и сузь окно. Посмотри, как переносятся товары. | [products_list.html](https://github.com/timkiberone8-eng/python-kiber/blob/d338ad976cd621d987e227d8877f921e59851a18/mysite/catalog/templates/products_list.html) |
| [05 · Добавляем тени и оформляем форму](https://github.com/timkiberone8-eng/python-kiber/commit/c7adb905c19146b443aa878cc74f22914c08cfee) | Поменяй размытие с 24px на 4px. Проверь Tab и Enter. | [products_list.html](https://github.com/timkiberone8-eng/python-kiber/blob/c7adb905c19146b443aa878cc74f22914c08cfee/mysite/catalog/templates/products_list.html) |
| [06 · Находим карточки в локальной странице](https://github.com/timkiberone8-eng/python-kiber/commit/a44297d2e24216b5432935446451bb78e9cb9cce) | Должны появиться число 3 и первая карточка с тегами. | [quotes_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/a44297d2e24216b5432935446451bb78e9cb9cce/session15/quotes_parser.py) · [quotes.html](https://github.com/timkiberone8-eng/python-kiber/blob/a44297d2e24216b5432935446451bb78e9cb9cce/session15/quotes.html) · [requirements.txt](https://github.com/timkiberone8-eng/python-kiber/blob/a44297d2e24216b5432935446451bb78e9cb9cce/session15/requirements.txt) |
| [07 · Не теряем фразу без автора](https://github.com/timkiberone8-eng/python-kiber/commit/d3e532575b1f056515182df25b15d32e6d905d25) | У второй фразы нет подписи. Третья должна остаться за Мишей. | [quotes_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/d3e532575b1f056515182df25b15d32e6d905d25/session15/quotes_parser.py) |
| [08 · Записываем строки в quotes.txt](https://github.com/timkiberone8-eng/python-kiber/commit/a8c6efcbbd08fb946a5c5ae711ffd4e8f26fe128) | Открой файл рядом с программой и проверь три строки. | [quotes_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/a8c6efcbbd08fb946a5c5ae711ffd4e8f26fe128/session15/quotes_parser.py) |
| [09 · Получаем цитаты по HTTP](https://github.com/timkiberone8-eng/python-kiber/commit/e7ab61cb9b035d2f086833598d96adbe585f7df7) | Сравни первую и последнюю строки со страницей. Для локального файла поставь online = False. | [quotes_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/e7ab61cb9b035d2f086833598d96adbe585f7df7/session15/quotes_parser.py) |
| [10 · Читаем строки таблицы валют](https://github.com/timkiberone8-eng/python-kiber/commit/32c426ef5b279b14b1586d158a8e36caa434409a) | Найди три буквенных кода и названия. Числа в rates.html учебные. | [rates_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/32c426ef5b279b14b1586d158a8e36caa434409a/session15/rates_parser.py) · [rates.html](https://github.com/timkiberone8-eng/python-kiber/blob/32c426ef5b279b14b1586d158a8e36caa434409a/session15/rates.html) |
| [11 · Считаем за одну единицу и сохраняем CSV](https://github.com/timkiberone8-eng/python-kiber/commit/a27fac9af29d623eb48c16e6dcb5f7184f5d160e) | Для JPY проверь 0,6 в файле. Как изменится результат при номинале 10? | [rates_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/a27fac9af29d623eb48c16e6dcb5f7184f5d160e/session15/rates_parser.py) |
| [12 · Подключаем таблицу Банка России](https://github.com/timkiberone8-eng/python-kiber/commit/8b7e49c650995de7ca3c6edf4f803e98901619e6) | Сверь одну строку с сайтом с учётом номинала. Без сети поставь online = False. | [rates_parser.py](https://github.com/timkiberone8-eng/python-kiber/blob/8b7e49c650995de7ca3c6edf4f803e98901619e6/session15/rates_parser.py) |
