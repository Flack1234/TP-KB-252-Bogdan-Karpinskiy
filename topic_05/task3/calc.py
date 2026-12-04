import functions
import operations

while True:
    data = operations.get_data()
    if data is None:
        print("Вихід")
        break

    op, a, b = data
    res = operations.calc_op(op, a, b)
    if res is not None:
        print("Результат:", res)
