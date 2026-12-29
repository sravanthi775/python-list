students = []
totals = []
averages = []
grades = []

n = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))

for i in range(n):
    name = input("\nEnter student name: ")
    students.append(name)

    total = 0

    for j in range(subjects):
        mark = int(input("Enter subject mark: "))
        total += mark

    average = total / subjects

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    totals.append(total)
    averages.append(average)
    grades.append(grade)

# Calculate class rank
ranks = []

for i in range(n):
    rank = 1

    for j in range(n):
        if totals[j] > totals[i]:
            rank += 1

    ranks.append(rank)

# Display results
print("\n--- Exam Result Report ---")

for i in range(n):
    print("\nStudent Name:", students[i])
    print("Total Marks:", totals[i])
    print("Average:", averages[i])
    print("Grade:", grades[i])
    print("Class Rank:", ranks[i])