# Урок 21, срез — задача 3: Налоги (слайд 13)
# ЗАПУСК: python session13/solutions/07_taxes.py


class Property:
    def __init__(self, worth):
        self.worth = worth

    def calculate_tax(self):
        return 0


class Apartment(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 1000


class Car(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 200


class CountryHouse(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 500


def main():
    money = float(input('Сколько у вас денег? '))
    apartment_worth = float(input('Стоимость квартиры: '))
    car_worth = float(input('Стоимость машины: '))
    house_worth = float(input('Стоимость дачи: '))

    properties = [
        ('Квартира', Apartment(apartment_worth)),
        ('Машина', Car(car_worth)),
        ('Дача', CountryHouse(house_worth)),
    ]

    total_tax = 0
    for title, item in properties:
        tax = item.calculate_tax()
        total_tax += tax
        print(f'{title}: налог = {tax:.2f}')

    print(f'Общий налог: {total_tax:.2f}')
    if money < total_tax:
        print(f'Не хватает денег: {total_tax - money:.2f}')
    else:
        print(f'Денег хватает! Останется: {money - total_tax:.2f}')


if __name__ == '__main__':
    main()
