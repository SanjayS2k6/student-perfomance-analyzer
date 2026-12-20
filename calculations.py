def calculate_perfomance(student):
    marks = student["marks"]
    total = sum(marks)
    average = total/len(marks)
    percentage = (total/500)*100
    highest_mark = max(marks)
    lowest_mark = min(marks)
    perfomance = {
        "total":total,
        "average":average,
        "percentage":percentage,
        "highest_mark":highest_mark,
        "lowest_mark":lowest_mark
    }
    return perfomance
def check_result(student):
    marks = student["marks"]
    for mark in marks:
        if mark < 35:
           return "Fail"
        return "pass"
def calculate_grade(percentage):
    if percentage >= 80:
        return "O"
    elif percentage >= 60:
        return "A"
    elif percentage >= 50:
        return "B"
    elif percentage >=35:
        return "C"
    else:
        return "RA"
def check_improvement(perfomance):
    if perfomance["average"]<50:
        return "Needs Improvement"
    else:
        return "Good perfomance"
if __name__ == "__main__":
    from student import get_student_data
    student = get_student_data()
    result = calculate_perfomance(student)
    status = check_result(student)
    grade = calculate_grade(result["percentage"])
    improvement = check_improvement(result)
    print("\n Student Perfomance")
    print("Total Marks:",result["total"])
    print("Average Marks:",result["average"])
    print("Percentage:",result["percentage"],"%")
    print("Highest Mark:",result["highest_mark"])
    print("Lowest Mark:",result["lowest_mark"])
    print("Grade:",grade)
    print("Result:",status)
    print("perfomance:",improvement)


