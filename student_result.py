# Student Result System - Python Version

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"


student1 = Student("Vignesh", [85, 90, 88, 92, 79])

print("Student Name:", student1.name)
print("Total Marks:", student1.calculate_total())
print("Average:", student1.calculate_average())
print("Grade:", student1.calculate_grade())
