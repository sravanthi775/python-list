numbers = [10, 25, 45, 80, 45, 30, 80]

unique_numbers = list(set(numbers))
unique_numbers.sort(reverse=True)

if len(unique_numbers) >= 2:
    print("Second largest value:", unique_numbers[1])
else:
    print("Second largest value does not exist")