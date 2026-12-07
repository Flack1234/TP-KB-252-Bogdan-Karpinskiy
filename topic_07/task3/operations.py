from functions import CalcFunctions

class Calculator:
    def __init__(self):
        self.funcs = CalcFunctions()

    def get_num(self, msg):
        while True:
            try:
                return float(input(msg))
            except ValueError:
                print("Введіть число!")

    def get_data(self):
        while True:
            op = input("Операція (+, -, *, /) або exit: ")
            if op == "exit":
                return None
            if op in ["+", "-", "*", "/"]:
                a = self.get_num("Перше число: ")
                b = self.get_num("Друге число: ")
                return op, a, b
            print("Невідома операція")

    def calculate(self, op, a, b):
        match op:
            case "+":
                return self.funcs.add(a, b)
            case "-":
                return self.funcs.sub(a, b)
            case "*":
                return self.funcs.mul(a, b)
            case "/":
                return self.funcs.div(a, b)
