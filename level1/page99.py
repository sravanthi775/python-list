names = []
phone_numbers = []

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Display Contacts")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")

        names.append(name)
        phone_numbers.append(phone)

        print("Contact added successfully!")

    elif choice == 2:
        name = input("Enter name to search: ")

        if name in names:
            index = names.index(name)
            print("Name:", names[index])
            print("Phone Number:", phone_numbers[index])
        else:
            print("Contact not found!")

    elif choice == 3:
        name = input("Enter name to update: ")

        if name in names:
            index = names.index(name)
            new_phone = input("Enter new phone number: ")

            phone_numbers[index] = new_phone

            print("Contact updated successfully!")
        else:
            print("Contact not found!")

    elif choice == 4:
        name = input("Enter name to delete: ")

        if name in names:
            index = names.index(name)

            names.pop(index)
            phone_numbers.pop(index)

            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    elif choice == 5:
        if len(names) == 0:
            print("Contact book is empty.")
        else:
            print("\n--- All Contacts ---")

            for i in range(len(names)):
                print(names[i], "-", phone_numbers[i])

    elif choice == 6:
        print("Exiting Contact Book.")
        break

    else:
        print("Invalid choice! Try again.")