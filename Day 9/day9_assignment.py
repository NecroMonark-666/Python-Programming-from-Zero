# Student Management System
# Today's main assignment
# Create a file named day9_assignment.py.

# Your program must:
# 1. Create a function to display student details.
# 2. Create a function to calculate total marks.
# 3. Create a function to calculate average marks.
# 4. Create a function to find the highest marks.
# 5. Create a function to find the lowest marks.
# 6. Create a function to check PASS or FAIL.
# 7. Display the complete student report.


# 1. Create a function to display student details.
name = input ("Enter Student Name = ")
collage = input ("Enter Collage Name = ")
course = input ("Enter Course = ")
marks = [72, 74, 76, 78, 80]

def display_student(name, collage, course):
    print ("Name = ", name)
    print ("Collage = ", collage)
    print ("Cource = ", course)
    pass


# 2. Create a function to calculate total marks.
def calculate_marks(marks):
    print ("Total Marks = ",sum(marks))
    pass


# 3. Create a function to calculate average marks.
def calculate_average(marks):
    print ("Average = ", sum(marks) / len(marks))
    pass


# 4. Create a function to find the highest marks.
def high(marks):
    print ("Highest Marks = ", max(marks))
    pass


# 5. Create a function to find the lowest marks.
def low(marks):
    print ("Lowest Marks = ", min(marks))


# 6. Create a function to check PASS or FAIL.
def grade (marks):
    if sum(marks) / len(marks) > 40:
        print ("PASS")

    else:
        print ("FAIL")


# 7. Display the complete student report.
display_student(name, collage, course)
calculate_marks(marks)
calculate_average(marks)
high(marks)
low(marks)
grade (marks)