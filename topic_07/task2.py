class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Студент: {self.name}, вік: {self.age}"

students = [
    Student("Богдан", 19),
    Student("Влад", 18),
    Student("Анастасія", 18),
    Student("Іван", 20),
    Student("Марія", 17)
]

print("Відсортовані за віком:")
for st in sorted(students, key=lambda s: s.age):
    print(st)

print("\nВідсортовані за ім'ям:")
for st in sorted(students, key=lambda s: s.name):
    print(st)
