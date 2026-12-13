class Robot:
    def __init__(self, model):
        self.model = model

    def operate(self):
        print(f"{self.model} начинает работу.")


class VacuumCleanerRobot(Robot):
    def __init__(self, model):
        super().__init__(model)
        # У каждого нового пылесоса пустой мешок.
        self.bag_load = 0

    def operate(self):
        print(f"{self.model} пылесосит пол. Мешок заполнен на {self.bag_load}%.")


class SecurityRobot(Robot):
    def __init__(self, model, alarm):
        super().__init__(model)
        self.alarm = alarm

    def operate(self):
        print(f"{self.model} патрулирует дом. Сигнализация — {self.alarm}.")


vacuum = VacuumCleanerRobot("V1")
guard = SecurityRobot("S2", "сирена")

# Для каждого робота вызываем один и тот же метод.
for robot in [vacuum, guard]:
    robot.operate()
