def disc(a, b, c):
    return b**2 - 4*a*c

def roots(a, b, c):
    d = disc(a, b, c)
    if a == 0:
        print("Це не квадратне рівняння")
        return

    if d > 0:
        x1 = (-b + d**0.5) / (2*a)
        x2 = (-b - d**0.5) / (2*a)
        print("x1 =", x1)
        print("x2 =", x2)
    elif d == 0:
        x = -b / (2*a)
        print("x =", x)
    else:
        print("Дійсних коренів немає")

a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))

roots(a, b, c)
