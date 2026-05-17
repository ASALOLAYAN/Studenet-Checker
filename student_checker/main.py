from grading import is_valid_score, classify_score
from report_writer import build_report, save_report

while True:
    try:
        student_name = input("Enter student name , OR Exit to stop: ").strip()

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

        report = build_report(student_id, student_name, score, status)

        filename = save_report(student_name, report)

        print(report)
        print(f"Report saved to: {filename}")

    except ValueError:
        print("Invalid input. Score must be a number.")