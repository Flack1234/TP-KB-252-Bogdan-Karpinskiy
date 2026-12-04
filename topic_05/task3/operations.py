import functions

def get_num(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Введіть коректне число")

def get_data():
    while True:
        op = input("Операція (+, -, *, /) або exit: ")
        if op == "exit":
            return None
        if op in ["+", "-", "*", "/"]:
            a = get_num("Перше число: ")
            b = get_num("Друге число: ")
            return op, a, b
        print("Невідома операція")

def calc_op(op, a, b):
    if op == "+":
        return functions.add(a, b)
    elif op == "-":
        return functions.sub(a, b)
    elif op == "*":
        return functions.mul(a, b)
    elif op == "/":
        return functions.div(a, b)
