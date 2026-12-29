names = []
marks = []

while True:
    print("\n--- Student Marks Manager ---")
    print("1. Add Student")
    print("2. Display Records")
    print("3. Calculate Class Average")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        mark = float(input("Enter student marks: "))

        names.append(name)
        marks.append(mark)

        print("Student added successfully!")

    elif choice == 2:
        if len(names) == 0:
            print("No student records found.")
        else:
            print("\nStudent Records:")

            for i in range(len(names)):
                print(names[i], ":", marks[i])

    elif choice == 3:
        if len(marks) == 0:
            print("No marks available.")
        else:
            average = sum(marks) / len(marks)
            print("Class Average:", average)

    elif choice == 4:
        print("Exiting Student Marks Manager.")
        break

    else:
        print("Invalid choice! Try again.")