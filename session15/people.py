class Person:
    def __init__(self, name, age):
        # У каждого человека свои имя и возраст.
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Меня зовут {self.name}, мне {self.age} лет.")


person = Person("Лена", 25)
person.introduce()
