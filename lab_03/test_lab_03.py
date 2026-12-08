from student import Student
from student_list import StudentList
from utils import FileManager

def test_student_fields():
    st = Student("Bogdan", "0675551122", "bogdan@gmail.com", "KB-252")
    assert st.name == "Bogdan"
    assert st.group == "KB-252"
    assert st.to_dict()["Email"] == "bogdan@gmail.com"

def test_add_and_sort():
    sl = StudentList()
    sl.add_student(Student("Zak", "111", "z@gmail.com", "KB-252"))
    sl.add_student(Student("Anna", "222", "a@gmail.com", "KB-251"))
    sl.add_student(Student("Bogdan", "333", "b@gmail.com", "KB-252"))

    assert [s.name for s in sl.students] == ["Anna", "Bogdan", "Zak"]

def test_update_and_delete():
    sl = StudentList()
    sl.add_student(Student("Bob", "111", "b@gmail.com", "KB-251"))
    sl.add_student(Student("Emma", "222", "e@gmail.com", "KB-252"))

    assert sl.update_student("Bob", "Zak", "999", "", "") == True
    assert [s.name for s in sl.students] == ["Emma", "Zak"]
    assert sl.students[1].phone == "999"

    assert sl.delete_student("Emma") == True
    assert len(sl.students) == 1
    assert sl.delete_student("Nobody") == False

def test_file_manager(tmp_path):
    f = tmp_path / "test.csv"
    fm = FileManager()

    sl = StudentList()
    sl.add_student(Student("Bob", "111", "b@gmail.com", "KB-251"))
    sl.add_student(Student("Jon", "222", "j@gmail.com", "KB-252"))
    fm.save(str(f), sl)

    loaded = fm.load(str(f))
    assert len(loaded.students) == 2
    assert loaded.students[0].name == "Bob"
    assert loaded.students[1].email == "j@gmail.com"
