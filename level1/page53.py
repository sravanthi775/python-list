numbers = [10, 25, 45, 5, 25, 30, 5]

unique_numbers = list(set(numbers))
unique_numbers.sort()

if len(unique_numbers) >= 2:
    print("Second smallest value:", unique_numbers[1])
else:
    print("Second smallest value does not exist")