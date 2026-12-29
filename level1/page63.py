numbers = [10, 20, 30, 40, 50]

k = int(input("Enter K positions: "))

k = k % len(numbers)

rotated_list = numbers[k:] + numbers[:k]

print("Original list:", numbers)
print("Left rotated list:", rotated_list)