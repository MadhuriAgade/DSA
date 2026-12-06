class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll)
        print("Marks:", self.__marks)


# Inheritance
class Result(Student):

    def calculate_result(self):
        marks = self.get_marks()

        if marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


try:
    name = input("Enter student name: ")
    roll = int(input("Enter roll number: "))
    marks = int(input("Enter marks: "))

    s1 = Result(name, roll, marks)

    s1.display()

    s1.calculate_result()

except ValueError:
    print("Please enter valid information")