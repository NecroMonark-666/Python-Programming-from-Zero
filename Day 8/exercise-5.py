# Dictionary methods
# Create:
# employee = {
#     "name": "Rahul",
#     "salary": 25000,
#     "department": "IT",
#     "city": "Nashik"
# }
# Print:
# - All keys.
# - All values.
# - All key-value pairs.

employee = {
    "name": "Rahul",
    "salary": 25000,
    "department": "IT",
    "city": "Nashik"
}

# Print All keys.
print ("===================== Keys =====================")
for key in employee.keys():
    print (key)

# Print All Values.
print ("===================== Values =====================")
for value in employee.values():
    print (value)

#print All key-value pairs.
print ("===================== Key and Values =====================")
for key, value in employee.items():
    print (key, " : ", value)