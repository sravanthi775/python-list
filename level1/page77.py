numbers = [1, 2, 3, 4, 5]
target = 5

for i in range(len(numbers)):
    current_sum = 0

    for j in range(i, len(numbers)):
        current_sum += numbers[j]

        if current_sum == target:
            print("Sublist:", numbers[i:j + 1])