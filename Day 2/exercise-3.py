# Exercise 3 – User input

# Ask the user to enter:
# - Name
# - Age
# - College
# Print a welcome message containing all three values.

name = input ("Enter Name - ")
age = int (input ("Age - "))
collage = input ("Enter Collage Name - ")

print ("Welcome,", "\nName = ", name, "Age = ", age, "Collage = ", collage, sep=",")