# Student Performance Analyzer

## Project Overview
Student Performance Analyzer is a Python-based application designed to manage student records and analyze their academic performance.

The application stores student details and marks in a CSV file, calculates academic results, generates performance reports, and visualizes student performance using charts.

## Features
- Add student records with input validation
- Display all student records
- Search students using roll number
- Update student marks
- Prevent duplicate roll numbers
- Validate marks between 0 and 100
- Generate individual student performance reports
- Display subject-wise marks
- Export individual reports to CSV
- Generate class summary reports
- Calculate subject-wise average marks
- Identify the highest performer
- Generate student performance charts

## Subjects
- Tamil
- English
- Maths
- Science
- Social

## Technologies Used
- Python
- CSV File Handling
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
│
├── data/
│   └── students.csv
│
├── output/
│   └── student_report.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Install Python
Install Python 3.x on your system.

### 2. Clone the Repository
```bash
git clone <your-github-repository-url>
```

### 3. Navigate to the Project Folder
```bash
cd Student-Performance-Analyzer
```

### 4. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python main.py
```

## Learning Outcomes
- Python functions and modules
- CSV file handling
- Exception handling
- Input validation
- Data analysis
- Data visualization
- Modular programming

## Author
Sanjay S
