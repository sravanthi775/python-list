numbers = [2, 4, 3, 5, 7, 1, 6]
target = int(input("Enter target value: "))

print("Pairs whose sum equals", target, ":")

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], "+", numbers[j], "=", target)