items = [10, "apple", 20, "banana", 30, 4.5, "hello", 50]

numbers = [item for item in items if isinstance(item, (int, float))]

print("Numeric values:", numbers)