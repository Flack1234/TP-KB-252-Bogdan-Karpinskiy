import logging
import os
import functions
import operations

log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calc.log")
logging.basicConfig(filename=log_path, level=logging.INFO, format="%(asctime)s - %(message)s", encoding="utf-8")

logging.info("Старт калькулятора")

while True:
    data = operations.get_data()
    if data is None:
        logging.info("Завершення роботи")
        print("Вихід")
        break

    op, a, b = data
    logging.info(f"Введені дані: a={a}, b={b}, операція='{op}'")
    res = operations.run_op(op, a, b)

    if res is not None:
        print("Результат:", res)
        logging.info(f"Результат: {res}")
    else:
        logging.warning("Помилка обчислення (ділення на 0)")
