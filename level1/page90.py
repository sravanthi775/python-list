table = []

for i in range(1, 6):
    row = []

    for j in range(1, 6):
        row.append(i * j)

    table.append(row)

print("Multiplication Table:")

for row in table:
    print(row)