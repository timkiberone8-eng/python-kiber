# Урок 21, срез — задача 1: Юниты (слайд 11)
# ЗАПУСК: python session13/solutions/05_units.py
#
# Используем все три принципа:
# - инкапсуляция: здоровье __hp защищено, меняется через сеттер;
# - наследование: Soldier и Citizen от Unit;
# - полиморфизм: один метод take_damage() работает по-разному.


class Unit:
    def __init__(self, hp=100):
        self.__hp = hp

    def get_hp(self):
        return self.__hp

    def set_hp(self, new_hp):
        # Не даём здоровью уйти ниже нуля.
        self.__hp = max(0, new_hp)

    def take_damage(self, damage):
        # Базовый юнит получает 0 урона.
        self.set_hp(self.get_hp() - 0)

    def __str__(self):
        return f'{self.__class__.__name__}: HP = {self.get_hp()}'


class Soldier(Unit):
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage)


class Citizen(Unit):
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage * 2)


units = [Unit(100), Soldier(100), Citizen(100)]

for unit in units:
    unit.take_damage(30)
    print(unit)
