# Student Grade Calculator

## Project Description

A comprehensive grade calculator that processes multiple students' marks, calculates grades with personalized comments, and provides class statistics.

This is my Week 2 Python project based on **Control Flow & Data Structures**. The project uses conditionals, lists, loops, functions, input validation, and error handling.

---

## Author

**Name:** Akarsh Pandey  
**City:** Indore  
**GitHub:** akarshdpandey-lgtm  

---

## Project Overview and Objectives

The main objective of this project is to build a Student Grade Calculator using Python basics and Week 2 concepts.

### Objectives

- Store multiple students' data
- Take marks input for different subjects
- Calculate average marks
- Assign grades using conditional logic
- Provide personalized comments based on grades
- Calculate class statistics
- Display results in a formatted table
- Validate user input
- Handle invalid input using try-except
- Add search functionality
- Add save results to file functionality

---

## What I Learned

1. **Conditional Logic**  
   I learned how to use `if`, `elif`, and `else` statements to make decisions in the program.

2. **Comparison Operators**  
   I used operators like `>=`, `<=`, and `==` to compare marks and calculate grades.

3. **Lists**  
   I learned how to store multiple student records in a list.

4. **Dictionaries**  
   I used dictionaries to store each student's name, marks, average, grade, and comment.

5. **For Loops**  
   I used for loops to collect and display student data.

6. **While Loops**  
   I used while loops for input validation and menu system.

7. **Error Handling**  
   I used `try-except` to handle invalid inputs like text instead of numbers.

8. **Functions**  
   I organized the program into reusable functions.

9. **String Formatting**  
   I used f-strings to display output in a clean formatted table.

---

## Features

- Processes multiple students
- Takes student name and marks
- Calculates average marks
- Calculates grades based on grading system
- Provides personalized comments
- Calculates class average
- Finds highest average
- Finds lowest average
- Displays results in formatted table
- Uses input validation
- Uses error handling with try-except
- Search functionality for specific students
- Save results to file option
- Menu-based system

---

## Grading System

| Marks Range | Grade | Comment |
|------------|-------|---------|
| 90 - 100 | A | Excellent! Keep up the great work! |
| 80 - 89 | B | Very Good! You're doing well. |
| 70 - 79 | C | Good. Room for improvement. |
| 60 - 69 | D | Needs Improvement. Please study more. |
| 0 - 59 | F | Failed. Please seek help from teacher. |

---

## Setup and Installation Instructions

### Step 1: Install Python

Make sure Python is installed on your computer.

You can download Python from:

https://www.python.org/

During installation, make sure to check:

```text
Add Python to PATH
```

### Step 2: Install VS Code

Download and install VS Code from:

https://code.visualstudio.com/

### Step 3: Open Project Folder

Open the folder named:

```text
week2-grade-calculator
```

in VS Code.

### Step 4: Open Terminal

In VS Code, click:

```text
Terminal → New Terminal
```

### Step 5: Run the Program

Run this command:

```bash
python grade_calculator.py
```

If the above command does not work, try:

```bash
python3 grade_calculator.py
```

---

## How to Run This Program

1. Make sure Python is installed
2. Open terminal or VS Code terminal
3. Navigate to the project folder
4. Run:

```bash
python grade_calculator.py
```

5. Enter number of students
6. Enter student names
7. Enter marks for Math, Science, and English
8. View results and class statistics
9. Use menu options to search or save results

---

## GitHub Structure

```text
week2-grade-calculator/
│── grade_calculator.py
│── README.md
│── test_students.txt
│── results_sample.txt
└── .gitignore
```

---

## Code Structure Explanation

### 1. `calculate_grade()`

This function calculates the grade and comment based on average marks.

It uses `if/elif/else` statements.

Example:

```python
if average >= 90:
    return "A", "Excellent! Keep up the great work!"
elif average >= 80:
    return "B", "Very Good! You're doing well."
```

---

### 2. `get_valid_student_count()`

This function takes the number of students as input.

It validates that the input is a positive whole number.

It uses:

- while loop
- try-except
- integer validation

---

### 3. `get_valid_name()`

This function makes sure that the student name is not empty.

If the user presses Enter without typing a name, the program asks again.

---

### 4. `get_valid_marks()`

This function takes marks input and validates that marks are between 0 and 100.

It also handles invalid inputs like text.

Example:

```python
try:
    marks = float(input(prompt))
except ValueError:
    print("Invalid input!")
```

---

### 5. `display_results()`

This function displays all students' results in a formatted table.

It shows:

- Student number
- Student name
- Math marks
- Science marks
- English marks
- Average
- Grade
- Comment

---

### 6. `display_statistics()`

This function calculates and displays class statistics.

It calculates:

- Total students
- Class average
- Highest average
- Lowest average

---

### 7. `search_student()`

This function allows the user to search for a specific student by name.

If the student is found, it displays that student's complete result.

---

### 8. `save_results_to_file()`

This function saves the student results and class statistics into a text file.

---

### 9. `show_menu()`

This function displays a menu after showing results.

Menu options:

```text
1. Search Student
2. Save Results to File
3. Exit
```

---

## Technical Requirements Met

### Requirement 1: Use if/elif/else statements

Completed using the `calculate_grade()` function.

---

### Requirement 2: Implement list operations

Completed using the `students` list.

Each student record is stored as a dictionary inside the list.

---

### Requirement 3: Use for loops

Completed using for loops to collect data and display results.

---

### Requirement 4: Add while loops for input validation

Completed using while loops in input functions and menu system.

---

### Requirement 5: Implement error handling with try-except

Completed using try-except blocks for number inputs.

---

### Requirement 6: Calculate statistics

