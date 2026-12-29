numbers = [25, 10, 45, 5, 80, 30]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest value:", largest)