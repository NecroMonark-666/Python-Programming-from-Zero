# Remove dictionary items
# Create:
# student = {
#     "name": "Samarth",
#     "age": 23,
#     "college": "Sandip University",
#     "course": "B.Tech CSE"
# }
# - Remove age using pop().
# - Print the updated dictionary.
# - Display the remaining number of items using len().

student = {
    "name": "Samarth",
    "age": 23,
    "college": "Sandip University",
    "course": "B.Tech CSE"
}

# - Remove age using pop().
student.pop("age")
print ("Removing Age from Student Dictionary = ", student)

# Display the remaining number of items using len().
print ("Length of Dictionary = ", len(student))

# - Print the updated dictionary.
print (student)