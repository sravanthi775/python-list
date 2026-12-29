expenses = []
categories = []
amounts = []

n = int(input("Enter number of expenses: "))

for i in range(n):
    print("\nExpense", i + 1)

    description = input("Enter expense description: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expenses.append(description)
    categories.append(category)
    amounts.append(amount)

# Calculate total spending
total = sum(amounts)

print("\n--- Expense Report ---")

for i in range(n):
    print(expenses[i], "-", categories[i], "-", amounts[i])

print("\nTotal Spending:", total)

# Calculate category-wise totals
category_totals = {}

for i in range(n):
    category = categories[i]
    amount = amounts[i]

    if category in category_totals:
        category_totals[category] += amount
    else:
        category_totals[category] = amount

print("\n--- Category-wise Expenses ---")

for category, amount in category_totals.items():
    print(category, ":", amount)