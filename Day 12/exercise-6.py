# Create a student dictionary containing:
# - Name
# - Age
# - College
# - Course
# - Skills
# Save the data into student.json, then read and display it.

import json

Gayatri = {
    "Name": "Gayatri Pawar",
    "Age": 25,
    "College": "IIT, Pune",
    "Course": "Artificial Intelligence",
    "Skills": "AI Engineer"
}

with open ("Files/Student.json", "w") as file:
    load = json.dump(Gayatri,file, indent=4)
    print ("Data is Stored in Student.json")

with open ("Files/Student.json", "r") as file:
    display = file.read()
    print (display)
