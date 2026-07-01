numbers = []

while True:   #so that program runs in a loop
    print("===== LIST MENU =====")
    print("1. Add number")
    print("2. Remove number")
    print("3. Show list")
    print("4. Sort list")
    print("5. Find number")
    print("6. Sum of list")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        num = int(input("Enter number to add: "))
        numbers.append(num)
        print("Added!")

    elif choice == "2":
        num = int(input("Enter number to remove: "))
        if num in numbers:
            numbers.remove(num)
            print("Removed!")
        else:
            print("Number not found!")

    elif choice == "3":
        print("Current list:", numbers)

    elif choice == "4":
        numbers.sort()
        print("List sorted:", numbers)

    elif choice == "5":
        num = int(input("Enter number to search: "))
        if num in numbers:
            print("Found at index:", numbers.index(num))
        else:
            print("Not found!")

    elif choice == "6":
        print("Sum of list:", sum(numbers))

    elif choice == "7":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
