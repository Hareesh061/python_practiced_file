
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


def update_student(service):

    try:
        student_id = int(input("Enter Student ID: "))
        service.update_student(student_id)

    except ValueError as error:
        print("Error:", error)


def delete_student(service):

    try:
        student_id = int(input("Enter Student ID: "))
        service.delete_student(student_id)

    except ValueError:
        print("Invalid Student ID!")


# Demonstrating different function types
def demonstrate_functions():

    print("\n--- FUNCTION DEMONSTRATIONS ---")

    # Normal function with positional arguments
    print(student_information("Hareesh", 25))

    # Function with *args
    print("Average:", calculate_average(80, 90, 70))

    # Lambda
    print("Square:", get_square(5))

    # Recursion
    print("Factorial:", factorial(5))

    # Function with **kwargs
    display_information(
        course="Python",
        level="Beginner",
        duration="7 Days"
    )


# Main application
def main():

    service = StudentService()

    try:

        while True:

            show_menu()

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    add_student(service)

                elif choice == 2:
                    service.display_students()

                elif choice == 3:
                    search_student(service)

                elif choice == 4:
                    update_student(service)

                elif choice == 5:
                    delete_student(service)

                elif choice == 6:
                    service.display_passed_students()

                elif choice == 7:
                    service.sort_students()

                elif choice == 8:
                    demonstrate_functions()

                elif choice == 9:
                    print("Thank you for using the application!")
                    break

                else:
                    print("Invalid choice! Select 1 to 9.")

            except ValueError:
                print("Please enter a valid menu number!")

            except Exception as error:
                print("Something went wrong:", error)

    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")

    finally:
        print("Application closed.")


if __name__ == "__main__":
    main()
