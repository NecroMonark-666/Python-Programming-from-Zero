# Read a file

# Create exercise-2.py.
# - Open my_intro.txt.
# - Read the entire file.
# - Display its contents.

with open ("Exercise_files/my_intro.txt", "r") as file:
    info = file.read ()

print ("my_intro.txt Details = \n", info)

