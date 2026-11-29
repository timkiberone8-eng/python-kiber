# Урок 21, срез — задача 4: Карма (слайд 14)
# ЗАПУСК: python session13/solutions/08_karma.py

from pathlib import Path
import random

KARMA_GOAL = 500


class KillError(Exception):
    pass


class DrunkError(Exception):
    pass


class CarCrashError(Exception):
    pass


class GluttonyError(Exception):
    pass


class DepressionError(Exception):
    pass


ERRORS = (KillError, DrunkError, CarCrashError, GluttonyError, DepressionError)


def one_day():
    # С вероятностью 1 к 10 выбрасываем одно из пяти исключений.
    if random.randint(1, 10) == 1:
        raise random.choice(ERRORS)('Кармическое испытание')
    return random.randint(1, 7)


log_path = Path(__file__).with_name('karma.log')
karma = 0
day = 0
errors_count = 0

with open(log_path, 'w', encoding='utf-8') as log_file:
    while karma < KARMA_GOAL:
        day += 1
        try:
            karma += one_day()
        except ERRORS as err:
            errors_count += 1
            log_file.write(f'День {day}: {type(err).__name__} — {err}\n')

print(f'Просветление достигнуто за {day} дн.! Карма: {karma}, ошибок в логе: {errors_count}')
print('Лог записан в:', log_path)
