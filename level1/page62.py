numbers = [10, -5, 20, -15, 30, -2, 40]

result = []

# Add negative numbers first
for num in numbers:
    if num < 0:
        result.append(num)

# Add positive numbers and zeros next
for num in numbers:
    if num >= 0:
        result.append(num)

print("Original list:", numbers)
print("Updated list:", result)