# Project: Safe Student Registration System

# Build a student registration program using functions and exception handling.
# Requirements
# 1. Ask the user to enter student name.
# 2. Ask for student age.
# 3. Ask for student marks.
# 4. Validate the following:
#    - Name must not be empty.
#    - Age must be between 18 and 30.
#    - Marks must be between 0 and 100.
# 5. Handle invalid inputs using exceptions.
# 6. Display student details if all inputs are valid.
# 7. Use raise for invalid age and marks.
# 8. Use try, except, else, and finally.

name = input ("Enter Student Name - > ")
age = int (input ("Enter Student Age - > "))
marks = int (input ("Enter Student Marks - > "))

try:
    if name == "":
        raise Exception ("Name space is empty")
    if age < 18 and age > 30:
        raise Exception ("Age must be between 18 and 30")
    if marks < 0 and marks > 100:
        raise Exception ("Marks must be between 0 and 100")


except ValueError as e:
    print ("Value Errors = ", e)

except Exception as e:
    print ("Errors = ", e)

else:
    print ("========== Student Details ==========")
    print ("\n Student Name = ", name)
    print ("\n Student Age = ", age)
    print ("\n Student Marks = ", marks)

finally:
    print ("\n Program Completed")
