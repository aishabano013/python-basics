def student_report(name, marks=0, grade="Not Assigned", attendance=100):

    print("\n----- Student Report -----")
    print("Name       :", name)
    print("Marks      :", marks)
    print("Grade      :", grade)
    print("Attendance :", attendance, "%")

    if marks >= 90:
        print("Result     : Excellent")
    elif marks >= 75:
        print("Result     : Very Good")
    elif marks >= 50:
        print("Result     : Pass")
    else:
        print("Result     : Fail")


# Taking input from the user
name = input("Enter student name: ")
marks = int(input("Enter marks: "))

grade = input("Enter grade (Press Enter for default): ")
if grade == "":
    grade = "Not Assigned"

attendance = input("Enter attendance (Press Enter for default 100): ")
if attendance == "":
    attendance = 100
else:
    attendance = int(attendance)

# Function call
student_report(name, marks, grade, attendance)
