def get_marks():
    marks = []

    for i in range(5):
        mark = int(input(f"Enter marks for subject {i + 1}: "))
        marks.append(mark)

    return marks


def calculate_total(marks):
    return sum(marks)


def calculate_average(total):
    return total / 5


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


def display_result(total, average, grade):
    print("\n------ RESULT ------")
    print("Total Marks :", total)
    print("Average     :", average)
    print("Grade       :", grade)


marks = get_marks()

total = calculate_total(marks)

average = calculate_average(total)

grade = calculate_grade(average)

display_result(total, average, grade)
