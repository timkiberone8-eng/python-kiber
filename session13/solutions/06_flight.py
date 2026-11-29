# Урок 21, срез — задача 2: Полёт (слайд 12)
# ЗАПУСК: python session13/solutions/06_flight.py
#
# CanFly — базовый класс-роль: объекты от него самого обычно не создают,
# но он задаёт общие атрибуты и контракт методов для бабочки и ракеты.


class CanFly:
    def __init__(self):
        self.height = 0
        self.speed = 0

    def take_off(self):
        pass

    def fly(self):
        pass

    def land(self):
        self.height = 0
        self.speed = 0

    def show_info(self):
        print(f'{self.__class__.__name__}: высота = {self.height}, скорость = {self.speed}')


class Butterfly(CanFly):
    def take_off(self):
        self.height = 1

    def fly(self):
        self.speed = 0.5


class Rocket(CanFly):
    def take_off(self):
        self.height = 500
        self.speed = 1000

    def land(self):
        self.height = 0
        self.speed = 0
        self.boom()

    def boom(self):
        print('Бабах! Ракета взорвалась при посадке!')


butterfly = Butterfly()
butterfly.take_off()
butterfly.fly()
butterfly.show_info()
butterfly.land()
butterfly.show_info()

print()

rocket = Rocket()
rocket.take_off()
rocket.show_info()
rocket.land()
rocket.show_info()
