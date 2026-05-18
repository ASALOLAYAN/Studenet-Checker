import os
from datetime import datetime


def build_report(student_id, student_name, score, status, advice):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = f"""
Student Performance Report
--------------------------
Student Name: {student_name}
Student ID: {student_id}
Score: {score}
Status: {status}
Advice: {advice}
Date: {timestamp}
"""

    return report


def save_report(student_name, report):

    folder = "reports"

    os.makedirs(folder, exist_ok=True)

    filename = f"{student_name.lower().replace(' ', '_')}_report.txt"

    filepath = os.path.join(folder, filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)

    return filepath