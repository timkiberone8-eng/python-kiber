# Урок 18: метод __init__ и взаимодействие нескольких классов
# ЗАПУСК: python session12/02_init_and_school.py


# 1. __init__ автоматически запускается при создании объекта User(...).
# Так не нужно задавать login, password и user_name вручную после создания.
class User:
    def __init__(self, login, password, user_name):
        self.login = login
        self.password = password
        self.user_name = user_name
        # Важно: пустой список создаём внутри __init__, а не в теле класса!
        # Список в теле класса стал бы одним общим списком для всех пользователей.
        self.friends = []

    def add_friend(self, friend_name):
        self.friends.append(friend_name)

    def print_info(self):
        print(f'Login: {self.login} | Name: {self.user_name} | Друзья: {self.friends}')


print('--- Часть 1: __init__ и свой список у каждого объекта ---')
user_1 = User('makar', '1234', 'makarchik')
user_2 = User('sasha', '5678', 'sasha_dev')
user_1.add_friend('Тимур')

user_1.print_info()
user_2.print_info()


# 2. Взаимодействие двух классов: задача «Скоро ЕГЭ».
# School создаёт список объектов Student и вызывает их методы.
class Student:
    states = {
        0: 'Подготовительные курсы',
        1: 'Начальная',
        2: 'Средняя',
        3: 'Старшая',
    }

    def __init__(self, index):
        self.index = index
        self.state = 0

    def grow(self):
        if self.state < 3:
            self.state += 1
        self.print_state()

    def is_grown(self):
        return self.state == 3

    def print_state(self):
        print(f'Ученик {self.index} сейчас: {Student.states[self.state]}')


class School:
    def __init__(self, count):
        # Внутри объекта School хранится список объектов Student.
        self.students = [Student(index) for index in range(1, count + 1)]

    def grow_all(self):
        print('Ученики переходят на следующий этап!')
        for student in self.students:
            student.grow()

    def are_all_grown_up(self):
        if not all(student.is_grown() for student in self.students):
            print('Не все ученики ещё дошли до старшей школы.')
            return False
        print('Все ученики выросли. Ура!')
        return True

    def print_all_states(self):
        for student in self.students:
            student.print_state()


print('\n--- Часть 2: School управляет объектами Student ---')
school = School(5)
school.are_all_grown_up()
for _ in range(3):
    school.grow_all()
school.are_all_grown_up()
