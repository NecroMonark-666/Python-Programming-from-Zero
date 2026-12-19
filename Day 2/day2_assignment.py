# Create a file named:

# day2_assignment.py

# Your program should:
# 1. Ask the user for their name.
# 2. Ask for their age.
# 3. Ask for their college name.
# 4. Ask for their CGPA.
# 5. Ask whether they are currently a student.
# 6. Display all entered information.
# 7. Display the data type of each variable.

name = input("Enter name:- ")
age = int(input("Enter Age:- "))
collage = input ("Enter Collage Name - ")
cgpa = float (input("Enter CGPA:- "))
is_student = True

print("Name = ", name, type(name))
print("Age = ", age, type(age))
print("Collage = ", collage, type(collage))
print("CGPA = ", cgpa, type(cgpa))
print("is Currently a Student = ", is_student, type(is_student))