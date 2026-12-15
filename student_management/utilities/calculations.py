
# Normal function
def calculate_total(marks):
    return sum(marks)


# Function with default argument
def calculate_percentage(marks, subjects=3):
    if subjects == 0:
        return 0

    return calculate_total(marks) / subjects


# Function with positional arguments
def student_information(name, age):
    return f"Name: {name}, Age: {age}"


# Function with keyword arguments
def display_student(name, age):
    print(f"Name: {name}, Age: {age}")


# Variable-length positional arguments (*args)
def calculate_average(*marks):

    if len(marks) == 0:
        return 0

    return sum(marks) / len(marks)


# Variable-length keyword arguments (**kwargs)
def display_information(**details):

    for key, value in details.items():
        print(key, ":", value)


# Lambda function
get_square = lambda number: number ** 2


# Recursive function
def factorial(number):

    if number <= 1:
        return 1

    return number * factorial(number - 1)


# List comprehension
def get_passed_students(students):

    passed = [
        student for student in students
        if student.calculate_percentage() >= 40
    ]

    return passed


# Lambda with sorted()
def sort_students(students):

    return sorted(
        students,
        key=lambda student: student.calculate_percentage(),
        reverse=True
    )


# Conditional operators
def check_result(percentage):

    result = "Pass" if percentage >= 40 else "Fail"

    return result
