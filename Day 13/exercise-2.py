# Exercise 2 – Handle invalid input
# Create exercise-2.py.

# Requirements:
# - Ask the user to enter their age.
# - Convert it into an integer.
# - Handle ValueError.
# - Display the age if valid.

age = int (input ("Enter your Age - > "))
try:
    if age <= 18:
        raise ValueError ("age must be 18 or above")
    
    print ("Eligible")

except ValueError as e:
    print ("Errors ", e)
    