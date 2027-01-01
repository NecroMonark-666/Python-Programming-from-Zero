# Create exercise-1.py.
# - Create my_intro.txt.
# - Write your name.
# - Write your college.
# - Write your course.
# - Write your career goal.
# - Display a success message.

import os
os.makedirs ("Exercise_files", exist_ok=True)
with open ("Exercise_files/my_intro.txt", "w") as file:
    file.write(
        "Name = Pawar Samarth \n"
        "Collage = Sandip University, Nashik \n" 
        "Course = AI \n" 
        "Goal = AI Engineer")

print ("Information Added Successfully in my_intro.txt")
