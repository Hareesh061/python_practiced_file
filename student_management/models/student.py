
from abc import ABC, abstractmethod


# ABSTRACTION
class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display_details(self):
        pass


# INHERITANCE
class Student(Person):

    def __init__(self, student_id, name, age, marks):
        super().__init__(name, age)

        self.student_id = student_id

        # ENCAPSULATION
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

        self.__marks = marks

    def calculate_total(self):
        return sum(self.__marks)

    def calculate_percentage(self):
        if not self.__marks:
            return 0

        return self.calculate_total() / len(self.__marks)

    # POLYMORPHISM
    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "F"

    # Abstract method implementation
    def display_details(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.__marks)
        print("Total:", self.calculate_total())
        print("Percentage:", round(self.calculate_percentage(), 2))
        print("Grade:", self.calculate_grade())

    # Convert object into dictionary for JSON
    def to_dict(self):
     return {
        "id": self.student_id,
        "name": self.name,
        "age": self.age,
        "marks": self.__marks,
        "scholarship": isinstance(self, ScholarshipStudent)
    }


# INHERITANCE + POLYMORPHISM
class ScholarshipStudent(Student):

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 85:
            return "Scholarship Eligible"

        return super().calculate_grade()
