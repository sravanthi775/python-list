numbers = [10, -5, 0, 20, -15, 0, 8, -2]

positive = []
negative = []
zeros = []

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)
    else:
        zeros.append(num)

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero values:", zeros)