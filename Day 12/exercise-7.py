# Create exercise-7.py.

# Create students.csv containing at least three students with:
# - Name
# - Age
# - Course
# - Marks
# Read the CSV file and display all records.

import csv

with open ("Files/Student.csv", "w", newline= "") as file:
    record = csv.writer(file)

    record.writerow(["Name", "Age", "Course", "Marks"])
    record.writerow(["Gayatri Pawar", 25, "Frontend", 98])
    record.writerow(["Virajita Pawar", 28, "Graphic Designer"])
    record.writerow(["Ankur Chavan", 25, "MBA", 98])
    print ("three students data is added")


with open ("Files/Student.csv", "r") as file:
    read = csv.reader(file)

    print ("Records = \n")
    for i in read:
        print(i)
