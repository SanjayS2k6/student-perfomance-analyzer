import csv
import matplotlib.pyplot as plt
def generate_perfomance_chart():
    file_path = "data/students.csv"
    try:
        with open(file_path,"r")as file:
            reader = csv.reader(file)
            rows = list(reader)
        if len(rows) <=1:
            print("No student records found")
            return
        students = rows[1:]
        names = []
        percentages =[]
        for row in students:
            marks = [int(mark) for mark in row[2:7]]
            total = sum(marks)
            percentage = (total/500)*100
            names.append(row[0])
            percentages.append(percentage)
        plt.figure(figsize=(10,6))
        plt.bar(names,percentages)
        plt.title("Student Perfomance Analysis")
        plt.xlabel("Student Names")
        plt.ylabel("Percentage")
        plt.ylim(0,100)
        plt.xticks(rotation=45)
        plt.tight_layout()
        output_path = "output/perfomance_chart.png"
        plt.savefig(output_path)
        plt.close()
        print("Perfomance chart generated successfully")

    except FileNotFoundError:
        print("student file not found")
        return
if __name__ == "__main__":
    generate_perfomance_chart()