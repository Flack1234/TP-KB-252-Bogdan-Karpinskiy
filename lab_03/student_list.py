from student import Student

class StudentList:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        pos = 0
        for item in self.students:
            if student.name > item.name:
                pos += 1
            else:
                break
        self.students.insert(pos, student)

    def delete_student(self, name):
        for i, item in enumerate(self.students):
            if item.name == name:
                del self.students[i]
                return True
        return False

    def find_index(self, name):
        for i, item in enumerate(self.students):
            if item.name == name:
                return i
        return -1

    def update_student(self, old_name, new_name, new_phone, new_email, new_group):
        pos = self.find_index(old_name)
        if pos == -1:
            return False

        old = self.students[pos]
        del self.students[pos]
        updated = Student(
            new_name or old.name,
            new_phone or old.phone,
            new_email or old.email,
            new_group or old.group
        )
        self.add_student(updated)
        return True

    def print_all(self):
        if not self.students:
            print("Список порожній")
            return
        for st in self.students:
            print(st)
