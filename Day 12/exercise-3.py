# Append data

# Create exercise-3.py.
# - Open my_intro.txt in append mode.
# - Add your graduation year.
# - Add your career target.
# - Read and display the complete file.

with open ("Exercise_files/my_intro.txt", "a") as file:
    new = file.write("Graduation = 2027\nCareer Goal = AI Engineer")


print ("Append Successful", new)


with open ("Exercise_files/my_intro.txt", "r") as file:
    data = file.read()

print (data)
