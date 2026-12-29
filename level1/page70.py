numbers = [4, 5, 1, 2, 1, 4, 5, 3]

seen = set()

for num in numbers:
    if num in seen:
        print("First repeating element:", num)
        break
    else:
        seen.add(num)
else:
    print("No repeating element found")