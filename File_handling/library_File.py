while True:

    print("\n----- LIBRARY MANAGEMENT SYSTEM -----")
    print("1. Add Book")
    print("2. View Books")
    print("3. Exit")

    ch = int(input("Enter your choice: "))

    # Add Book
    if ch == 1:

        book = input("Book Name: ")
        author = input("Author Name: ")
        bookid = input("Book ID: ")
        status = input("Status (Available/Issued): ")

        file = open("library.txt", "a")

        file.write(f"{book},{author},{bookid},{status}\n")

        file.close()

        print("Book added successfully!")

    # View Books
    elif ch == 2:

        file = open("library.txt", "r")

        print("\n----- Library Books -----")

        for line in file:

            data = line.strip().split(",")

            print("Book Name :", data[0])
            print("Author    :", data[1])
            print("Book ID   :", data[2])
            print("Status    :", data[3])
            print("--------------------------")

        file.close()

    # Exit
    elif ch == 3:
        break

    else:
        print("Invalid Choice!")
