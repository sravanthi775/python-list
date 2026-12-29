products = []
quantities = []

while True:
    print("\n--- Inventory Tracker ---")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Purchase Stock")
    print("4. Sell Product")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter product name: ")
        quantity = int(input("Enter stock quantity: "))

        products.append(name)
        quantities.append(quantity)

        print("Product added successfully!")

    elif choice == 2:
        if len(products) == 0:
            print("Inventory is empty.")
        else:
            print("\nProduct Name - Quantity")
            for i in range(len(products)):
                print(products[i], "-", quantities[i])

    elif choice == 3:
        name = input("Enter product name: ")

        if name in products:
            index = products.index(name)
            quantity = int(input("Enter purchase quantity: "))

            quantities[index] += quantity
            print("Stock updated successfully!")
        else:
            print("Product not found!")

    elif choice == 4:
        name = input("Enter product name: ")

        if name in products:
            index = products.index(name)
            quantity = int(input("Enter sales quantity: "))

            if quantity <= quantities[index]:
                quantities[index] -= quantity
                print("Sale successful!")
            else:
                print("Insufficient stock!")

        else:
            print("Product not found!")

    elif choice == 5:
        print("Exiting Inventory Tracker.")
        break

    else:
        print("Invalid choice! Try again.")