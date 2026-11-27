from Student.grades import *
from Student.status import *

name = input("Enter student name: ")

grades = [18, 17, 20, 15]

average = avg(grades)
maximum = max_grade(grades)
student_status = status(average)

print("Student:", name)
print("Avg =", average)
print("Max =", maximum)
print("Status =", student_status)