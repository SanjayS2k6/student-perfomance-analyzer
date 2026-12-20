def get_student_data():
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        else:
            print("Name cannot be empty. Try again")
    while True:
        roll_number = input("Enter roll number: ").strip()
        if roll_number:
            break
        else:
            print("Roll number cannot be empty. Try again.")
    marks = []
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    for i in range(5):
        while True:
            try:
                mark = int(input(f"Enter marks for {subjects[i]}: "))
                if mark >= 0 and mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks should be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")
    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }
    return student

if __name__ == "__main__":
    student = get_student_data()
    print("\nStudent Details")
    print("Name:", student["name"])
    print("Roll Number:", student["roll_number"])
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    for i in range(5):
        print(subjects[i] + ":", student["marks"][i])
