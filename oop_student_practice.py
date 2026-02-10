"""
Object-Oriented Python Practice: Student Grades

Covers:
- Class + objects + methods
- Lists (add/pop/index/len)
- Dictionary mapping email -> Student
- Set of unique grades
- Tuple immutability demo with try/except
- Bonus: regex email validation + count grades above 90
"""

import re


class Student:
    """Represents a student with a name, email, and a list of integer grades."""

    def __init__(self, name: str, email: str, grades: list[int]):
        self.name = name
        self.email = email
        self.grades = grades  # list of integers

    def add_grade(self, grade: int) -> None:
        """Adds a grade to the grades list."""
        # Basic validation: only allow integers in a reasonable range
        if not isinstance(grade, int):
            raise TypeError("Grade must be an integer.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(grade)

    def average_grade(self) -> float:
        """Returns the average of all grades (0.0 if there are no grades)."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self) -> None:
        """Prints the student’s name, email, and grades."""
        print(f"Name : {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    def grades_tuple(self) -> tuple[int, ...]:
        """Returns the grades as a tuple (immutable sequence)."""
        return tuple(self.grades)


def validate_email(email: str) -> bool:
    """
    Bonus: Validate email format roughly like name@domain.com
    Note: This is a simple pattern for practice (not full RFC compliance).
    """
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email) is not None


def get_student_by_email(student_dict: dict[str, Student], email: str) -> Student | None:
    """Safely retrieves a student object from the dictionary using .get()."""
    return student_dict.get(email)


def main():
    # -------------------------
    # Part 2: Create 3 students
    # -------------------------
    students = [
        Student("Ava Johnson", "ava@school.com", [88, 92, 79]),
        Student("Liam Chen", "liam@school.com", [95, 84, 90]),
        Student("Noah Rivera", "noah@school.com", [72, 85, 91]),
    ]

    # Add 2 new grades to each student using add_grade
    # (You can change these to any values you want.)
    new_grades_for_each = {
        "ava@school.com": [94, 87],
        "liam@school.com": [100, 93],
        "noah@school.com": [89, 96],
    }

    for s in students:
        for g in new_grades_for_each[s.email]:
            s.add_grade(g)

    # -------------------------
    # Part 3: Dictionary & Set
    # -------------------------
    # Map email -> Student object
    student_dict = {s.email: s for s in students}

    # Example safe lookup using .get()
    lookup_email = "liam@school.com"
    found_student = get_student_by_email(student_dict, lookup_email)
    if found_student:
        print("\n--- Safe Lookup Result ---")
        print(f"Found student for {lookup_email}: {found_student.name}")
    else:
        print(f"No student found for {lookup_email}")

    # Create a set of all unique grades across all students
    unique_grades = set()
    for s in students:
        unique_grades.update(s.grades)

    print("\n--- Unique Grades Across All Students ---")
    print(unique_grades)

    # -------------------------
    # Part 2 output: Display info + average
    # -------------------------
    print("\n==============================")
    print(" Student Info + Averages")
    print("==============================")
    for s in students:
        print("\n--- Student ---")
        s.display_info()
        print(f"Average Grade: {s.average_grade():.2f}")

    # -------------------------
    # Part 4: Tuple practice
    # -------------------------
    print("\n==============================")
    print(" Tuple Immutability Demo")
    print("==============================")
    for s in students:
        t = s.grades_tuple()
        print(f"\n{s.name}'s tuple grades: {t}")

        # Demonstrate tuple immutability: try to change a value
        try:
            t[0] = 999  # This will raise TypeError
        except TypeError as e:
            print("Tuples are immutable! You cannot change values inside a tuple.")
            print(f"Caught error: {e}")

    # -------------------------
    # Part 5: List operations
    # -------------------------
    print("\n==============================")
    print(" List Operations")
    print("==============================")
    for s in students:
        print(f"\n--- {s.name} ---")

        # Remove last grade using .pop()
        if s.grades:
            removed = s.grades.pop()
            print(f"Removed last grade with pop(): {removed}")
        else:
            print("No grades to pop.")

        # Access and print first and last grade
        if s.grades:
            first_grade = s.grades[0]
            last_grade = s.grades[-1]
            print(f"First grade: {first_grade}")
            print(f"Last grade : {last_grade}")
        else:
            print("No grades left to show first/last.")

        # Print number of grades
        print(f"Number of grades: {len(s.grades)}")
        print(f"Current grades list: {s.grades}")

    # -------------------------
    # Part 6: Bonus (Optional)
    # -------------------------
    print("\n==============================")
    print(" Bonus Tasks")
    print("==============================")

    # Bonus A: Validate emails
    for s in students:
        is_valid = validate_email(s.email)
        print(f"Email '{s.email}' valid? {is_valid}")

    # Bonus B: Count how many grades are above 90 across all students
    count_above_90 = 0
    for s in students:
        for g in s.grades:
            if g > 90:
                count_above_90 += 1

    print(f"\nTotal grades above 90 across all students: {count_above_90}")


if __name__ == "__main__":
    main()
