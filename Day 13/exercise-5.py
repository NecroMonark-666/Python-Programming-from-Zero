# Exercise 5 – try, except, else, finally
# Create exercise-5.py.

# Requirements:
# - Take two numbers.
# - Add the numbers.
# - Handle invalid input.
# - Display the result using else.
# - Display "Program Completed" using finally.

try:
    num1 = int (input ("Enter 1st Number - > "))
    num2 = int (input ("Enter 2nd Number - > "))

    if num1 == 0 or num2 == 0:
        raise Exception ("Numbers Cannot be divided by 0")

    else:
        print ("Result = ", num1 + num2)

except Exception as e:
    print ("Error, ", e)

finally:
    print ("Program Completed")
    