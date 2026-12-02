def add(a, b):
    return a+b

def sub(a, b):
    return a-b

def mul(a, b):
    return a*b

def div(a, b):
    if b == 0:
        return "Ділити на нуль не можна"
    return a/b

a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
op = input("Оберіть операцію (+, -, *, /): ")

match op:
    case "+":
        print(add(a, b))
    case "-":
        print(sub(a, b))
    case "*":
        print(mul(a, b))
    case "/":
        print(div(a, b))
    case _:
        print("Помилка: невідома операція")
