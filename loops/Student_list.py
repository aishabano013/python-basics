students = []

n = int(input("How many students do you want to enter? "))

for i in range(n):

    name = input("Enter Student Name: ")

    students.append(name)

print("\nStudent List:")

for student in students:
    print(student)
