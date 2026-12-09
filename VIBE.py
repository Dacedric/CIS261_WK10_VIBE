#Dacedric jones
#CIS261
#WK10 Vibe Coding

from pathlib import Path


DATA_FILE = Path("student_grades.txt")


# Utility functions
def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def create_student(name, student_id, test1, test2, test3):
    """Build a student record and calculate its average and letter grade."""
    scores = (test1, test2, test3)
    if any(score < 0 or score > 100 for score in scores):
        raise ValueError("Test scores must be between 0 and 100.")

    average = calculate_average(*scores)
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }


def prompt_text(prompt):
    """Read a non-empty field that can safely be stored in the pipe format."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty.")
        elif "|" in value:
            print("The pipe character (|) cannot be used.")
        else:
            return value


def prompt_score(prompt):
    """Read a test score between 0 and 100."""
    while True:
        value = input(prompt).strip()
        try:
            score = float(value)
        except ValueError:
            print("Enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Test scores must be between 0 and 100.")


def add_student(students):
    """Prompt for and append one student record."""
    print("\nAdd a student")
    name = prompt_text("Student name: ")
    student_id = prompt_text("Student ID: ")
    test1 = prompt_score("Test 1 score: ")
    test2 = prompt_score("Test 2 score: ")
    test3 = prompt_score("Test 3 score: ")
    student = create_student(name, student_id, test1, test2, test3)
    students.append(student)
    print(
        f"Added student: {student['name']} (ID:   {student['id']}) "
        f"Average: {student['average']:.2f} | Grade: {student['grade']}"
    )


def display_students(students):
    """Print all student records in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return

    headers = ("Name", "Student ID", "Test 1", "Test 2", "Test 3", "Average", "Grade")
    rows = [
        (
            student["name"],
            student["id"],
            f'{student["test1"]:.2f}',
            f'{student["test2"]:.2f}',
            f'{student["test3"]:.2f}',
            f'{student["average"]:.2f}',
            student["grade"],
        )
        for student in students
    ]
    widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]
    row_format = " | ".join(f"{{:<{width}}}" for width in widths)

    print()
    print(row_format.format(*headers))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(row_format.format(*row))


def display_statistics(students):
    """Print the high, low, and overall class average."""
    if not students:
        print("\nNo student records are available for statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    grade_counts = {}
    grade_order = []
    for student in students:
        grade = student["grade"]
        if grade not in grade_counts:
            grade_counts[grade] = 0
            grade_order.append(grade)
        grade_counts[grade] += 1

    print("\nClass Statistics:\n")
    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest Average: {lowest['average']:.2f} ({lowest['name']})")
    print("\nGrade Distribution:")
    for grade in grade_order:
        print(f"{grade}: {grade_counts[grade]} student(s)")


def search_students(students):
    """Find students whose names contain the entered text, ignoring case."""
    if not students:
        print("\nNo student records are available to search.")
        return

    search_term = input("\nEnter a student name to search for: ").strip().casefold()
    if not search_term:
        print("Enter a name to search for.")
        return

    matches = [
        student
        for student in students
        if search_term in student["name"].casefold()
    ]
    if matches:
        print("\nFound student:")
        display_students(matches)
    else:
        print("No matching students were found.")


def save_students(students):
    """Save all records using the required pipe-delimited format."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as data_file:
            for student in students:
                fields = (
                    student["name"],
                    student["id"],
                    f'{student["test1"]:.2f}',
                    f'{student["test2"]:.2f}',
                    f'{student["test3"]:.2f}',
                    f'{student["average"]:.2f}',
                    student["grade"],
                )
                data_file.write("|".join(fields) + "\n")
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False
    return True


def load_students():
    """Load student records, skipping malformed lines with a clear warning."""
    students = []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as data_file:
            for line_number, line in enumerate(data_file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id = fields[:2]
                try:
                    test1, test2, test3 = (float(value) for value in fields[2:5])
                    float(fields[5])
                    student = create_student(name, student_id, test1, test2, test3)
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                students.append(student)
    except FileNotFoundError:
        print(f"No saved records found. A new {DATA_FILE.name} will be created.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")

    return students


def main():
    students = load_students()
    print("\nWelcome to the Student Grade Calculator!")

    while True:
        print("\n1. Add a new student")
        print("2. Display all students")
        print("3. Search for a student by name")
        print("4. View class statistics")
        print("5. Save and exit")
        print("You can also type ESC to save and exit.")
        choice = input("Please select an option (1-5): ").strip()

        if choice == "5" or choice.upper() == "ESC" or choice == "\x1b":
            if save_students(students):
                print("Student records saved. Goodbye.")
                break
            print("Your records are still in memory. Please try saving again.")
        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            display_statistics(students)
        else:
            if choice != "5" and choice.upper() != "ESC" and choice != "\x1b":
                print("Choose 1, 2, 3, 4, 5, or type ESC to exit.")


if __name__ == "__main__":
    main()
