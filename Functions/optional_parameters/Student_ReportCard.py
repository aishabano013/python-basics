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


# Different function calls

student_report("Rahul", 95, "A+", 98)

student_report("Priya", 80)

student_report("Aman", 45, "C")

student_report("Neha")
