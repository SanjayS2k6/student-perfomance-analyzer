import csv
import pandas as pd
from calculations import calculate_perfomance, check_result, calculate_grade
def generate_student_report(student):
    performance = calculate_perfomance(student)
    result = check_result(student)
    grade = calculate_grade(performance["percentage"])
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    report = {
        "Name": student["name"],
        "Roll Number": student["roll_number"],
        "Tamil": student["marks"][0],
        "English": student["marks"][1],
        "Maths": student["marks"][2],
        "Science": student["marks"][3],
        "Social": student["marks"][4],
        "Total Marks": performance["total"],
        "Average": performance["average"],
        "Percentage": performance["percentage"],
        "Highest Mark": performance["highest_mark"],
        "Lowest Mark": performance["lowest_mark"],
        "Result": result,
        "Grade": grade
    }
    print("\nStudent Performance Report")
    for key, value in report.items():
        print(key, ":", value)
    file_path = "output/student_report.csv"
    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=report.keys())
        writer.writeheader()
        writer.writerow(report)
    print("Student report generated successfully")
def generate_report_by_roll_number():
    file_path = "data/students.csv"
    while True:
        roll_number = input("Enter roll number to generate report: " ).strip()
        if roll_number:
            break
        else:
            print("Roll number cannot be empty. Try again.")
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
        found = False
        for row in rows[1:]:
            if len(row) >= 7 and row[1] == roll_number:
                student = {
                    "name": row[0],
                    "roll_number": row[1],
                    "marks": [int(mark) for mark in row[2:7]]
                }
                generate_student_report(student)
                found = True
                break
        if not found:
            print("Student not found")
    except FileNotFoundError:
        print("Student file not found")
def generate_class_summary():
    file_path = "data/students.csv"
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
        if len(rows) <= 1:
            print("No student records found")
            return
        students = rows[1:]
        total_students = len(students)
        total_percentage = 0
        pass_count = 0
        fail_count = 0
        highest_percentage = -1
        highest_student = ""
        for row in students:
            marks = [int(mark) for mark in row[2:7]]
            total = sum(marks)
            percentage = (total / 500) * 100
            total_percentage += percentage
            result = check_result({"marks": marks})
            if result.lower() == "pass":
                pass_count += 1
            else:
                fail_count += 1
            if percentage > highest_percentage:
                highest_percentage = percentage
                highest_student = row[0]
        class_average = total_percentage / total_students
        print("\nClass Summary Report")
        print("Total Students:", total_students)
        print("Class Average:", round(class_average, 2), "%")
        print("Pass Students:", pass_count)
        print("Fail Students:", fail_count)
        print("Top Performer:", highest_student)
        print(
            "Top Performer Percentage:",
            round(highest_percentage, 2),
            "%"
        )
    except FileNotFoundError:
        print("Student file not found")

def generate_subject_summary():
    file_path = "data/students.csv"
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    try:
        df = pd.read_csv(file_path)
        if df.empty:
            print("No student records found")
            return
        marks_data = df.iloc[:, 2:7]
        marks_data = marks_data.apply(pd.to_numeric, errors="coerce")
        print("\nSubject Wise Average Report")
        for i in range(5):
            average = marks_data.iloc[:, i].mean()
            print(subjects[i], "Average:", round(average, 2))
    except FileNotFoundError:
        print("Student file not found")
    except pd.errors.EmptyDataError:
        print("Student file is empty")
def generate_highest_performer():
    file_path = "data/students.csv"
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
        if len(rows) <= 1:
            print("No student records found")
            return
        students = rows[1:]
        highest_percentage = -1
        highest_student = None
        for row in students:
            marks = [int(mark) for mark in row[2:7]]
            total = sum(marks)
            percentage = (total / 500) * 100
            if percentage > highest_percentage:
                highest_percentage = percentage
                highest_student = row
        print("\nHighest Performer Report")
        print("Name:", highest_student[0])
        print("Roll Number:", highest_student[1])
        print("Total Marks:",sum(int(mark) for mark in highest_student[2:7]))
        print("Percentage:", round(highest_percentage, 2), "%")
    except FileNotFoundError:
        print("Student file not found")

def generate_improvement_report():
    file_path = "data/students.csv"
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    try:
        df = pd.read_csv(file_path)
        if df.empty:
            print("No student records found")
            return
        print("\nStudents Who Need Improvement")
        found = False
        for _, row in df.iterrows():
            marks = [int(mark) for mark in row.iloc[2:7]]
            if any(mark < 35 for mark in marks):
                found = True
                print("\nName:", row.iloc[0])
                print("Roll Number:", row.iloc[1])
                for i in range(5):
                    if marks[i] < 35:
                        print(subjects[i], "Mark:", marks[i])
        if not found:
            print("No students need improvement")
    except FileNotFoundError:
        print("Student file not found")
    except pd.errors.EmptyDataError:
        print("Student file is empty")

if __name__ == "__main__":
    from student import get_student_data
    from data_manager import save_student
    student = get_student_data()
    save_student(student)
    generate_report_by_roll_number()
    generate_class_summary()
    generate_subject_summary()
    generate_highest_performer()
    generate_improvement_report()
