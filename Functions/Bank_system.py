balance = 5000


def show_balance():
    print("\nCurrent Balance:", balance)


def deposit():
    global balance

    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Deposit Successful")
    else:
        print("Invalid Amount")


def withdraw():
    global balance

    amount = float(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful")
    else:
        print("Insufficient Balance")


while True:

    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        show_balance()

    elif choice == 2:
        deposit()

    elif choice == 3:
        withdraw()

    elif choice == 4:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
