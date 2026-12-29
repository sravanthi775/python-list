numbers = [4, 5, 1, 2, 1, 4, 5, 3]

for num in numbers:
    if numbers.count(num) == 1:
        print("First non-repeating element:", num)
        break
else:
    print("No non-repeating element found")