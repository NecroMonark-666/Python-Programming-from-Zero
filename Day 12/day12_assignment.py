# 1. Add a new student.
# 2. Store student details in students.json.
# 3. Display all saved students.
# 4. Search for a student by name.
# 5. Add multiple student records without deleting previous records.
# 6. Display a message if no student records are available.
# Each student should have:
# - Student ID
# - Name
# - Age
# - College
# - Course
# - Marks

import json
import os

choice = 1
while True:
    print ("============== Student Record Management System using File Handling ==============")
    print("\n 1. Add Student.")
    print("\n 2. Display Students.")
    print("\n 3. Search Student using Name.")
    print("\n 4. Exit.")

    choice = int (input ("\n Enter Your Choice -> "))
    student = {}
    if choice == 1:

            student["student_id"] = int (input ("Enter Student ID = "))
            student["name"] = input ("Enter Student Name = ")
            student["age"] = input ("Enter Student Age = ")
            student["collage"] = input ("Enter Collage Name = ")
            student["course"] = input ("Enter Course = ")
            student["marks"] = int (input ("Enter Marks = "))

            if os.path.exists("Files/students.json"):
                with open ("Files/students.json", "r") as file:
                    students = json.load(file)
            else:
                students = []

            students.append(student)
            with open ("Files/students.json", "w") as file:
                json.dump(students, file, indent= 4)
            print ("Student Record Added Successfully.")
    
    elif choice == 2:
        with open ("Files/students.json", "r") as file:
            display = json.load(file)

            if len(display) == 0:
                print ("No Student Records")

            else:       
                print("====== Student Records ======")
                for i in display:
                    print (i)

    elif choice == 3:
        with open ("Files/students.json", "r") as file:
            students = json.load(file)
            search = input("Enter Student Name for Search - > ")
            found = False
            for i in students:
                if search == i["name"]:
                    print (search, "Records Exists in the SRMA")
                    print (i)
                    found = True

                else:
                    print ("Record Does not Exists")

    elif choice == 4:
        print ("Thank You!")
        break

    else:
        print ("Invalid Input, Try Again")  
        