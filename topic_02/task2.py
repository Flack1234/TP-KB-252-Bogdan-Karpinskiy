def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Ділення на 0 неможливе"
    return a / b


a = float(input("Перше число: "))
b = float(input("Друге число: "))
op = input("Операція (+, -, *, /): ")

if op == "+":
    print("Результат:", add(a, b))
elif op == "-":
    print("Результат:", sub(a, b))
elif op == "*":
    print("Результат:", mul(a, b))
elif op == "/":
    print("Результат:", div(a, b))
else:
    print("Невідома операція")
