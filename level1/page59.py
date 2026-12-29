list1 = [10, 20, 30, 40, 50]
list2 = [20, 40, 60, 80]

result = []

for num in list1:
    if num not in list2:
        result.append(num)

print("First list:", list1)
print("Second list:", list2)
print("Elements present only in first list:", result)