class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no, marks):
        super().__init__(name)
        self.__roll_no = roll_no
        self.__marks = marks

    def calculate_grade(self):
        if self.__marks >= 90:
            return "A+"
        elif self.__marks >= 80:
            return "A"
        elif self.__marks >= 70:
            return "B"
        elif self.__marks >= 60:
            return "C"
        else:
            return "Fail"

    def display_details(self):
        print("\n------ Student Details ------")
        print(f"Name      : {self.name}")
        print(f"Roll No   : {self.__roll_no}")
        print(f"Marks     : {self.__marks}")
        print(f"Grade     : {self.calculate_grade()}")


name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")
marks = int(input("Enter Marks: "))

student = Student(name, roll, marks)
student.display_details()