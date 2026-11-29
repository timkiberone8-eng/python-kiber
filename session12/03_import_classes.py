# Уроки 18–19: импорт классов из отдельного модуля our_class.py
# ЗАПУСК: python session12/03_import_classes.py

# Вариант 1 (урок 18): импортируем модуль целиком и пишем имя_модуля.Класс
import our_class

# Вариант 2 (урок 19): достаём конкретный класс, чтобы не писать префикс our_class.
# На слайде урока 19 показан from our_class import * — в проектах лучше указывать
# конкретные имена (School, Student), чтобы случайно не перезаписать свои переменные.
from our_class import School

print('--- Вариант 1: import our_class ---')
school_1 = our_class.School(2)
school_1.grow_all()

print('\n--- Вариант 2: from our_class import School ---')
school_2 = School(3)
for _ in range(3):
    school_2.grow_all()
school_2.are_all_grown_up()
