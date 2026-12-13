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


vacuum = VacuumCleanerRobot("V1")
vacuum.operate()
