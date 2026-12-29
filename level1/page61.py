numbers = [0, 10, 0, 20, 30, 0, 40, 50]

result = []

zero_count = 0

for num in numbers:
    if num == 0:
        zero_count += 1
    else:
        result.append(num)

for i in range(zero_count):
    result.append(0)

print("Original list:", numbers)
print("Updated list:", result)