def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "На нуль ділити не можна"
    return a / b

while True:
    op = input("Операція (+, -, *, /) або exit для виходу: ")
    if op == "exit" or op == "q":
        print("Вихід з програми")
        break

    if op not in ["+", "-", "*", "/"]:
        print("Невірна операція")
        continue

    a = float(input("Перше число: "))
    b = float(input("Друге число: "))

    match op:
        case "+":
            print("Результат:", add(a, b))
        case "-":
            print("Результат:", sub(a, b))
        case "*":
            print("Результат:", mul(a, b))
        case "/":
            print("Результат:", div(a, b))
