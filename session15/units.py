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


unit = Unit()
unit.take_damage(30)
print(unit.get_hp())
