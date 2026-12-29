numbers = [1, 2, 3, 5, 6]

n = 6

total_sum = n * (n + 1) // 2
list_sum = sum(numbers)

missing_number = total_sum - list_sum

print("Missing number:", missing_number)