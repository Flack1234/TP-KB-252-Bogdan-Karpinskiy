def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Помилка: ділення на нуль")
        return None


def get_num(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Помилка: потрібно ввести число")


def get_data():
    while True:
        op = input("Операція (+, -, *, /) або exit: ")
        if op == "exit":
            return None
        if op in ["+", "-", "*", "/"]:
            a = get_num("Введіть перше число: ")
            b = get_num("Введіть друге число: ")
            return op, a, b
        print("Невідома операція")


while True:
    data = get_data()
    if data is None:
        print("Завершення роботи")
        break

    op, a, b = data
    if op == "+":
        res = add(a, b)
    elif op == "-":
        res = sub(a, b)
    elif op == "*":
        res = mul(a, b)
    elif op == "/":
        res = div(a, b)

    if res is not None:
        print("Результат:", res)
