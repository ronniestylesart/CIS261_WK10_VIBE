# Ronald Taghon
# CIS261
# WK10 VIBE Coding

"""Student Record Management Program.

This program lets you add students, enter test scores, and calculate
letter grades based on the average of the entered scores.
"""

students = {}


def calculate_grade(average):
    """Return a letter grade for the given average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def add_student():
    """Add a new student and their scores to the records."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    try:
        score_count = int(input("How many test scores will you enter? "))
    except ValueError:
        print("Please enter a whole number for the score count.")
        return

    if score_count <= 0:
        print("You must enter at least one score.")
        return

    scores = []
    for i in range(1, score_count + 1):
        while True:
            try:
                score = float(input(f"Enter score {i}: "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a numeric score.")

    average = sum(scores) / len(scores)
    students[name] = {
        "scores": scores,
        "average": round(average, 2),
        "grade": calculate_grade(average),
    }
    print(f"\nStudent {name} added successfully.")
    print(f"Average: {students[name]['average']}%")
    print(f"Grade: {students[name]['grade']}\n")


def view_students():
    """Display all stored student records."""
    if not students:
        print("No student records have been added yet.")
        return

    print("\nStudent Records")
    print("-" * 50)
    for name, data in students.items():
        print(f"Name: {name}")
        print(f"Scores: {', '.join(str(score) for score in data['scores'])}")
        print(f"Average: {data['average']}%")
        print(f"Grade: {data['grade']}")
        print("-" * 50)


def main():
    """Run the main menu program."""
    print("Student Record Manager")
    print("======================")

    while True:
        print("\nChoose an option:")
        print("1. Add student")
        print("2. View students")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

