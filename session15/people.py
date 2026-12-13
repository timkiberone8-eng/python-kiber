class Person:
    def __init__(self, name, age):
        # У каждого человека свои имя и возраст.
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Меня зовут {self.name}, мне {self.age} лет.")


class Student(Person):
    def __init__(self, name, age, student_id, university):
        # Person уже умеет сохранять имя и возраст для этого объекта.
        super().__init__(name, age)
        self.student_id = student_id
        self.university = university

    def introduce(self):
        # Сначала общее представление, потом сведения об учёбе.
        super().introduce()
        print(f"Мой вуз — {self.university}, билет № {self.student_id}.")


class Teacher(Person):
    # Чтобы назвать предмет, принимаем его вместе с зарплатой.
    def __init__(self, name, age, salary, subject):
        super().__init__(name, age)
        self.salary = salary
        self.subject = subject

    def introduce(self):
        super().introduce()
        print(f"Я преподаю предмет «{self.subject}».")


person = Person("Лена", 25)
student = Student("Илья", 19, 407, "ЯрГУ")
teacher = Teacher("Анна", 35, 70000, "Информатика")

# Python выбирает метод по объекту, который сейчас в переменной guest.
for guest in [person, student, teacher]:
    guest.introduce()
