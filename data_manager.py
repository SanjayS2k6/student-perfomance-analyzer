import csv
import os
def save_student(student):
    file_path = "data/students.csv"
    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0
    if file_exists:
        with open(file_path, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)
            for row in reader:
                if len(row) > 1 and row[1] == student["roll_number"]:
                    print("Error: Roll number already exists!")
                    return
    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow([
                "Name", "Roll Number",
                "Tamil", "English", "Maths",
                "science", "social"
            ])
        writer.writerow([
            student["name"],
            student["roll_number"],
            student["marks"][0],
            student["marks"][1],
            student["marks"][2],
            student["marks"][3],
            student["marks"][4]
        ])
        print("Student record saved successfully")
def display_students():
    file_path = "data/students.csv"
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
            if len(rows) <= 1:
                print("No student records found")
                return
            print("\nAll Student Records")
            for row in rows[1:]:
                print("\nName:", row[0])
                print("Roll Number:", row[1])
                for i in range(5):
                    print(subjects[i] + ":", row[i + 2])
    except FileNotFoundError:
        print("Student file not found. Please add a student first.")
def search_student():
    file_path = "data/students.csv"
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    while True:
        roll_number = input("Enter roll number to search: ").strip()
        if roll_number:
            break
        else:
            print("Roll number cannot be empty. Try again.")
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            next(reader, None)
            found = False
            for row in reader:
                if len(row) > 1 and row[1] == roll_number:
                    print("\nStudent Found")
                    print("Name:", row[0])
                    print("Roll Number:", row[1])
                    for i in range(5):
                        print(subjects[i] + ":", row[i + 2])
                    found = True
                    break
            if not found:
                print("Student not found")
    except FileNotFoundError:
        print("Student file not found. Please add a student first.")
def update_student():
    file_path = "data/students.csv"
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    while True:
        roll_number = input("Enter roll number to update: ").strip()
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
            if row[1] == roll_number:
                print("Student Found:", row[0])
                marks = []
                for i in range(5):
                    while True:
                        try:
                            mark = int(input(f"Enter new marks for {subjects[i]}: "))
                            if 0 <= mark <= 100:
                                marks.append(mark)
                                break
                            else:
                                print("Marks should be between 0 and 100")
                        except ValueError:
                            print("Enter a valid number")
                row[2:7] = marks
                found = True
                break
        if found:
            with open(file_path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(rows)
            print("Student marks updated successfully")
        else:
            print("Student not found")
    except FileNotFoundError:
        print("Student file not found")

if __name__ == "__main__":
    from student import get_student_data
    student = get_student_data()
    save_student(student)
    display_students()
    search_student()
    update_student()
