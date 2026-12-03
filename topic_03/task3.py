student = {"name": "Bogdan", "group": "KB-252", "age": 18}
print("Словник:", student)

print("Ключі:", student.keys())
print("Значення:", student.values())
print("Пари:", student.items())

student.update({"age": 19, "city": "Chernihiv"})
print("Після update():", student)

del student["city"]
print("Після del student['city']:", student)

student.clear()
print("Після clear():", student)
