"""Develop a simple OOP-based python class Student with attributes like name, roll_number, marks.
Implement methods to input and display details"""

class Student:
    # Constructor to initialize attributes
    def _init_(self):
        self.name = ""
        self.roll_number = ""
        self.marks = 0

    # Method to take input
    def input_details(self):
        self.name = input("Input student name: ")
        self.roll_number = input("Input roll number: ")
        self.marks = float(input("Input marks: "))

    # Method to display details
    def display_details(self):
        print("\n----- Student Details -----")
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)


# Create object of Student class
student1 = Student()

# Input details
student1.input_details()

# Display details
student1.display_details()