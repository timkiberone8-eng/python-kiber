# Урок 20, задача 4 (ДЗ): кастомные исключения и файл numbers.txt (слайд 23)
# ЗАПУСК: python session13/solutions/03_custom_exceptions_hw.py

from pathlib import Path


# Своё исключение наследуется от встроенного Exception.
# В Python есть встроенное ZeroDivisionError — не путаем с нашим DivisionError.
class DivisionError(Exception):
    pass


numbers_path = Path(__file__).with_name('numbers.txt')

with open(numbers_path, 'r', encoding='utf-8') as file:
    for line_num, raw_line in enumerate(file, start=1):
        line = raw_line.strip()
        if not line:
            continue

        first_str, second_str = line.split()
        a = float(first_str)
        b = float(second_str)

        try:
            if a < b:
                raise DivisionError(f'Нельзя делить меньшее на большее ({a} < {b})')
            result = a / b
            print(f'Строка {line_num}: {a} / {b} = {result}')
        except DivisionError as err:
            print(f'Строка {line_num}: DivisionError — {err}')
        except ZeroDivisionError:
            print(f'Строка {line_num}: деление на ноль ({a} / {b})')
