# Create exercise-4.py.

# Use student.txt and demonstrate:
# - read()
# - readline()
# - readlines()
import os

os.makedirs("Files", exist_ok=True)

with open ("Files/Student.txt" ,"w") as file:
    contents = file.write("Name = Pawar Samarth\n"
                          "Collage = Sandip University, Nashik\n"
                          "Course = AI\n"
                          "Goal = AI EngineerGraduation = 2027\n"
                          "Career Goal = AI Engineer\n")

with open ("Files/Student.txt", "r") as file:

    read = file.read()
    print ("====== Read () ======\n", read)

with open ("./Files/Student.txt", "r") as file:
    line = file.readline()
    print ("====== Readline () ======\n",  line)

with open ("./Files/Student.txt", "r") as file:
    lines = file.readlines()
    print ("====== Readlines () ======", lines)

# & 'C:\Users\ACER\AppData\Local\Programs\Python\Python314\python.exe' 
# 'f:\samarth\Python-Programming-from-Zero\Day 12\exercise-4.py'