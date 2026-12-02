nums = [5, 2, 9]
print("Початковий список:", nums)

nums.append(7)
print("Після append(7):", nums)

nums.extend([1, 4])
print("Після extend([1, 4]):", nums)

nums.insert(1, 10)
print("Після insert(1, 10):", nums)

nums.remove(2)
print("Після remove(2):", nums)

nums_copy = nums.copy()
print("Копія списку:", nums_copy)

nums.sort()
print("Після sort():", nums)

nums.reverse()
print("Після reverse():", nums)

nums.clear()
print("Після clear():", nums)
print("Копія залишилась:", nums_copy)
