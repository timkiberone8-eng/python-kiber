# Урок 24 · Где сегодня дешевле?

[Презентация](https://docs.google.com/presentation/d/1g5_dNAWsXWflUO5wLkXmPn0vyMA7d7aA/edit) · Продолжаем свой проект mysite. Код пишем в своей копии. Настройки базы, пароли и файлы базы из учебника не копируем.

## Слайды 1–8 · Задача покупателя

Выбери один товар с точной моделью. Например, наушники H1 одного цвета и комплектации. За минуту объясни, кому пригодится сервис и какое решение он поможет принять. На доске запиши этапы работы команды от задачи и схемы до кода и проверки. Цель первой версии — вручную записать цены через админку и увидеть, где товар дешевле в выбранный день.

## Слайды 9–10 · Один товар, два магазина, три наблюдения

| Товар | Магазин | День | Цена, ₽ |
|---|---|---|---|
| H1 | Север | 19 декабря | 900 |
| H1 | Север | 20 декабря | 800 |
| H1 | Юг | 20 декабря | 850 |

Сколько нужно товаров? Что потеряем, если просто заменить 900 на 800? На сколько упала цена в «Севере» и сколько сэкономим сегодня по сравнению с «Югом»?

В catalog уже есть Product. Его price остаётся ценой для старой витрины. Историю пишем отдельно. Каждая запись PriceHistory связана с одним Product и одним Store. Категорию из слайда 9 пока оставим для расширения. Сравнить цены можно без изменения старых таблиц.

## Слайды 11–14 · Проверяем существующий проект

Открой терминал в папке с manage.py и выбери прежнее окружение проекта.

```sh
python manage.py check
python manage.py showmigrations catalog
python manage.py runserver
```

Проверь главную и /admin/. У catalog должна стоять отметка [X] у начальной миграции. При ошибке подключения проверь прежнюю базу и службу PostgreSQL. Не создавай проект или базу повторно. Останови сервер сочетанием Ctrl+C перед следующей командой.

## Шаги по слайдам

Ссылка в названии показывает файл на этом шаге. В «Изменениях» видны только добавленные и убранные строки. Пути mysite/tracker и mysite/mysite отсчитываются от корня репозитория.

| Шаг | Слайды | Открыть | Что проверить | Разница |
|---|---|---|---|---|
| 01 | 1–14 | [Проектируем историю цен и проверяем каталог](https://github.com/timkiberone8-eng/python-kiber/blob/40bfea40318e1b3a9598de1593051e89fe511355/session16/lesson24/README.md) | Нарисуй связи и открой старую главную. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/40bfea40318e1b3a9598de1593051e89fe511355) |
| 02 | 15–16 | [Подключаем приложение tracker](https://github.com/timkiberone8-eng/python-kiber/blob/74f898bdb748ba1a8d711c5f8ec41fd62761eb2a/mysite/tracker/apps.py) | Команды и настройка под таблицей. Если tracker есть, повторно его не создавай. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/74f898bdb748ba1a8d711c5f8ec41fd62761eb2a) |
| 03 | 17 | [Описываем магазин Store](https://github.com/timkiberone8-eng/python-kiber/blob/b80011d11cf9d8f1fe024179a0719071ef9ede9d/mysite/tracker/models.py) | Пиши в tracker/models.py. Какое имя покажет список магазинов? | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/b80011d11cf9d8f1fe024179a0719071ef9ede9d) |
| 04 | 17–18 | [Связываем цену с товаром и магазином](https://github.com/timkiberone8-eng/python-kiber/blob/480371a6fbc2e0486873116df35ff1b12ec6bac2/mysite/tracker/models.py) | Почему в одной записи нужны две ссылки и дата? | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/480371a6fbc2e0486873116df35ff1b12ec6bac2) |
| 05 | 19 | [Показываем историю цен в админке](https://github.com/timkiberone8-eng/python-kiber/blob/850316a22e7e268128d9d200ef72160e9cc61474/mysite/tracker/admin.py) | Заполни tracker/admin.py. До миграции таблиц ещё нет. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/850316a22e7e268128d9d200ef72160e9cc61474) |
| 06 | 20–21 | [Создаём таблицы приложения tracker](https://github.com/timkiberone8-eng/python-kiber/blob/ad6b5a34281ba1607e57b8d80d52b9331b9786aa/mysite/tracker/migrations/0001_initial.py) | Миграцию создаёт Django. Команды и проверка ниже. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/ad6b5a34281ba1607e57b8d80d52b9331b9786aa) |

### Шаг 02 · Слайды 15–16

Если tracker уже есть, пропусти startapp. При самостоятельной работе в папке с manage.py выполни один раз

```sh
python manage.py startapp tracker
```

В mysite/settings.py внутри существующего списка INSTALLED_APPS оставь остальные приложения и проверь запятую после catalog. Конец списка выглядит так

```python
    'catalog',
    'tracker.apps.TrackerConfig',
]
```

В tracker/apps.py добавь verbose_name по образцу. Выполни python manage.py check. Дальше переходи к шагам 03–05. Существующий catalog/admin.py оставь без изменений.

### Шаг 06 · Слайды 20–21

На своём ПК создай миграцию командой makemigrations. Если у тебя уже есть готовая миграция из учебника, начни с showmigrations. Вручную файл миграции переписывать не нужно.

```sh
python manage.py makemigrations tracker
python manage.py showmigrations tracker
python manage.py migrate tracker
python manage.py showmigrations tracker
python manage.py runserver
```

После migrate рядом с 0001_initial должна стоять отметка [X]. Для [админки](http://127.0.0.1:8000/admin/) используй прежнюю учётную запись. Только если администратора ещё нет, останови сервер, выполни python manage.py createsuperuser и снова запусти сервер.

### Шаг 07 · Слайд 22 · Проверка без подсказок

1. В разделе Catalog выбери существующий товар или создай H1 с ценой 900. Запомни его цену на главной.
2. В разделе «Сравнение цен» создай магазины «Север» и «Юг». Для учебных ссылок подойдут https://example.com/north и https://example.com/south.
3. Внеси три наблюдения из таблицы выше с датами одного года. Каждый раз выбирай один и тот же товар.
4. В списке истории выбери товар и сравни две строки за 20 декабря. Какая будет первой и почему? Затем найди, на сколько изменилась цена в одном магазине.
5. Обнови главную. Объясни, откуда витрина берёт цену и почему запись в истории её не перезаписывает.

Если осталось пять минут, добавь четвёртое наблюдение для «Юга» за 21 декабря. Покажи, что данные за 20 декабря сохранились. На следующем занятии разберём, как заполнять такие записи парсером.
