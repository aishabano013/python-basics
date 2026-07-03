books = [
    "Python",
    "Java",
    "C++",
    "Data Structures",
    "Machine Learning"
]


def show_books():

    print("\nAvailable Books:")

    for book in books:
        print(book)


def add_book():

    book = input("Enter Book Name: ")

    books.append(book)

    print("Book Added Successfully")


def remove_book():

    book = input("Enter Book Name: ")

    if book in books:
        books.remove(book)
        print("Book Removed")
    else:
        print("Book Not Found")


while True:

    print("\n1. Show Books")
    print("2. Add Book")
    print("3. Remove Book")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        show_books()

    elif choice == 2:
        add_book()

    elif choice == 3:
        remove_book()

    elif choice == 4:
        break

    else:
        print("Invalid Choice")
