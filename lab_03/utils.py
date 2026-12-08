import csv
import os
from student import Student
from student_list import StudentList

class FileManager:
    def load(self, filename):
        st_list = StudentList()
        if not os.path.exists(filename):
            return st_list
        with open(filename, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                st = Student(row["Name"], row["Phone"], row["Email"], row["Group"])
                st_list.add_student(st)
        return st_list

    def save(self, filename, st_list):
        fields = ["Name", "Phone", "Email", "Group"]
        with open(filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for st in st_list.students:
                writer.writerow(st.to_dict())
