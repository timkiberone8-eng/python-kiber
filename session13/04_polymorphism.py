# Урок 21, шаг 4: полиморфизм в коде (в слайдах 4–8 урока 21 этого примера нет)
# ЗАПУСК: python session13/04_polymorphism.py
#
# Идея полиморфизма: у разных объектов есть метод с ОДИНАКОВЫМ именем,
# но каждый класс выполняет его по-своему. Внешнему коду всё равно, кто именно перед ним.


class Pet:
    def __init__(self, name):
        self.name = name

    def walk(self):
        print(f'{self.name}: просто гуляет')


class Cat(Pet):
    # Переопределяем (переписываем) родительский метод walk в наследнике.
    def walk(self):
        print(f'{self.name}: мягко крадётся по крыше')


class Dog(Pet):
    def walk(self):
        print(f'{self.name}: бежит рядом на поводке')


# Класс Parrot вообще не унаследован от Pet, но тоже умеет walk() —
# в Python полиморфизм работает и для несвязанных классов (главное, чтобы было имя метода).
class Parrot:
    def __init__(self, name):
        self.name = name

    def walk(self):
        print(f'{self.name}: прыгает по жёрдочке')


pets = [Cat('Мурка'), Dog('Шарик'), Parrot('Кеша')]

# Одна и та же команда pet.walk() даёт разное поведение у разных объектов:
for pet in pets:
    pet.walk()
