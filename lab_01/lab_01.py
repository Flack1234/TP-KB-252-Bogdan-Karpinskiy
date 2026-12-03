students = [
    {"name": "Bob", "phone": "0631234567", "email": "bob@gmail.com", "group": "KB-251"},
    {"name": "Emma", "phone": "0631234568", "email": "emma@gmail.com", "group": "KB-252"},
    {"name": "Jon", "phone": "0631234569", "email": "jon@gmail.com", "group": "KB-241"},
    {"name": "Zak", "phone": "0631234570", "email": "zak@gmail.com", "group": "KB-242"}
]

def printAllList():
    for elem in students:
        strForPrint = "Name: " + elem["name"] + ", Phone: " + elem["phone"] + ", Email: " + elem["email"] + ", Group: " + elem["group"]
        print(strForPrint)

def addNewElement():
    name = input("Enter student name: ")
    phone = input("Enter student phone: ")
    email = input("Enter student email: ")
    group = input("Enter student group: ")
    newItem = {"name": name, "phone": phone, "email": email, "group": group}

    insertPosition = 0
    for item in students:
        if name > item["name"]:
            insertPosition += 1
        else:
            break
    students.insert(insertPosition, newItem)
    print("New element has been added")

def deleteElement():
    name = input("Enter name to be deleted: ")
    deletePosition = -1
    for item in students:
        if name == item["name"]:
            deletePosition = students.index(item)
            break
    if deletePosition == -1:
        print("Element was not found")
    else:
        del students[deletePosition]
        print("Element has been deleted")

def updateElement():
    name = input("Enter name to be updated: ")
    pos = -1
    for i, item in enumerate(students):
        if item["name"] == name:
            pos = i
            break

    if pos == -1:
        print("Element was not found")
        return

    old = students[pos]
    print("Current:", old)
    new_name = input("New name (Enter to keep): ") or old["name"]
    new_phone = input("New phone (Enter to keep): ") or old["phone"]
    new_email = input("New email (Enter to keep): ") or old["email"]
    new_group = input("New group (Enter to keep): ") or old["group"]

    del students[pos]
    new_item = {"name": new_name, "phone": new_phone, "email": new_email, "group": new_group}

    insertPosition = 0
    for item in students:
        if new_name > item["name"]:
            insertPosition += 1
        else:
            break
    students.insert(insertPosition, new_item)
    print("Element has been updated")

def main():
    while True:
        chouse = input("Action [ C create, U update, D delete, P print, X exit ]: ")
        match chouse:
            case "C" | "c":
                addNewElement()
                printAllList()
            case "U" | "u":
                updateElement()
                printAllList()
            case "D" | "d":
                deleteElement()
            case "P" | "p":
                printAllList()
            case "X" | "x":
                print("Exit")
                break
            case _:
                print("Wrong choice")

if __name__ == "__main__":
    main()
