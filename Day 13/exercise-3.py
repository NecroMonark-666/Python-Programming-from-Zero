# Exercise 3 – Multiple exceptions
# Create exercise-3.py.

# Requirements:
# - Create a list containing five numbers.
# - Ask the user to enter an index.
# - Display the number at that index.
# - Handle ValueError and IndexError separately.

li1 = []
number = int (input ("Enter How many contents you wanna add - > "))
try:
    for i in range (number):
        con = int (input ("Enter the Contents - > "))
        li1.append(con)
    print (li1)
    
except ValueError as e:
    print ("Input Errors", e)

try:
    ind = int (input ("Enter Index Value - > "))
    print (li1[ind])

except ValueError as e:
    print ("Value Error" ,e)

except IndexError as e:
    print ("Index Error", e)
