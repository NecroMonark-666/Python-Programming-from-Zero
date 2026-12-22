# Create a file named day7_assignment.py.

# Your program should:
# 1. Create a tuple containing five available courses.
# 2. Display all available courses.
# 3. Create a set containing enrolled students.
# 4. Add two new students.
# 5. Remove one student.
# 6. Display the final enrolled students.
# 7. Display the total number of enrolled students.
# 8. Check whether "Samarth" is enrolled.

# Create a tuple containing five available courses.
courses = (
    "Python",
    "Java",
    "Artificial Intelligence",
    "Data Science",
    "Web Development"
)

# Display all available courses.
print ("available courses :- ", courses)

# Create a set containing enrolled students.
student = {
    "Samarth",
    "Amol",
    "Rushabh",
    "Akash",
    "Harshit",
}

# Add two new students.
print ("Adding 2 new Students in Set :- ")
print (student.add('Atharva'))
print (student.add('Anish'))
print (student)

# Remove one student.
print ("Removing one student:- ",student.remove('Atharva'))
print (student)

# Display the final enrolled students.
print ("Final Enrolled Students.", student)

# Display the total number of enrolled students.
print ("total number of enrolled students.", len(student))

# Check whether "Samarth" is enrolled.
print ("Checkin whether Samarth is enrolled :- ", 'Samarth' in student)