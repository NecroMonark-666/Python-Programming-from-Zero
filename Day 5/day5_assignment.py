# Student Profile Generator
# Your program must:
# 1. Ask for the student's full name.
# 2. Ask for college name.
# 3. Ask for course name.
# 4. Ask for a username.
# 5. Clean the username using strip() and lower().
# 6. Display all details using an f-string.
# 7. Display the number of characters in the student's full name.
student_name = input ("Enter Student Full Name :-\n ")
collage_name = input ("Enter Collage Name :-\n ")
course_name = input ("Enter Course Name :-\n ")
username = input ("Enter Username :-\n")

print ("========== STUDENT PROFILE ==========")

print (f"Student Full Name :-\n", student_name)
print (f"Collage Name :-\n", collage_name)
print (f"Course Name :-\n", course_name)
print (f"Username :-\n", username.strip().lower())
print (f"Number of Characters in the Student's Full Name :-\n", len(student_name))

print ("=====================================")