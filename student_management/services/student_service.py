
import json
import os

from models.student import Student, ScholarshipStudent


class StudentService:

    def __init__(self):
        self.students = []
        self.file_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "data",
            "students.json"
        )

        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        self.load_students()

    # Save student records
    def save_students(self):

        try:
            data = [student.to_dict() for student in self.students]

            with open(self.file_path, "w") as file:
                json.dump(data, file, indent=4)

            print("Records saved successfully!")

        except (OSError, TypeError) as error:
            print("File saving error:", error)

    # Load student records
    def load_students(self):

        try:
            if not os.path.exists(self.file_path):
                return

            with open(self.file_path, "r") as file:
                data = json.load(file)

            self.students = []

            for record in data:

                student_class = (
                    ScholarshipStudent
                    if record.get("scholarship", False)
                    else Student
                )

                student = student_class(
                    record["id"],
                    record["name"],
                    record["age"],
                    record["marks"]
                )

                self.students.append(student)

        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print("Error loading student records:", error)

    # Find student
    def find_student(self, student_id):

        for student in self.students:

            if student.student_id == student_id:
                return student

        return None

    # Add student
    def add_student(self, student_id, name, age, marks, scholarship=False):

        if self.find_student(student_id):
            raise ValueError("Student ID already exists!")

        if not name.strip():
            raise ValueError("Student name cannot be empty!")

        if age <= 0:
            raise ValueError("Age must be positive!")

        if len(marks) != 3:
            raise ValueError("Enter exactly 3 subject marks!")

        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100!")

        student_class = ScholarshipStudent if scholarship else Student

        student = student_class(
            student_id,
            name,
            age,
            marks
        )

        self.students.append(student)

        self.save_students()

        print("Student added successfully!")

    # Display students
    def display_students(self):

        if not self.students:
            print("No student records available.")
            return

        for student in self.students:
            student.display_details()

    # Search student
    def search_student(self, student_id):

        student = self.find_student(student_id)

        if student:
            student.display_details()
        else:
            print("Student not found!")

    # Update student
    def update_student(self, student_id):

        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        print("1. Update Name")
        print("2. Update Age")
        print("3. Update Marks")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter new name: ")

            if not name.strip():
                raise ValueError("Name cannot be empty!")

            student.name = name

        elif choice == "2":
            age = int(input("Enter new age: "))

            if age <= 0:
                raise ValueError("Age must be positive!")

            student.age = age

        elif choice == "3":
            marks = []

            for i in range(3):
                mark = float(input(f"Enter subject {i+1} marks: "))
                marks.append(mark)

            student.set_marks(marks)

        else:
            print("Invalid choice!")
            return

        self.save_students()
        print("Student updated successfully!")

    # Delete student
    def delete_student(self, student_id):

        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        self.students.remove(student)

        self.save_students()

        print("Student deleted successfully!")

    # Display passed students
    def display_passed_students(self):

        passed = [
            student for student in self.students
            if student.calculate_percentage() >= 40
        ]

        if not passed:
            print("No passed students found.")
            return

        for student in passed:
            student.display_details()

    # Sort students
    def sort_students(self):

        sorted_students = sorted(
            self.students,
            key=lambda student: student.calculate_percentage(),
            reverse=True
        )

        for student in sorted_students:
            student.display_details()
