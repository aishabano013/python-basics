import math


def rectangle():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    area = length * width
    perimeter = 2 * (length + width)

    print("\nRectangle")
    print("Area =", area)
    print("Perimeter =", perimeter)


def square():
    side = float(input("Enter side: "))

    area = side ** 2
    perimeter = 4 * side

    print("\nSquare")
    print("Area =", area)
    print("Perimeter =", perimeter)


def circle():
    radius = float(input("Enter radius: "))

    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius

    print("\nCircle")
    print("Area =", round(area, 2))
    print("Circumference =", round(circumference, 2))


def triangle():
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))

    side1 = float(input("Enter first side: "))
    side2 = float(input("Enter second side: "))
    side3 = float(input("Enter third side: "))

    area = 0.5 * base * height
    perimeter = side1 + side2 + side3

    print("\nTriangle")
    print("Area =", area)
    print("Perimeter =", perimeter)


while True:
    print("\n===== Area & Perimeter Calculator =====")
    print("1. Rectangle")
    print("2. Square")
    print("3. Circle")
    print("4. Triangle")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        rectangle()

    elif choice == "2":
        square()

    elif choice == "3":
        circle()

    elif choice == "4":
        triangle()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")
