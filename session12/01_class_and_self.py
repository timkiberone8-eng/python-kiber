# Урок 17: классы, объекты, атрибуты, методы и self
# ЗАПУСК: python session12/01_class_and_self.py

# 1. До классов данные пользователя приходилось бы хранить словарём.
# При десятках пользователей одинаковые ключи легко перепутать или потерять.
user_dict = {
    'login': 'makar',
    'password': 'makar_top_123',
    'user_name': 'makarchik',
}


# 2. Класс — чертёж (модель), по которому создаются конкретные объекты.
class User:
    # Атрибуты класса (общие значения по умолчанию для всех объектов).
    login = 'admin'
    password = '0000'
    user_name = 'new_user'

    # Метод — функция внутри класса.
    # self — ссылка на конкретный объект, у которого вызвали метод (в C# это this).
    def print_info(self):
        print(f'Login: {self.login} | Password: {self.password} | Name: {self.user_name}')


print('--- Часть 1: класс User ---')
user_1 = User()
user_2 = User()

# Без метода пришлось бы каждый раз писать print(user_1.login, ...)
# Меняем атрибуты только у user_1, у user_2 останутся значения по умолчанию.
user_1.login = 'makar'
user_1.password = '1234'
user_1.user_name = 'makarchik'

user_1.print_info()
user_2.print_info()


# 3. Атрибут класса vs атрибут объекта (пример Toyota из урока 17).
class Toyota:
    color = 'red'
    price = 1_000_000
    max_speed = 200
    current_speed = 0

    def check_info(self):
        print(f'Цвет: {self.color}, цена: {self.price}, макс: {self.max_speed}, скорость: {self.current_speed}')

    def change_speed(self, new_speed):
        self.current_speed = new_speed


print('\n--- Часть 2: объект меняется, класс нет ---')
car = Toyota()
car.check_info()
car.change_speed(100)
car.check_info()

# Важно: self.current_speed = 100 изменил скорость только у объекта car.
# В самом чертеже (классе Toyota) атрибут класса остался равен 0.
print('Скорость в классе Toyota:', Toyota.current_speed)
