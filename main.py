from student import get_student_data
from data_manager import (
    save_student,
    display_students,
    search_student,
    update_student
)
from reports import (
    generate_report_by_roll_number,
    generate_class_summary,
    generate_subject_summary,
    generate_highest_performer,
    generate_improvement_report
)
from charts import generate_perfomance_chart
def display_menu():
    print("\nStudent Performance Analyzer")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Generate Student Report")
    print("6. Class Summary Report")
    print("7. Subject-wise Average Report")
    print("8. Highest Performer Report")
    print("9. Generate Performance Chart")
    print("10. Students Who Need Improvement")
    print("11. Exit")
def main():
    while True:
        display_menu()
        choice = input("Enter your Choice: ")
        if choice == "1":
            student = get_student_data()
            save_student(student)
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            generate_report_by_roll_number()
        elif choice == "6":
            generate_class_summary()
        elif choice == "7":
            generate_subject_summary()
        elif choice == "8":
            generate_highest_performer()
        elif choice == "9":
            generate_perfomance_chart()
        elif choice == "10":
            generate_improvement_report()
        elif choice == "11":
            print("Thank you for using Student Performance Analyzer!")
            break
        else:
            print("Invalid choice! Enter a number between 1 and 11")

if __name__ == "__main__":
    main()
