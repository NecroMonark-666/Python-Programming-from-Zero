# Nested dictionary
# Create a dictionary containing three student records.

# Each student should have:
# - Name
# - Age
# - Course
# Print the name of each student using nested dictionary access.

students = {
    "stud1" : {
        "full name" : "Samarth",
            "Age" : 23,
            "Course" : "B.Tech in Computer Science and Engineering.",
    },

    "stud2" : {
        "full name" : "Amol",
            "Age" : 23,
            "Course" : "B.Tech in Cyber Security.",
    },

    "stud3" : {
        "full name" : "Harshit",
            "Age" : 23,
            "Course" : "B.Tech in Artificial Intelligence.",
    }
}

print ("Student 1 = ", students["stud1"] ["full name"])
print ("Student 2 = ", students["stud2"] ["full name"])
print ("Student 3 = ", students["stud3"] ["full name"])