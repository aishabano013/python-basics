numbnumbers = ()

while True:  
    print("===== TUPLE MENU =====")
    print("1. Add number")
    print("2. Remove number")
    print("3. Show tuple")
    print("4. Sort tuple")
    print("5. Find number")
    print("6. Count numbers")
    print("7. Exit")

    choice = input("Enter your choice: ")
#Tuples cannot be changed after creation,
#but they can be combined or used to create a new tuple with extra elements.
    if choice == "1":
        num = int(input("Enter number to add: "))
        numbers = numbers + (num,)
        print("Added!")

    elif choice == "2":
        num = int(input("Enter number to remove: "))
        temp = list(numbers)#here we changes tuple into a list so that we can remove
        if num in temp:
            temp.remove(num)
            numbers = tuple(temp)
            print("Removed!")
        else:
            print("Number not found!")

    elif choice == "3":
        print("Current tuple:", numbers)

    elif choice == "4":
        temp = list(numbers) 
        temp.sort()
        numbers = tuple(temp)
        print("Sorted tuple:", numbers)

    elif choice == "5":
        num = int(input("Enter number to search: "))
        if num in numbers:
            print("Found at index:", numbers.index(num))
        else:
            print("Not found!")

    elif choice == "6":
        print("Count:", len(numbers))

    elif choice == "7":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
