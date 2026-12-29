list1 = [10, 20, 30, 40, 20, 50]
list2 = [20, 30, 60, 70, 30, 40]

common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("First list:", list1)
print("Second list:", list2)
print("Common elements:", common)