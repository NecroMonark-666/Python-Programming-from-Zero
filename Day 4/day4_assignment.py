# Create a file called:

# day4_assignment.py

# Your program should:
# 1. Ask the user to enter a number.
# 2. Print its multiplication table from typing import final
# 3. Calculate the sum of the first 10 multiples.
# 4. Display the final sum.
number = int (input ("Enter a Number :- "))
print("==============================")
print("    MULTIPLICATION TABLE")
print("==============================")

total = 0
for i in range (1, 11):
    result = number * i 
    print (number," X", i," =", result)

    total = total + result 
    print ("Sum of Multiplication = ", total)