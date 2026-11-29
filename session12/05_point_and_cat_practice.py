# Уроки 18–19: разбор самостоятельных задач Point, TriangleChecker и Cat
# ЗАПУСК: python session12/05_point_and_cat_practice.py


# 1. Координаты точки (урок 18 + инкапсуляция из урока 19).
# В отличие от слайда 26 урока 19 здесь исправлены две частые ошибки:
# - __init__ тоже вызывает set_x / set_y, чтобы проверка работала сразу при создании;
# - проверка использует "is not None", поэтому координата 0 не отбрасывается как False.
class Point:
    __count = 0

    def __init__(self, x=0, y=0):
        self.__x = 0
        self.__y = 0
        self.set_x(x)
        self.set_y(y)
        Point.__count += 1

    def __str__(self):
        return f'({self.__x}, {self.__y})'

    @classmethod
    def get_count(cls):
        return cls.__count

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def check_value(self, value):
        # Принимаем числа (кроме bool, так как в Python bool — подкласс int)
        # и строки вида "12", "-5", "3.5".
        if isinstance(value, bool):
            return None
        if isinstance(value, (int, float)):
            return value
        if isinstance(value, str):
            try:
                return float(value)
            except ValueError:
                return None
        return None

    def set_x(self, value):
        checked = self.check_value(value)
        if checked is not None:
            self.__x = checked
        else:
            raise ValueError(f'Координата x должна быть числом, получено: {value!r}')

    def set_y(self, value):
        checked = self.check_value(value)
        if checked is not None:
            self.__y = checked
        else:
            raise ValueError(f'Координата y должна быть числом, получено: {value!r}')


# 2. Странные отрезки (урок 18, задача 4).
class TriangleChecker:
    def __init__(self, sides):
        self.sides = sides

    def is_triangle(self):
        if not all(isinstance(side, (int, float)) and not isinstance(side, bool) for side in self.sides):
            return 'Нужно вводить только числа!'
        if not all(side > 0 for side in self.sides):
            return 'С отрицательными числами ничего не выйдет!'
        sorted_sides = sorted(self.sides)
        if sorted_sides[0] + sorted_sides[1] > sorted_sides[2]:
            return 'Ура, можно построить треугольник!'
        return 'Жаль, но из этого треугольник не сделать.'


# 3. Кошка (урок 19, задача 2): имя из букв, возраст 0..30, приватные поля.
class Cat:
    count = 0

    def __init__(self, name, age):
        self.__name = ''
        self.__age = 0
        self.set_name(name)
        self.set_age(age)
        Cat.count += 1

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self, value):
        if isinstance(value, str) and value.isalpha():
            self.__name = value
        else:
            raise ValueError('Ошибка в имени: нужны только буквы')

    def set_age(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= 30:
            self.__age = value
        else:
            raise ValueError('Ошибка в возрасте: нужен диапазон от 0 до 30')


print('--- Point ---')
p1 = Point(0, '-5')
p2 = Point(3.5, 4)
print('Точки:', p1, p2, '| всего создано:', Point.get_count())

print('\n--- TriangleChecker ---')
for sides in ([2, 3, 4], [77, 3, 4], [77, 3, 'Сторона3'], [77, -3, 4]):
    print(sides, '->', TriangleChecker(sides).is_triangle())

print('\n--- Cat ---')
little_cat = Cat('Murka', 4)
print('Кот:', little_cat.get_name(), little_cat.get_age())
# На слайдах была опечатка little_cat._Human__age = 99 — для Cat правильное имя такое:
little_cat._Cat__age = 12
print('После _Cat__age = 12:', little_cat.get_age())
