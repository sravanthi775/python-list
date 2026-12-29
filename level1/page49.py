numbers = [10, 25, 30, 45, 50, 15]

n = int(input("Enter a number: "))

count = 0

for num in numbers:
    if num > n:
        count += 1

print("Count of values greater than", n, "is:", count)