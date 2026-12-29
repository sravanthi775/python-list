products = []
quantities = []
prices = []

while True:
    print("\n--- Shopping Cart ---")
    print("1. Add Product")
    print("2. Display Cart")
    print("3. Generate Final Bill")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        products.append(name)
        quantities.append(quantity)
        prices.append(price)

        print("Product added successfully!")

    elif choice == 2:
        if len(products) == 0:
            print("Cart is empty")
        else:
            print("\n--- Cart Details ---")

            for i in range(len(products)):
                print(products[i], "- Quantity:", quantities[i],
                      "- Price:", prices[i])

    elif choice == 3:
        if len(products) == 0:
            print("Cart is empty")
        else:
            subtotal = 0

            for i in range(len(products)):
                subtotal += quantities[i] * prices[i]

            if subtotal >= 1000:
                discount = subtotal * 0.10
            else:
                discount = 0

            final_bill = subtotal - discount

            print("\n--- Final Bill ---")
            print("Subtotal:", subtotal)
            print("Discount:", discount)
            print("Final Bill:", final_bill)

    elif choice == 4:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice! Try again.")