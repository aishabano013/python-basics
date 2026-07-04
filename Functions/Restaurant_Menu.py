# Restaurant Menu System

menu = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Fries": 80,
    "Coke": 50
}

order = []


def show_menu():
    print("\n------ MENU ------")
    for item, price in menu.items():
        print(f"{item} - ₹{price}")


def order_item():
    item = input("Enter item to order: ").title()

    if item in menu:
        order.append(item)
        print(f"{item} added to your order!")
    else:
        print("Item not available.")


def remove_item():
    item = input("Enter item to remove: ").title()

    if item in order:
        order.remove(item)
        print(f"{item} removed from your order!")
    else:
        print("Item not found in your order.")


def view_bill():
    if len(order) == 0:
        print("Your order is empty.")
        return

    total = 0

    print("\n------ YOUR BILL ------")
    for item in order:
        print(f"{item} - ₹{menu[item]}")
        total += menu[item]

    print("-----------------------")
    print(f"Total Bill: ₹{total}")


while True:
    print("\n===== PYTHON CAFE =====")
    print("1. Show Menu")
    print("2. Order Food")
    print("3. Remove Item")
    print("4. View Bill")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        order_item()

    elif choice == "3":
        remove_item()

    elif choice == "4":
        view_bill()

    elif choice == "5":
        print("Thank you for visiting Python Cafe!")
        break

    else:
        print("Invalid choice. Please try again.")
