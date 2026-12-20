# Занятие 16 · Парсер валют

Открой **код** нужного шага и продолжай в своём файле kurs_valut.py. По ссылке «Изменения» видно, какие строки добавились или исчезли. В папке main лежит последний шаг.

[Курсы Банка России](https://www.cbr.ru/currency_base/daily/) · [Урок 23](https://drive.google.com/file/d/1y25ovZdRwISnjDnWN5Nnw52TDB82BVOx/view)

Запуск из папки со скриптом

```sh
python -m pip install requests beautifulsoup4
python kurs_valut.py
```

Слайды 2–4 посвящены запросам и заголовкам, слайд 9 — автоматизации браузера. Для этой таблицы достаточно Requests. На слайде 10 ставим задачу, к конвертеру возвращаемся после CSV.

| Шаг | Слайд | Что делаем | Проверка | Разница |
|---|---|---|---|---|
| 01 | 5 | [Запрашиваем страницу ЦБ](https://github.com/timkiberone8-eng/python-kiber/blob/f6b998d739288d9421a42965cc832f19c062a733/session16/rates_parser.py) | При успешном запросе получим 200. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/f6b998d739288d9421a42965cc832f19c062a733) |
| 02 | 6 | [Смотрим первые 1000 символов HTML](https://github.com/timkiberone8-eng/python-kiber/blob/26d3e99290051fde3b1911a2192415ede1a3e3ac/session16/rates_parser.py) | Найди в выводе начало HTML. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/26d3e99290051fde3b1911a2192415ede1a3e3ac) |
| 03 | 7 | [Создаём объект BeautifulSoup](https://github.com/timkiberone8-eng/python-kiber/blob/d3895297e90f3a11e8f90570e994f05acc4120c5/session16/rates_parser.py) | Найди тег title. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/d3895297e90f3a11e8f90570e994f05acc4120c5) |
| 04 | 8 | [Извлекаем текст заголовка](https://github.com/timkiberone8-eng/python-kiber/blob/7a26606998678cec6cd59189f859d49952abc8ae/session16/rates_parser.py) | Остался только текст. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/7a26606998678cec6cd59189f859d49952abc8ae) |
| 05 | 10 | [Находим таблицу курсов](https://github.com/timkiberone8-eng/python-kiber/blob/f6b80776622f6fe82c048bf9d41955eea410ab30/session16/rates_parser.py) | Где указан номинал? | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/f6b80776622f6fe82c048bf9d41955eea410ab30) |
| 06 | 11 | [Собираем строки таблицы](https://github.com/timkiberone8-eng/python-kiber/blob/36f2326498faa6c8435f6f83a43bfbb638dd0140/session16/rates_parser.py) | Найди пять ячеек. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/36f2326498faa6c8435f6f83a43bfbb638dd0140) |
| 07 | 11 | [Пропускаем шапку и проверяем ячейки](https://github.com/timkiberone8-eng/python-kiber/blob/e257e304fe0baa06346e933cd64640b43036140d/session16/rates_parser.py) | Почему шапка пропущена? | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/e257e304fe0baa06346e933cd64640b43036140d) |
| 08 | 11 | [Печатаем коды и названия](https://github.com/timkiberone8-eng/python-kiber/blob/0030a37882ddc51c7a405791a22137ddf07ea9a3/session16/rates_parser.py) | Найди JPY. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/0030a37882ddc51c7a405791a22137ddf07ea9a3) |
| 09 | 12 | [Преобразуем номинал и курс в числа](https://github.com/timkiberone8-eng/python-kiber/blob/7f379309ef9e2428b9dd80c7024d9f2451ad23ea/session16/rates_parser.py) | Сверь количество единиц с сайтом. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/7f379309ef9e2428b9dd80c7024d9f2451ad23ea) |
| 10 | 12 | [Считаем рубли за одну единицу](https://github.com/timkiberone8-eng/python-kiber/blob/6063dc015ef590464a8524902afad11b3819a72d/session16/rates_parser.py) | Проверь JPY делением вручную. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/6063dc015ef590464a8524902afad11b3819a72d) |
| 11 | 13 | [Собираем курсы в словарь](https://github.com/timkiberone8-eng/python-kiber/blob/68b5dfd10b91392d22bcc6c5f5ed28fb816bc14d/session16/rates_parser.py) | Как получить курс по коду? | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/68b5dfd10b91392d22bcc6c5f5ed28fb816bc14d) |
| 12 | 13 | [Записываем таблицу в CSV](https://github.com/timkiberone8-eng/python-kiber/blob/34fb2fc12f27322d0fa2724981be721236b0d27c/session16/rates_parser.py) | Открой currency_rates.csv рядом со скриптом. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/34fb2fc12f27322d0fa2724981be721236b0d27c) |
| 13 | 10 | [Добавляем конвертацию рублей](https://github.com/timkiberone8-eng/python-kiber/blob/29b3c91b2ecfda2e169280b06fd345df720e9fde/session16/rates_parser.py) | Замени JPY на USD, потом на XXX. | [Изменения](https://github.com/timkiberone8-eng/python-kiber/commit/29b3c91b2ecfda2e169280b06fd345df720e9fde) |

### Если нет сети

Сохрани [учебную таблицу](../session15/rates.html) рядом с программой как rates.html. С шага 03 замени блок от url до html = response.text включительно на две строки

```python
from pathlib import Path
html = Path(__file__).with_name("rates.html").read_text(encoding="utf-8")
```

В учебной таблице три валюты. За 100 иен дают 60 рублей, за одну — 0,6. На сайте числа меняются. Перед повторной записью закрой CSV в Excel.

### Самостоятельно · слайд 15

Сохрани значения одной валюты за несколько дат в отдельном файле с датой курса. Построй график по этим точкам. Файл currency_rates.csv хранит только последний запуск.
