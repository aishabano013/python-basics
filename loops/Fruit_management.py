fruits = []

n = int(input("How many fruits do you want to add? "))

# CREATE
for i in range(n):

    fruit = input(f"Enter Fruit {i+1}: ")
    fruits.append(fruit)

print("\nFruits Added Successfully!")

# MENU
while True:

    print("\n===== FRUIT MANAGEMENT SYSTEM =====")
    print("1. View Fruits")
    print("2. Add Fruit")
    print("3. Update Fruit")
    print("4. Delete Fruit")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # READ
    if choice == 1:

        print("\nFruit List:")

        if len(fruits) == 0:
            print("No fruits available.")

        else:
            for fruit in fruits:          # Iteration by Item
                print(fruit)

    # CREATE
    elif choice == 2:

        fruit = input("Enter Fruit Name: ")
        fruits.append(fruit)

        print("Fruit Added Successfully!")

    # UPDATE
    elif choice == 3:

        old = input("Enter Fruit Name to Update: ")

        if old in fruits:

            new = input("Enter New Fruit Name: ")

            index = fruits.index(old)
            fruits[index] = new

            print("Fruit Updated Successfully!")

        else:
            print("Fruit Not Found!")

    # DELETE
    elif choice == 4:

        fruit = input("Enter Fruit Name to Delete: ")

        if fruit in fruits:

            fruits.remove(fruit)

            print("Fruit Deleted Successfully!")

        else:
            print("Fruit Not Found!")

    # EXIT
    elif choice == 5:

        print("Thank You!")
        break

    else:

        print("Invalid Choice!")
