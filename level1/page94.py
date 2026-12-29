salaries = []

n = int(input("Enter number of employees: "))

for i in range(n):
    salary = float(input("Enter salary: "))
    salaries.append(salary)

total = sum(salaries)
average = total / n
highest = max(salaries)
lowest = min(salaries)

print("\n--- Employee Salary Report ---")
print("Total Salary:", total)
print("Average Salary:", average)
print("Highest Salary:", highest)
print("Lowest Salary:", lowest)

print("\nEmployees earning above average:")

for salary in salaries:
    if salary > average:
        print(salary)