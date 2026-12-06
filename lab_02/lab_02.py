import csv
import os
from sys import argv

students = []

def load_students(filename):
    data = []
    if not os.path.exists(filename):
        return data
    with open(filename, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append({
                "name": row["Name"],
                "phone": row["Phone"],
                "email": row["Email"],
                "group": row["Group"]
            })
    data.sort(key=lambda x: x["name"])
    return data

def save_students(filename, data):
    fields = ["Name", "Phone", "Email", "Group"]
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for item in data:
            writer.writerow({
                "Name": item["name"],
                "Phone": item["phone"],
                "Email": item["email"],
                "Group": item["group"]
            })

def printAllList(data):
    if not data:
        print("Список порожній")
        return
    for elem in data:
        print(f"Name: {elem['name']}, Phone: {elem['phone']}, Email: {elem['email']}, Group: {elem['group']}")

def addNewElement(data, name, phone, email, group):
    newItem = {"name": name, "phone": phone, "email": email, "group": group}
    pos = 0
    for item in data:
        if name > item["name"]:
            pos += 1
        else:
            break
    data.insert(pos, newItem)

def deleteElement(data, name):
    for i, item in enumerate(data):
        if item["name"] == name:
            del data[i]
            return True
    return False

def updateElement(data, old_name, new_name, new_phone, new_email, new_group):
    pos = -1
    for i, item in enumerate(data):
        if item["name"] == old_name:
            pos = i
            break
    if pos == -1:
        return False

    old = data[pos]
    del data[pos]
    addNewElement(
        data,
        new_name or old["name"],
        new_phone or old["phone"],
        new_email or old["email"],
        new_group or old["group"]
    )
    return True

def main():
    if len(argv) < 2:
        print("Запуск: python lab_02.py lab2.csv")
        return

    filename = argv[1]
    students = load_students(filename)
    print(f"Завантажено записів: {len(students)}")

    while True:
        chouse = input("Action [ C create, U update, D delete, P print, X exit ]: ")
        match chouse:
            case "C" | "c":
                name = input("Enter name: ")
                phone = input("Enter phone: ")
                email = input("Enter email: ")
                group = input("Enter group: ")
                addNewElement(students, name, phone, email, group)
                print("Added")
            case "U" | "u":
                old_name = input("Enter name to update: ")
                found = any(s["name"] == old_name for s in students)
                if not found:
                    print("Not found")
                else:
                    n = input("New name (Enter to keep): ")
                    p = input("New phone (Enter to keep): ")
                    e = input("New email (Enter to keep): ")
                    g = input("New group (Enter to keep): ")
                    updateElement(students, old_name, n, p, e, g)
                    print("Updated")
            case "D" | "d":
                name = input("Enter name to delete: ")
                if deleteElement(students, name):
                    print("Deleted")
                else:
                    print("Not found")
            case "P" | "p":
                printAllList(students)
            case "X" | "x":
                save_students(filename, students)
                print("Saved and exit")
                break
            case _:
                print("Wrong choice")

if __name__ == "__main__":
    main()
