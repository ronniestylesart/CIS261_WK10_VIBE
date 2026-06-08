# Ronald Taghon
# CIS261
# WK10 VIBE Coding

"""Student Grade Calculator.

This program manages student records, calculates averages and letter grades,
searches students, displays class statistics, and saves/loads records to
student_grades.txt.
"""

from pathlib import Path

FILE_NAME = "student_grades.txt"


def calculate_grade(average):
    """Return the letter grade for a numeric average."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_name=FILE_NAME):
    """Load student records from the pipe-delimited text file."""
    path = Path(file_name)
    students = []

    if not path.exists():
        return students

    try:
        with path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": float(test1),
                    "test2": float(test2),
                    "test3": float(test3),
                    "average": float(average),
                    "grade": grade,
                })
    except OSError as error:
        print(f"Error reading file: {error}")

    return students


def save_students(students, file_name=FILE_NAME):
    """Save student records to the pipe-delimited text file."""
    path = Path(file_name)
    try:
        with path.open("w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print("Records saved successfully.")
    except OSError as error:
        print(f"Error saving file: {error}")


def add_student(students):
    """Prompt the user for student data and add a new record."""
    name = input("Enter student name (or ESC to cancel): ").strip()
    if name.upper() == "ESC":
        return
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID (or ESC to cancel): ").strip()
    if student_id.upper() == "ESC":
        return
    if not student_id:
        print("Student ID cannot be blank.")
        return

    scores = []
    for index, label in enumerate(["Test 1", "Test 2", "Test 3"], start=1):
        while True:
            value = input(f"Enter {label} score (0-100) or ESC to cancel: ").strip()
            if value.upper() == "ESC":
                print("Student entry cancelled.")
                return
            try:
                score = float(value)
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid numeric score.")

    average = sum(scores) / 3
    student = {
        "name": name,
        "id": student_id,
        "test1": scores[0],
        "test2": scores[1],
        "test3": scores[2],
        "average": average,
        "grade": calculate_grade(average),
    }
    students.append(student)
    save_students(students)
    print("\nStudent added successfully.")


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("No student records available.")
        return

    print("\nStudent Records")
    print("-" * 95)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Avg':>8} {'Grade':>6}")
    print("-" * 95)
    for student in students:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} {student['grade']:>6}"
        )
    print("-" * 95)


def search_student(students):
    """Search student records by name (case-insensitive)."""
    query = input("Enter student name to search for (or ESC to cancel): ").strip()
    if query.upper() == "ESC":
        return

    matches = [student for student in students if query.lower() in student['name'].lower()]
    if not matches:
        print("No matching student found.")
        return

    print("\nMatching Students")
    print("-" * 95)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Avg':>8} {'Grade':>6}")
    print("-" * 95)
    for student in matches:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} {student['grade']:>6}"
        )
    print("-" * 95)


def display_statistics(students):
    """Display highest average, lowest average, and class average."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student['average'] for student in students]
    highest = max(students, key=lambda item: item['average'])
    lowest = min(students, key=lambda item: item['average'])
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("-" * 60)
    print(f"Highest Average: {highest['name']} ({highest['average']:.2f})")
    print(f"Lowest Average:  {lowest['name']} ({lowest['average']:.2f})")
    print(f"Class Average:   {class_average:.2f}")
    print("-" * 60)


def show_menu():
    """Display the menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student")
    print("4. Class statistics")
    print("5. Save records")
    print("6. Exit (type ESC at any prompt)")


def main():
    """Run the main program loop."""
    students = load_students()
    print("Student records loaded from student_grades.txt.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(students)
        elif choice in ("6", "ESC", "esc"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()

