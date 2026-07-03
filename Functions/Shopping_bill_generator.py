def calculate_total(prices):
    return sum(prices)


def calculate_discount(total):

    if total >= 5000:
        return total * 0.20

    elif total >= 3000:
        return total * 0.10

    return 0


def print_bill(prices, total, discount, final_amount):

    print("\n------ SHOPPING BILL ------")

    for i, price in enumerate(prices, start=1):
        print(f"Item {i}: ₹{price}")

    print("\nTotal:", total)
    print("Discount:", discount)
    print("Amount to Pay:", final_amount)


prices = []

n = int(input("Enter Number of Items: "))

for i in range(n):

    price = float(input(f"Enter Price of Item {i + 1}: "))

    prices.append(price)

total = calculate_total(prices)

discount = calculate_discount(total)

final_amount = total - discount

print_bill(prices, total, discount, final_amount)
