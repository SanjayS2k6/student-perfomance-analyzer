# Student Performance Analyzer

## Overview
Student Performance Analyzer is a Python-based application that helps manage student academic records. It stores student details and marks in a CSV file and generates reports to analyze student performance.

## Features
- Add student records with name, roll number, and marks for five subjects.
- Display all student records.
- Search students by roll number.
- Update student marks.
- Calculate total, average, percentage, highest mark, and lowest mark.
- Generate individual student performance reports.
- Generate overall class summary reports.
- Calculate subject-wise average marks using Pandas.
- Identify the highest-performing student.
- Identify students who need improvement.
- Generate performance charts using Matplotlib.
- Validate inputs and handle errors.
- Prevent duplicate roll numbers.

## Subjects
- Tamil
- English
- Maths
- Science
- Social

## Technologies Used
- Python
- CSV
- Pandas
- Matplotlib

## Project Structure
```text
Student Performance Analyzer/
│
├── main.py
├── student.py
├── data_manager.py
├── calculations.py
├── reports.py
├── charts.py
├── requirements.txt
├── README.md
│
├── data/
│   └── students.csv
│
└── output/
    ├── student_report.csv
    └── performance_chart.png
```

## Installation and Execution

### 1. Install Python
Install Python 3 from the official Python website.

### 2. Install Required Libraries
Run the following command in the terminal:

```bash
pip install -r requirements.txt
```

### 3. Run the Application
Navigate to the project directory and execute:

```bash
python main.py
```

## Learning Outcomes
- Python functions and modules
- File handling using CSV
- Input validation and exception handling
- Data analysis using Pandas
- Data visualization using Matplotlib
- Generating reports from student records

## Author
Sanjay S