# Exercise 6 – Use raise
# Create exercise-6.py.

# Requirements:
# - Ask for the user's age.
# - If age is below 18, raise a ValueError.
# - Handle the exception.
# - Otherwise display "Eligible for registration".

try:
    age = int (input ("Enter Age - > "))

    if age < 18:
        raise ValueError ("Not Eligible")

    print ("Eligible for registration")

except ValueError as e:
    print ("Error,", e)
    