list1 = [1, 2, 2, 3, 4, 4]
list2 = [2, 2, 4, 4, 5, 6]

intersection = []
used = []

for num in list1:
    if num in list2 and used.count(num) < list2.count(num):
        intersection.append(num)
        used.append(num)

print("Intersection:", intersection)