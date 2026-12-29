students = []
attendance = []

n = int(input("Enter number of students: "))
days = int(input("Enter number of working days: "))

for i in range(n):
    name = input("\nEnter student name: ")
    students.append(name)

    present_count = 0

    for j in range(days):
        status = input("Enter attendance (P/A): ").upper()

        if status == "P":
            present_count += 1

    percentage = (present_count / days) * 100
    attendance.append(percentage)

print("\n--- Attendance Report ---")

for i in range(n):
    print("Student:", students[i])
    print("Attendance:", attendance[i], "%")