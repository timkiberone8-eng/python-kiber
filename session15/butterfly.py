class Can_fly:
    def __init__(self, name, visota, skorost):
        self.__name = name
        self.visota = 0
        self.skorost = 0
    def vzlet(self):
        pass
    def letet(self):
        pass
    def prizemlitsa(self):
        self.skorost = 0
        self.visota = 0

# Везде пишем skorost так же, как при создании объекта.
class Babochka(Can_fly):
    def vzlet(self):
        if (self.skorost == 0 and self.visota == 0):
            self.skorost= int(input("Введите скорость: "))
            self.visota= int(input("Введите высоту: "))
            if (self.skorost <= 0 or self.visota <= 0):
                print("Ошибка. неверная скорость или высота")
                super().prizemlitsa()
            else:
                print(f'{self.__name} взлетел(а). скорость: {self.skorost}, Высота: {self.visota}')
        else:
            print(f'{self.__name} уже летит')
    def letet(self):
        if (self.skorost == 0 and self.visota == 0):
            print(f'{self.__name} не взлетел(а)')
        else:
            print(f'{self.__name} летит...')
    def prizemlitsa(self):
        super().prizemlitsa()
        print(f'{self.__name} прриземлился(приземлилась)')


babochka1 = Babochka("Бабочка Маша", 0, 0)
# Посмотри, под каким именем сохранилось поле. Сравни с ошибкой ниже.
print(vars(babochka1))
babochka1.vzlet()
babochka1.letet()
babochka1.vzlet()
babochka1.prizemlitsa()
