# Модуль с классами Student и School (вынесены из основного файла, уроки 18–19).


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
