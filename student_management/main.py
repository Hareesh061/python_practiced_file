
from services.student_service import StudentService

from utilities.calculations import (
    calculate_average,
    factorial,
    get_square,
    student_information,
    display_information
)


def show_menu():

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Display Passed Students")
    print("7. Sort Students by Percentage")
    print("8. Demonstrate Python Functions")
    print("9. Exit")


def get_marks():

    marks = []

    for i in range(3):

        while True:

            try:
                mark = float(input(f"Enter subject {i+1} marks: "))

                if mark < 0 or mark > 100:
                    print("Marks must be between 0 and 100!")
                    continue

                marks.append(mark)
                break

            except ValueError:
                print("Please enter a valid number!")

    return marks


def add_student(service):

    try:

        student_id = int(input("Enter Student ID: "))

        name = input("Enter Student Name: ")

        age = int(input("Enter Student Age: "))

        marks = get_marks()

        scholarship = input(
            "Is this a scholarship student? (yes/no): "
        ).lower() == "yes"

        service.add_student(
            student_id,
            name,
            age,
            marks,
            scholarship
        )

    except ValueError as error:
        print("Input error:", error)

    except Exception as error:
        print("Unexpected error:", error)


def search_student(service):

    try:
        student_id = int(input("Enter Student ID: "))
        service.search_student(student_id)

    except ValueError:
        print("Please enter a valid student ID!")


