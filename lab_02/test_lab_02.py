import lab_02

def test_add_sorted():
    data = []
    lab_02.addNewElement(data, "Zak", "0630001122", "zak@gmail.com", "KB-252")
    lab_02.addNewElement(data, "Anna", "0671112233", "anna@gmail.com", "KB-251")
    lab_02.addNewElement(data, "Bogdan", "0502223344", "bogdan@gmail.com", "KB-252")

    assert len(data) == 3
    assert [x["name"] for x in data] == ["Anna", "Bogdan", "Zak"]

def test_delete():
    data = []
    lab_02.addNewElement(data, "Bob", "111", "bob@gmail.com", "KB-251")
    assert lab_02.deleteElement(data, "Bob") == True
    assert len(data) == 0
    assert lab_02.deleteElement(data, "Unknown") == False

def test_update_keeps_order():
    data = []
    lab_02.addNewElement(data, "Bob", "111", "bob@gmail.com", "KB-251")
    lab_02.addNewElement(data, "Emma", "222", "emma@gmail.com", "KB-252")

    res = lab_02.updateElement(data, "Bob", "Zak", "999", "", "KB-252")
    assert res == True
    assert [x["name"] for x in data] == ["Emma", "Zak"]
    assert data[1]["phone"] == "999"
    assert data[1]["email"] == "bob@gmail.com"

def test_save_and_load(tmp_path):
    csv_file = tmp_path / "students.csv"
    data = [
        {"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-251"},
        {"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-252"}
    ]
    lab_02.save_students(str(csv_file), data)
    loaded = lab_02.load_students(str(csv_file))

    assert len(loaded) == 2
    assert loaded[0]["name"] == "Bob"
    assert loaded[1]["group"] == "KB-252"
