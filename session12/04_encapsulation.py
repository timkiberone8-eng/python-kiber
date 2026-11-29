# Урок 19: инкапсуляция, приватные атрибуты, геттеры и сеттеры
# ЗАПУСК: python session12/04_encapsulation.py


class Person:
    # Два подчёркивания (__) делают атрибут приватным:
    # снаружи нельзя напрямую прочитать или испортить счётчик Person.__count.
    __count = 0

    def __init__(self, name, age):
        self.__name = name
        self.__age = 0
        # Начальное значение тоже прогоняем через сеттер с проверкой.
        self.set_age(age)
        Person.__count += 1

    def __str__(self):
        return f'Name: {self.__name},\tAge: {self.__age}'

    # Геттер (get) — безопасно возвращает значение скрытого атрибута.
    def get_count(self):
        return Person.__count

    def get_info(self):
        return self.__name, self.__age

    # Сеттер (set) — меняет значение только после проверки правил.
    def set_age(self, age):
        if isinstance(age, int) and 1 <= age <= 90:
            self.__age = age
        else:
            raise ValueError('Недопустимый возраст (нужно целое число от 1 до 90)')


danya = Person('Danya', 15)
print(danya)
print('Создано объектов:', danya.get_count())
print('Через get_info:', danya.get_info())

danya.set_age(16)
print('После set_age(16):', danya)

# Проверка 1: напрямую снаружи __count недоступен.
try:
    print(Person.__count)
except AttributeError as err:
    print('Прямой доступ закрыт -> AttributeError:', err)

# Проверка 2: сеттер не пропускает недопустимый возраст.
try:
    danya.set_age(-5)
except ValueError as err:
    print('Сеттер сработал -> ValueError:', err)

# Проверка 3: в Python сокрытие работает через переименование _ИмяКласса__атрибут
# (name mangling). Так можно обратиться в крайнем случае, но в обычном коде так не делают.
print('Доступ по внутреннему имени _Person__count:', Person._Person__count)
