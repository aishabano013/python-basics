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
    account_holder = input("Enter Account Holder Name: ")   # Local variable
    account_number = input("Enter Account Number: ")         # Local variable

    print("\n------ Account Details ------")
    print("Bank Name      :", bank_name)
    print("Account Holder :", account_holder)
    print("Account Number :", account_number)
    print("Balance        :", balance)


# Main Program

account_details()

deposit_amount = int(input("\nEnter amount to deposit: "))
deposit(deposit_amount)

withdraw_amount1 = int(input("\nEnter amount to withdraw: "))
withdraw(withdraw_amount1)

withdraw_amount2 = int(input("\nEnter another amount to withdraw: "))
withdraw(withdraw_amount2)

print("\nFinal Balance :", balance)
