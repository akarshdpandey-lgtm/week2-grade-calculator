# ============================================================
# Student Grade Calculator
# Author: Akarsh Pandey
# Week 2 Project - Control Flow & Data Structures
# Description:
# This program takes marks of multiple students, calculates
# average marks, grades, personalized comments, and class
# statistics using conditionals, lists, loops, and error handling.
# ============================================================


# ---------- COLOR CODES FOR OUTPUT ----------
RESET = "\033[0m"
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"


def calculate_grade(average):
    """
    Calculate grade and comment based on average marks.
    Uses if/elif/else conditional logic.
    """
    if average >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif average >= 80:
        return "B", "Very Good! You're doing well."
    elif average >= 70:
        return "C", "Good. Room for improvement."
    elif average >= 60:
        return "D", "Needs Improvement. Please study more."
    else:
        return "F", "Failed. Please seek help from teacher."


def get_grade_color(grade):
    """
    Return color based on grade.
    """
    if grade == "A":
        return GREEN
    elif grade == "B":
        return BLUE
    elif grade == "C":
        return CYAN
    elif grade == "D":
        return YELLOW
    else:
        return RED


def get_valid_integer(prompt):
    """
    Get a valid positive integer from user.
    Uses while loop and try-except for validation.
    """
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value
            else:
                print("Please enter a positive number!")

        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_valid_marks(prompt):
    """
    Get valid marks between 0 and 100.
    Uses while loop and try-except for error handling.
    """
    while True:
        try:
            marks = float(input(prompt))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks should be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


def get_valid_name(prompt):
    """
    Get a valid non-empty student name.
    """
    while True:
        name = input(prompt).strip()

        if name != "":
            return name.title()
        else:
            print("Name cannot be empty!")


def display_results(students):
    """
    Display all student results in formatted table.
    Uses for loop to process list data.
    """
    print()
    print("=" * 90)
    print("                              RESULTS SUMMARY")
    print("=" * 90)
    print(f"{'No.':<5} {'Name':<20} {'Math':>6} {'Science':>8} {'English':>8} {'Avg':>8} {'Grade':>8}  Comment")
    print("-" * 90)

    for index, student in enumerate(students, start=1):
        color = get_grade_color(student["grade"])
        colored_grade = color + student["grade"] + RESET

        print(
            f"{index:<5} "
            f"{student['name']:<20} "
            f"{student['math']:>6.1f} "
            f"{student['science']:>8.1f} "
            f"{student['english']:>8.1f} "
            f"{student['average']:>8.1f} "
            f"{colored_grade:^8}  "
            f"{student['comment']}"
        )


def display_statistics(students):
    """
    Calculate and display class statistics.
    Uses list operations, max, min, sum, and average.
    """
    averages = [student["average"] for student in students]

    class_average = sum(averages) / len(averages)
    highest_average = max(averages)
    lowest_average = min(averages)

    highest_student = students[averages.index(highest_average)]
    lowest_student = students[averages.index(lowest_average)]

    print()
    print("=" * 60)
    print("                    CLASS STATISTICS")
    print("=" * 60)
    print(f"Total Students   : {len(students)}")
    print(f"Class Average    : {class_average:.1f}")
    print(f"Highest Average  : {highest_average:.1f} ({highest_student['name']})")
    print(f"Lowest Average   : {lowest_average:.1f} ({lowest_student['name']})")
    print("=" * 60)


def search_student(students):
    """
    Search for a specific student by name.
    """
    print()
    search_name = input("Enter student name to search: ").strip().title()

    found = False

    for student in students:
        if student["name"] == search_name:
            found = True
            print()
            print("=" * 50)
            print("                STUDENT FOUND")
            print("=" * 50)
            print(f"Name          : {student['name']}")
            print(f"Math          : {student['math']}")
            print(f"Science       : {student['science']}")
            print(f"English       : {student['english']}")
            print(f"Average       : {student['average']:.1f}")
            print(f"Grade         : {student['grade']}")
            print(f"Comment       : {student['comment']}")
            print("=" * 50)
            break

    if not found:
        print("Student not found!")


def save_results_to_file(students):
    """
    Save student results and statistics to a text file.
    """
    filename = input("Enter file name to save results, example results.txt: ").strip()

    if filename == "":
        filename = "saved_results.txt"

    averages = [student["average"] for student in students]
    class_average = sum(averages) / len(averages)
    highest_average = max(averages)
    lowest_average = min(averages)

    highest_student = students[averages.index(highest_average)]
    lowest_student = students[averages.index(lowest_average)]

    try:
        with open(filename, "w") as file:
            file.write("STUDENT GRADE CALCULATOR RESULTS\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"{'Name':<20} {'Math':>6} {'Science':>8} {'English':>8} {'Avg':>8} {'Grade':>6}\n")
            file.write("-" * 70 + "\n")

            for student in students:
                file.write(
                    f"{student['name']:<20} "
                    f"{student['math']:>6.1f} "
                    f"{student['science']:>8.1f} "
                    f"{student['english']:>8.1f} "
                    f"{student['average']:>8.1f} "
                    f"{student['grade']:>6}\n"
                )

            file.write("\nCLASS STATISTICS\n")
            file.write("=" * 60 + "\n")
            file.write(f"Total Students  : {len(students)}\n")
            file.write(f"Class Average   : {class_average:.1f}\n")
            file.write(f"Highest Average : {highest_average:.1f} ({highest_student['name']})\n")
            file.write(f"Lowest Average  : {lowest_average:.1f} ({lowest_student['name']})\n")

        print(f"Results saved successfully in {filename}")

    except Exception as error:
        print("Something went wrong while saving the file.")
        print("Error:", error)


def show_menu(students):
    """
    Show menu after displaying results.
    """
    while True:
        print()
        print("=" * 50)
        print("                    MENU")
        print("=" * 50)
        print("1. Search Student")
        print("2. Save Results to File")
        print("3. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            search_student(students)

        elif choice == "2":
            save_results_to_file(students)

        elif choice == "3":
            print()
            print("=" * 50)
            print("Thank you for using the Grade Calculator!")
            print("=" * 50)
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


def main():
    """
    Main function of the program.
    """
    print("=" * 60)
    print("              STUDENT GRADE CALCULATOR")
    print("                    Welcome Akarsh!")
    print("=" * 60)
    print()

    # Get number of students
    number_of_students = get_valid_integer("Enter number of students: ")

    # Empty list to store all student data
    students = []

    # Collect student information using for loop
    for i in range(number_of_students):
        print()
        print("=" * 30)
        print(f"          STUDENT {i + 1}")
        print("=" * 30)

        name = get_valid_name("Student name: ")

        print("Enter marks between 0 and 100:")
        math = get_valid_marks("Math: ")
        science = get_valid_marks("Science: ")
        english = get_valid_marks("English: ")

        average = (math + science + english) / 3
        grade, comment = calculate_grade(average)

        # Store result in dictionary
        student = {
            "name": name,
            "math": math,
            "science": science,
            "english": english,
            "average": average,
            "grade": grade,
            "comment": comment
        }

        # Add dictionary to list
        students.append(student)

    # Display final results
    display_results(students)
    display_statistics(students)

    # Show menu for extra features
    show_menu(students)


# Program starts from here
if __name__ == "__main__":
    main()