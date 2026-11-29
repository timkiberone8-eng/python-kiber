# Урок 20, задача 3: Домашние роботы (слайд 22)
# ЗАПУСК: python session13/solutions/02_home_robots.py
#
# Особенность задачи: здесь три уровня наследования и вызов super().operate()
# внутри обычного метода (а не только в __init__).


class Robot:
    def __init__(self, model):
        self.model = model

    def operate(self):
        print(f'Робот модели {self.model} начинает работу.')


class VacuumCleanerRobot(Robot):
    def __init__(self, model):
        super().__init__(model)
        self.bag_load = 0

    def operate(self):
        self.bag_load += 1
        print(f'Робот-пылесос {self.model} пылесосит пол. Заполненность мешка: {self.bag_load}')


class SecurityRobot(Robot):
    def __init__(self, model, alarm):
        super().__init__(model)
        self.alarm = alarm

    def operate(self):
        print(f'Робот-охранник {self.model} патрулирует дом (сигнализация: {self.alarm}).')


class UnderwaterSecurityRobot(SecurityRobot):
    def __init__(self, model, alarm, depth):
        super().__init__(model, alarm)
        self.depth = depth

    def operate(self):
        # Сначала делаем всё, что умеет обычный робот-охранник:
        super().operate()
        # Затем добавляем своё поведение:
        print(f'Охрана ведётся под водой на глубине {self.depth} м.')


vacuum = VacuumCleanerRobot('CleanBot-1')
guard = SecurityRobot('Guard-X', 'Сирена 110 дБ')
pool_guard = UnderwaterSecurityRobot('AquaGuard-3000', 'Гидролокатор', 2.5)

for robot in (vacuum, guard, pool_guard):
    robot.operate()
    print()
