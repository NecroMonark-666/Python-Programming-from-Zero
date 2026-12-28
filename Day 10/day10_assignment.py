# Create a file named day10_assignment.py.
# Your program must:
# 1. Accept the student's name.
# 2. Generate a random student ID between 1000 and 9999.
# 3. Accept marks for five subjects.
# 4. Calculate total and average using built-in functions.
# 5. Find highest and lowest marks.
# 6. Display the current date.
# 7. Display PASS or FAIL. Every subject must have at least 40 marks.

import random
import datetime

# 1. Accept the student's name.
student_name = input("Enter student name = ")

# 2. Generate a random student ID between 1000 and 9999.
id = random.randrange(1000, 9999)
print ("Student ID = ", id)

# 3. Accept marks for five subjects.
marks = []
i =0
while i < 5:
    value = int (input ("Enter 5 Subject Marks = "))
    marks.append (value)
    i = i + 1

print ("Subject Marks = \n",marks)

# 4. Calculate total and average using built-in functions.
print ("Total Marks = ", sum(marks))
print ("Average Marks = ", sum(marks) / len(marks))

# 5. Find highest and lowest marks.
print ("Highest Marks = ", max(marks))
print ("Lowest Marks = ", min(marks))

# 6. Display the current date.
print ("Current Date", datetime.date.today())

# 7. Display PASS or FAIL. Every subject must have at least 40 marks.
if all(mark > 40 for mark in marks):
    print ("Pass")

else:
    print ("Fail")
