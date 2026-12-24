# Create a file named day8_assignment.py.

# Requirements:
# 1. Store five subject names and their marks in a dictionary.
# 2. Display every subject and its marks.
# 3. Calculate total marks.
# 4. Calculate average marks.
# 5. Display highest marks.
# 6. Display lowest marks.
# 7. Display the number of subjects.
# 8. Display whether the student passed or failed.
# Use 40 as the passing mark for each subject.

# 1. Store five subject names and their marks in a dictionary.
marks = {
    "Object Oriented Analysis and Degin" : 85,
    "Information of Cyber Security" : 90,
    "Data Mining" : 75,
    "Artificial Intelligence" : 80,
    "Advance Database" : 95
}

# 2. Display every subject and its marks.
print (marks)

# 3. Calculate total marks.
print ("Total Marks = ", sum(marks.values()))

# 4. Calculate average marks.
print ("Average Marks = ", sum(marks.values()) / 5)

# 5. Display highest marks.
print ("Highest Marks = ", max(marks.values()))

# 6. Display lowest marks.
print ("Minimum Marks = ", min(marks.values()))

# 7. Display the number of subjects.
print ("Total Subject = ", len(marks.values()))

# 8. Display whether the student passed or failed.
if all (mark >= 40 for mark in marks.values()):
    print ("Student Passed ")
else:
    print("Student Fail: ")