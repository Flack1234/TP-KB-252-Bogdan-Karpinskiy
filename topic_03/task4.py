def find_pos(arr, val):
    pos = 0
    for item in arr:
        if val > item:
            pos += 1
        else:
            break
    return pos

items = ["aa", "ee", "kk", "zz"]
print("Список:", items)

new_val = input("Введіть новий елемент: ")
idx = find_pos(items, new_val)
print("Позиція для вставки:", idx)

items.insert(idx, new_val)
print("Оновлений список:", items)
