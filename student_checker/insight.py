def calculate_average(students):

    total = sum(student["score"] for student in students)

    return total / len(students)


def get_highest_student(students):

    return max(students, key=lambda student: student["score"])


def get_lowest_student(students):

    return min(students, key=lambda student: student["score"])


def calculate_pass_rate(students, pass_mark=50):

    passed_students = [
        student for student in students
        if student["score"] >= pass_mark
    ]

    return (len(passed_students) / len(students)) * 100


def get_class_insight(average, pass_rate):

    if average >= 85 and pass_rate >= 80:
        return "Excellent class performance."

    elif average >= 70:
        return "Most students are doing okay, but some need more practice."

    else:
        return "Class needs additional support and review."