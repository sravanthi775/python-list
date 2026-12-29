titles = []
authors = []
availability = []

while True:
    print("\n--- Library Book Manager ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        title = input("Enter book title: ")
        author = input("Enter author name: ")

        titles.append(title)
        authors.append(author)
        availability.append("Available")

        print("Book added successfully!")

    elif choice == 2:
        title = input("Enter book title to search: ")

        if title in titles:
            index = titles.index(title)

            print("Book Title:", titles[index])
            print("Author:", authors[index])
            print("Status:", availability[index])
        else:
            print("Book not found!")

    elif choice == 3:
        title = input("Enter book title to issue: ")

        if title in titles:
            index = titles.index(title)

            if availability[index] == "Available":
                availability[index] = "Issued"
                print("Book issued successfully!")
            else:
                print("Book is already issued!")

        else:
            print("Book not found!")

    elif choice == 4:
        title = input("Enter book title to return: ")

        if title in titles:
            index = titles.index(title)

            if availability[index] == "Issued":
                availability[index] = "Available"
                print("Book returned successfully!")
            else:
                print("Book is already available!")

        else:
            print("Book not found!")

    elif choice == 5:
        if len(titles) == 0:
            print("Library is empty.")
        else:
            print("\n--- Library Books ---")

            for i in range(len(titles)):
                print("Title:", titles[i])
                print("Author:", authors[i])
                print("Status:", availability[i])
                print("-------------------")

    elif choice == 6:
        print("Exiting Library Book Manager.")
        break

    else:
        print("Invalid choice! Try again.")