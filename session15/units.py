class Unit:
    def __init__(self, hp=100):
        # Только Unit обращается к приватному полю напрямую.
        self.__hp = max(0, hp)

    def get_hp(self):
        return self.__hp

    def set_hp(self, hp):
        # Остаток здоровья не может быть отрицательным.
        self.__hp = max(0, hp)

    def take_damage(self, damage):
        # По условию у базового юнита здоровье не меняется.
        pass


class Soldier(Unit):
    def take_damage(self, damage):
        # Как с именем бабочки, читаем поле через метод родителя.
        self.set_hp(self.get_hp() - damage)


class Citizen(Unit):
    def take_damage(self, damage):
        # У этого класса здоровье уменьшается вдвое быстрее.
        self.set_hp(self.get_hp() - 2 * damage)


unit = Unit()
soldier = Soldier()
citizen = Citizen()

# У всех одинаковый вызов, но правила задаёт каждый класс.
for hero in [unit, soldier, citizen]:
    hero.take_damage(30)
    print(type(hero).__name__, hero.get_hp())
