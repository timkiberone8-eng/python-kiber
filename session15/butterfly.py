class Can_fly:
    def __init__(self, name, visota, skorost):
        self.__name = name
        self.visota = 0
        self.skorost = 0

    # Имя записано в Can_fly. Здесь Python знает, как найти это поле.
    def get_name(self):
        return self.__name

    def vzlet(self):
        pass
    def letet(self):
        pass
    def prizemlitsa(self):
        self.skorost = 0
        self.visota = 0

# Везде пишем skorost так же, как при создании объекта.
class Babochka(Can_fly):
    # Внутри Babochka запись self.__name ищет _Babochka__name.
    # Родитель создал _Can_fly__name. Читаем его через унаследованный метод.
    def vzlet(self):
        if (self.skorost == 0 and self.visota == 0):
            self.skorost= int(input("Введите скорость: "))
            self.visota= int(input("Введите высоту: "))
            if (self.skorost <= 0 or self.visota <= 0):
                print("Ошибка. неверная скорость или высота")
                super().prizemlitsa()
            else:
                print(f'{self.get_name()} взлетел(а). скорость: {self.skorost}, Высота: {self.visota}')
        else:
            print(f'{self.get_name()} уже летит')
    def letet(self):
        if (self.skorost == 0 and self.visota == 0):
            print(f'{self.get_name()} не взлетел(а)')
        else:
            print(f'{self.get_name()} летит...')
    def prizemlitsa(self):
        super().prizemlitsa()
        print(f'{self.get_name()} приземлился(приземлилась)')


babochka1 = Babochka("Бабочка Маша", 0, 0)
babochka1.vzlet()
babochka1.letet()
babochka1.vzlet()
babochka1.prizemlitsa()
