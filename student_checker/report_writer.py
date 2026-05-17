import os
from datetime import datetime


def build_report(student_id ,student_name, score, status ):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report = f"""Student Performance Report
--------------------------
Student Name: {student_name}
student_ID : {student_id}
Score: {score}
Status: {status}
Date: {timestamp}
"""
    return report

def save_report(student_name, report):
    folder = "reports" #to save the report in the folder 
    filename = f"{student_name.lower().replace(' ', '_')}_report.txt"
    filepath = os.path.join(folder, filename) # to locate the file name 

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)

    return filepath 