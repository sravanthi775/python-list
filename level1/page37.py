fruits = ["Apple", "Banana", "Mango", "Orange"]

item = input("Enter a fruit name: ")

if item not in fruits:
    print("Item does not exist in the list")
else:
    print("Item exists in the list")