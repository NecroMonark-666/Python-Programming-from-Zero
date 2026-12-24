# Access dictionary values
# Create:
# student = {
#     "name": "Samarth",
#     "age": 23,
#     "college": "Sandip University",
#     "course": "B.Tech CSE"
# }
# Print each value separately using its key.

student = {
    "full name" : "Pawar Samarth Vivek",
    "Age" : 23,
    "College" : "Sandip University, Nashik",
    "Course" : "B.Tech in Computer Science and Engineering",
    "Graduation-year" : 2027
}

for value in student.values():
    print (value)

print ("Student Dictionary :- ")
for key , value in student.items():
    print (key, " : ", value)

