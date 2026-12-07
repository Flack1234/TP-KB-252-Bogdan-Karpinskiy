import logging
import os
from operations import Calculator

log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calc.log")
logging.basicConfig(filename=log_path, level=logging.INFO, format="%(asctime)s - %(message)s", encoding="utf-8")

def main():
    calc = Calculator()
    logging.info("Запуск ООП калькулятора")

    while True:
        data = calc.get_data()
        if data is None:
            logging.info("Вихід")
            print("Вихід")
            break

        op, a, b = data
        logging.info(f"Дані: {a} {op} {b}")
        res = calc.calculate(op, a, b)

        if res is not None:
            print("Результат:", res)
            logging.info(f"Результат: {res}")
        else:
            logging.warning("Помилка ділення на 0")

if __name__ == "__main__":
    main()