Completed by calculating:

- Student average
- Class average
- Highest average
- Lowest average

---

### Requirement 7: Provide personalized comments

Completed using grade-based comments.

Example:

```text
A = Excellent! Keep up the great work!
B = Very Good! You're doing well.
```

---

### Requirement 8: Display results in a formatted table

Completed using f-strings and spacing.

---

## Algorithms and Logic Used

### Grade Calculation Logic

The program calculates average marks first:

```python
average = (math + science + english) / 3
```

Then it checks the average using conditions:

```python
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"
```

---

### Statistics Logic

The program creates a list of averages:

```python
averages = [student["average"] for student in students]
```

Then it calculates:

```python
class_average = sum(averages) / len(averages)
highest_average = max(averages)
lowest_average = min(averages)
```

---

## Data Structures Used

### List

Used to store all student records:

```python
students = []
```

### Dictionary

Used to store one student's data:

```python
student = {
    "name": name,
    "math": math,
    "science": science,
    "english": english,
    "average": average,
    "grade": grade,
    "comment": comment
}
```

---

## Sample Input

```text
Enter number of students: 2

Student name: John Smith
Math: 85
Science: 92
English: 88

Student name: Sarah Johnson
Math: 78
Science: 81
English: 85
```

---

## Sample Output

```text
============================================================
              STUDENT GRADE CALCULATOR
                    Welcome Akarsh!
============================================================

Enter number of students: 2

===================================
              STUDENT 1
===================================
Student name: John Smith
Enter marks between 0 and 100:
Math: 85
Science: 92
English: 88

===================================
              STUDENT 2
===================================
Student name: Sarah Johnson
Enter marks between 0 and 100:
Math: 78
Science: 81
English: 85

===============================================================================================
                              RESULTS SUMMARY
===============================================================================================
No.  Name                    Math   Science   English   Average   Grade   Comment
-----------------------------------------------------------------------------------------------
1    John Smith              85.0      92.0      88.0      88.3       B   Very Good! You're doing well.
2    Sarah Johnson           78.0      81.0      85.0      81.3       B   Very Good! You're doing well.

============================================================
                    CLASS STATISTICS
============================================================
Total Students  : 2
Class Average   : 84.8
Highest Average : 88.3 (John Smith)
Lowest Average  : 81.3 (Sarah Johnson)
============================================================

==================================================
                      MENU
==================================================
1. Search Student
2. Save Results to File
3. Exit
==================================================
```

---

## Testing Evidence

The program was tested with different cases.

### Test Case 1: Valid Input

```text
Number of students: 2
Student 1 marks: 85, 92, 88
Student 2 marks: 78, 81, 85
```

Result:

```text
Program calculated average, grade, comment, and statistics correctly.
```

---

### Test Case 2: Empty Student Name

Input:

```text
Student name: 
```

Result:

```text
Program displayed: Name cannot be empty!
```

---

### Test Case 3: Invalid Marks

Input:

```text
Math: abc
```

Result:

```text
Program displayed: Invalid input! Please enter numbers only.
```

---

### Test Case 4: Marks Less Than 0

Input:

```text
Math: -10
```

Result:

```text
Program displayed: Marks must be between 0 and 100.
```

---

### Test Case 5: Marks Greater Than 100

Input:

```text
Science: 120
```

Result:

```text
Program displayed: Marks must be between 0 and 100.
```

---

### Test Case 6: Search Student

Input:

```text
Search name: Sarah Johnson
```

Result:

```text
Program displayed Sarah Johnson's marks, average, grade, and comment.
```

---

### Test Case 7: Save Results

Input:

```text
File name: results_output.txt
```

Result:

```text
Program saved results successfully in the text file.
```

---

## Challenges and Solutions

### Challenge 1: Handling invalid marks input

**Problem:**  
User might enter text instead of numbers or marks outside 0-100.

**Solution:**  
Used `while` loop with `try-except`.

```python
while True:
    try:
        marks = float(input(prompt))
        if 0 <= marks <= 100:
            return marks
        else:
            print("Marks must be between 0 and 100.")
    except ValueError:
        print("Invalid input! Please enter numbers only.")
```

---

### Challenge 2: Empty student name

**Problem:**  
User might press Enter without entering a name.

**Solution:**  
Used `.strip()` and checked empty string.

```python
name = input(prompt).strip()

if name != "":
    return name.title()
else:
    print("Name cannot be empty!")
```

---

### Challenge 3: Formatting the output table

**Problem:**  
The output table can look messy if spacing is not proper.

**Solution:**  
Used f-strings with fixed width formatting.

```python
print(f"{student['name']:<20}{student['average']:>10.1f}")
```

---

### Challenge 4: Calculating class statistics

**Problem:**  
Need to calculate class average, highest average, and lowest average.

**Solution:**  
Used list operations and built-in functions.

```python
averages = [student["average"] for student in students]

class_average = sum(averages) / len(averages)
highest_average = max(averages)
lowest_average = min(averages)
```

---

## Screenshots

Screenshots of the working application are included in the project documentation Google Doc.

The screenshot shows:

- Program running successfully
- Student inputs
- Results summary
- Class statistics
- Menu options

---

## Files Included

### `grade_calculator.py`

Main Python program file.

### `README.md`

Project documentation file.

### `test_students.txt`

Contains sample test inputs.

### `results_sample.txt`

Contains sample output of the program.

### `.gitignore`

Contains files and folders to ignore in GitHub.

---

## Conclusion

This project helped me understand important Python concepts like control flow, lists, loops, functions, error handling, and formatted output.

The project successfully meets all Week 2 requirements for the Student Grade Calculator.