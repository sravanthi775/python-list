numbers = [1, 2, 3, 4, 2, 5]

seen = set()

for num in numbers:
    if num in seen:
        print("Duplicate number:", num)
    else:
        seen.add(num)