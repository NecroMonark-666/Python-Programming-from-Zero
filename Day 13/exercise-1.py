# Exercise 1 – Handle division error
# Create exercise-1.py.

# Requirements:
# - Take two numbers from the user.
# - Divide the first number by the second.
# - Handle ZeroDivisionError.
# - Display the result if successful.


# 1 Take two numbers from the user.
num1 = int (input ("Enter 1st Number - > "))
num2 = int (input ("Enter 2nd Number - > "))

try:
    res = num1 / num2
    print ("Result = ", res)

except ZeroDivisionError as e:
    print ("Number can't be Divided by 0")

finally: 
    print ("Calculation Complete")
