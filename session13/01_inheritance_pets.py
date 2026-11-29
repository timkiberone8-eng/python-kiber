# Урок 20, шаг 1: наследование — выносим общее в класс-родитель Pet
# ЗАПУСК: python session13/01_inheritance_pets.py


# Общий класс-родитель: здесь лежит всё, что одинаково у домашних животных.
class Pet:
    count = 0
    legs = 4
    has_tail = True

    def __init__(self, name, age):
        self.__name = ''
        self.__age = 0
        self.set_name(name)
        self.set_age(age)
        Pet.count += 1

    def set_age(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= 100:
            self.__age = value
        else:
            raise ValueError('Ошибка в возрасте')

    def set_name(self, value):
        if isinstance(value, str) and value.isalpha():
            self.__name = value
        else:
            raise ValueError('Ошибка в имени')

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def __str__(self):
        tail = 'ДА' if self.has_tail else 'НЕТ'
        return f'Всего ног: {self.legs}\nХвост присутствует - {tail}'


# Классы-наследники указывают родителя в скобках: class Имя(Родитель).
# Они автоматически получают __init__, геттеры, сеттеры, __str__, legs и has_tail.
class Cat(Pet):
    def sound(self):
        print('Мяу')


class Dog(Pet):
    def sound(self):
        print('Гав')


# У паука другие характеристики — переопределяем только то, что отличается.
# (На слайде 14 опечатка «лап не 2, а 8» — у Pet по умолчанию 4 лапы.)
class Spider(Pet):
    has_tail = False
    legs = 8

    def sound(self):
        print('...')


little_cat = Cat('Murka', 2)
little_dog = Dog('Sharik', 5)
spider = Spider('SpiderMan', 1)

for pet in (little_cat, little_dog, spider):
    print(pet.get_name())
    print(pet.get_age())
    print(pet)
    pet.sound()
    print()

print('Всего животных создано:', Pet.count)
