# Урок 20, задача 2: Автомобили (слайд 22)
# ЗАПУСК: python session13/solutions/01_cars.py


class Car:
    def __init__(self, model):
        self.model = model

    def say_model(self):
        print(f'Модель автомобиля: {self.model}')

    def drive(self):
        print(f'{self.model} поехал!')


class Truck(Car):
    def __init__(self, model):
        super().__init__(model)
        self.trunk_load = 0

    def load(self):
        self.trunk_load += 1
        print(f'{self.model}: загрузили багажник (сейчас {self.trunk_load})')

    def unload(self):
        if self.trunk_load > 0:
            self.trunk_load -= 1
            print(f'{self.model}: разгрузили багажник (сейчас {self.trunk_load})')
        else:
            print(f'{self.model}: багажник уже пуст!')


class PassengerCar(Car):
    def __init__(self, model, navigation):
        super().__init__(model)
        self.navigation = navigation

    def enable_navigation(self):
        print(f'{self.model}: включена навигация «{self.navigation}»')


truck = Truck('КамАЗ')
truck.say_model()
truck.drive()
truck.load()
truck.unload()
truck.unload()

print()

sedan = PassengerCar('Lada Vesta', 'Яндекс Навигатор')
sedan.say_model()
sedan.drive()
sedan.enable_navigation()
