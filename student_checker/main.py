from grading import is_valid_score, classify_score, get_advice
from report_writer import build_report, save_report

from insight import (
    calculate_average,
    get_highest_student,
    get_lowest_student,
    calculate_pass_rate,
    get_class_insight
)

students = []

while True:

    try:
        student_name = input("Enter student name OR EXIT to stop: ").strip()

        if student_name == "":
            print("Student name cannot be empty.")
            continue

        if student_name.upper() == "EXIT":
            break

        student_id = input("Enter student ID: ").strip()

        score = float(input("Enter student score from 0 to 100: "))

        if not is_valid_score(score):
            print("Score must be between 0 and 100.")
            continue

        status = classify_score(score)

        advice = get_advice(score)

        student_data = {
            "id": student_id,
            "name": student_name,
            "score": score
        }

        students.append(student_data)

        report = build_report(
            student_id,
            student_name,
            score,
            status,
            advice
        )

        filename = save_report(student_name, report)

        print("\nStudent Report")
        print("----------------------")
        print(report)

        print(f"Report saved to: {filename}")

    except ValueError:
        print("Invalid input. Score must be a number.")


if len(students) > 0:

    average = calculate_average(students)

    highest = get_highest_student(students)

    lowest = get_lowest_student(students)

    pass_rate = calculate_pass_rate(students)

    insight_message = get_class_insight(average, pass_rate)

    print("\nClass Summary")
    print("==========================")

    print(f"Total students: {len(students)}")

    print(f"Class average: {average:.2f}")

    print(
        f"Highest student: "
        f"{highest['name']} - {highest['score']}"
    )

    print(
        f"Lowest student: "
        f"{lowest['name']} - {lowest['score']}"
    )

    print(f"Pass rate: {pass_rate:.2f}%")

    print(f"Class Insight: {insight_message}")

else:
    print("No students entered.")