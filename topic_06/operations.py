import functions

def get_num(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Потрібно ввести число")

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

def run_op(op, a, b):
    match op:
        case "+":
            return functions.add(a, b)
        case "-":
            return functions.sub(a, b)
        case "*":
            return functions.mul(a, b)
        case "/":
            return functions.div(a, b)
