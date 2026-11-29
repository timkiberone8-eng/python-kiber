# Урок 21, повторение: задача «Все мы люди» (слайд 2)
# ЗАПУСК: python session13/solutions/04_people_review.py
#
# Замечание к слайду 2: в условии пункта 3 попросили добавить атрибут salary,
# а в introduce() вывести subject — здесь Teacher хранит оба атрибута.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f'Меня зовут {self.name}, мне {self.age} лет.')


class Student(Person):
    def __init__(self, name, age, student_id, university):
        super().__init__(name, age)
        self.student_id = student_id
        self.university = university

    def introduce(self):
        print(
            f'Я студент {self.name}, мне {self.age} лет, '
            f'вуз: {self.university}, билет № {self.student_id}.'
        )


class Teacher(Person):
    def __init__(self, name, age, salary, subject):
        super().__init__(name, age)
        self.salary = salary
        self.subject = subject

    def introduce(self):
        print(
            f'Я преподаватель {self.name}, мне {self.age} лет, '
            f'предмет: {self.subject}.'
        )


people = [
    Person('Алексей', 30),
    Student('Саша', 19, 'ST-204', 'ЯрГУ'),
    Teacher('Тимур', 28, 90_000, 'Python'),
]

for person in people:
    person.introduce()
