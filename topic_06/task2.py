students = [
    {"name": "Богдан", "mark": 92},
    {"name": "Влад", "mark": 85},
    {"name": "Анастасія", "mark": 95},
    {"name": "Олег", "mark": 74},
    {"name": "Марія", "mark": 88}
]

print("Сортування за ім'ям:")
for s in sorted(students, key=lambda item: item["name"]):
    print(s["name"], "-", s["mark"])

print("\nСортування за оцінкою:")
for s in sorted(students, key=lambda item: item["mark"]):
    print(s["name"], "-", s["mark"])
