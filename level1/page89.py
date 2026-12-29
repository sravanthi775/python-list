matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

rows = len(matrix)
cols = len(matrix[0])

for j in range(cols):
    largest = matrix[0][j]

    for i in range(rows):
        if matrix[i][j] > largest:
            largest = matrix[i][j]

    print("Largest element in column", j + 1, ":", largest)