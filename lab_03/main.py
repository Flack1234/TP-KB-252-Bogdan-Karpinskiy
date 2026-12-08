from sys import argv
from student import Student
from utils import FileManager

def main():
    if len(argv) < 2:
        print("Запуск: python main.py lab3.csv")
        return

    filename = argv[1]
    fm = FileManager()
    st_list = fm.load(filename)
    print(f"Завантажено записів: {len(st_list.students)}")

    while True:
        chouse = input("Action [ C create, U update, D delete, P print, X exit ]: ")
        match chouse:
            case "C" | "c":
                n = input("Name: ")
                p = input("Phone: ")
                e = input("Email: ")
                g = input("Group: ")
                st_list.add_student(Student(n, p, e, g))
                print("Added")
            case "U" | "u":
                old_name = input("Enter name to update: ")
                if st_list.find_index(old_name) == -1:
                    print("Not found")
                else:
                    n = input("New name (Enter to keep): ")
                    p = input("New phone (Enter to keep): ")
                    e = input("New email (Enter to keep): ")
                    g = input("New group (Enter to keep): ")
                    st_list.update_student(old_name, n, p, e, g)
                    print("Updated")
            case "D" | "d":
                name = input("Enter name to delete: ")
                if st_list.delete_student(name):
                    print("Deleted")
                else:
                    print("Not found")
            case "P" | "p":
                st_list.print_all()
            case "X" | "x":
                fm.save(filename, st_list)
                print("Saved and exit")
                break
            case _:
                print("Wrong choice")

if __name__ == "__main__":
    main()
