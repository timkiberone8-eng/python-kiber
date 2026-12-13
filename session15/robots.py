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


# Робот бассейна уже умеет всё, что умеет охранник.
class UnderwaterSecurityRobot(SecurityRobot):
    def __init__(self, model, alarm, depth):
        super().__init__(model, alarm)
        self.depth = depth

    def operate(self):
        # Вызываем патрулирование из SecurityRobot и добавляем глубину.
        super().operate()
        print(f"Охраняю бассейн под водой на глубине {self.depth} м.")


vacuum = VacuumCleanerRobot("V1")
guard = SecurityRobot("S2", "сирена")
pool = UnderwaterSecurityRobot("P3", "маяк", 2)

# Для каждого робота вызываем один и тот же метод.
for robot in [vacuum, guard, pool]:
    robot.operate()
