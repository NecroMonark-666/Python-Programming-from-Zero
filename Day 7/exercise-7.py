# Remove duplicates
# Create a list:
# names = ["Samarth","Rahul","Amit","Rahul","Samarth","Vivek","Amit"]

# Convert the list into a set and print:
# - Original list
# - Unique names
# - Original count
# - Unique count

names = [
    "Samarth",
    "Rahul",
    "Amit",
    "Rahul",
    "Samarth",
    "Vivek",
    "Amit"
]

print ("Original List = ", names)

unique = set(names)
print("Unique Names :- ", unique)

print ("Original Count = ", len(names))
print ("Unique Count = ", len(unique))