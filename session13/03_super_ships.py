# Урок 20, шаг 3: super().__init__() на примере задачи «Корабли»
# ЗАПУСК: python session13/03_super_ships.py
#
# Замечания к слайдам 18–20:
# - В презентации опечатки WarSheep / gan / аттакует — здесь имена исправлены.
# - В VS Code нет кнопки «Add super class call» из PyCharm — пишем super().__init__(model) вручную.


class Ship:
    def __init__(self, model):
        self.__model = model

    def __str__(self):
        return f'Модель: {self.__model}'

    def sail(self):
        print('Корабль куда-то поплыл')


class WarShip(Ship):
    def __init__(self, model, gun):
        # Вызываем __init__ родителя, чтобы он сам настроил self.__model.
        super().__init__(model)
        self.gun = gun

    def attack(self):
        print(f'Корабль атакует с помощью оружия: {self.gun}')


class CargoShip(Ship):
    def __init__(self, model):
        super().__init__(model)
        self.tonnage_load = 0

    def load(self):
        print('Загружаем корабль...')
        self.tonnage_load += 1
        print('Текущая загруженность:', self.tonnage_load)

    def unload(self):
        print('Разгружаем корабль...')
        if self.tonnage_load > 0:
            self.tonnage_load -= 1
        else:
            print('Корабль уже разгружен!')
        print('Текущая загруженность:', self.tonnage_load)


warship = WarShip('Эсминец', 'Пушка')
print(warship)
warship.sail()
warship.attack()

print()

cargoship = CargoShip('Сухогруз')
print(cargoship)
cargoship.sail()
cargoship.load()
cargoship.unload()
cargoship.unload()
