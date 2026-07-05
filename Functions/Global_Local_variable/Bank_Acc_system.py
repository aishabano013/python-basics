# Global variables
balance = 10000
bank_name = "ABC Bank"


def deposit(amount):
    global balance

    balance = balance + amount
    print("\nAmount Deposited :", amount)
    print("Current Balance  :", balance)


def withdraw(amount):
    global balance

    if amount <= balance:
        balance = balance - amount
        print("\nAmount Withdrawn :", amount)
        print("Current Balance  :", balance)
    else:
        print("\nInsufficient Balance")


def account_details():
    account_holder = "Rahul Sharma"      # Local variable
    account_number = 123456789           # Local variable

    print("\n------ Account Details ------")
    print("Bank Name      :", bank_name)
    print("Account Holder :", account_holder)
    print("Account Number :", account_number)
    print("Balance        :", balance)


# Main Program

account_details()

deposit(2000)

withdraw(3500)

withdraw(12000)

print("\nFinal Balance :", balance)
