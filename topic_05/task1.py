import random

choices = ["stone", "scissor", "paper"]

user = input("Ваш вибір (stone, scissor, paper): ").strip().lower()
if user not in choices:
    print("Невірне значення")
else:
    comp = random.choice(choices)
    print("Комп'ютер вибрав:", comp)

    if user == comp:
        print("Нічия")
    elif (user == "stone" and comp == "scissor") or (user == "scissor" and comp == "paper") or (user == "paper" and comp == "stone"):
        print("Ви перемогли!")
    else:
        print("Переміг комп'ютер!")
