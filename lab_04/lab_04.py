import re

PRIORITY = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "u-": 3,
    "^": 4
}

def to_rpn(expr):
    expr = expr.replace(",", ".")
    tokens = re.findall(r"\d+(?:\.\d+)?|[()+\-*/^]", expr)
    if "".join(tokens) != expr.replace(" ", ""):
        raise ValueError("Невідомий символ у виразі")

    output = []
    stack = []
    prev = None

    for tok in tokens:
        if re.fullmatch(r"\d+(?:\.\d+)?", tok):
            output.append(tok)
        elif tok == "(":
            stack.append(tok)
        elif tok == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Неузгоджені дужки")
            stack.pop()
        else:
            if tok == "-" and (prev is None or prev in "+-*/^("):
                tok = "u-"
                stack.append(tok)
                prev = tok
                continue

            while stack and stack[-1] != "(":
                top = stack[-1]
                if PRIORITY[top] > PRIORITY[tok] or (PRIORITY[top] == PRIORITY[tok] and tok != "^"):
                    output.append(stack.pop())
                else:
                    break
            stack.append(tok)
        prev = tok

    while stack:
        if stack[-1] == "(":
            raise ValueError("Неузгоджені дужки")
        output.append(stack.pop())

    return output

def eval_rpn(rpn):
    stack = []
    for tok in rpn:
        if re.fullmatch(r"\d+(?:\.\d+)?", tok):
            stack.append(float(tok))
        elif tok == "u-":
            if not stack:
                raise ValueError("Помилковий вираз")
            stack.append(-stack.pop())
        else:
            if len(stack) < 2:
                raise ValueError("Помилковий вираз")
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            elif tok == "/":
                if b == 0:
                    raise ZeroDivisionError("Ділення на нуль")
                stack.append(a / b)
            elif tok == "^":
                stack.append(a ** b)

    if len(stack) != 1:
        raise ValueError("Помилковий вираз")
    return stack[0]

def main():
    expr = input("Введіть математичний вираз: ")
    try:
        rpn = to_rpn(expr)
        res = eval_rpn(rpn)
        print("ЗПЗ:", " ".join(rpn))
        print("Результат:", int(res) if res.is_integer() else res)
    except Exception as e:
        print("Помилка:", e)

if __name__ == "__main__":
    main()
