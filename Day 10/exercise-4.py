# Random Student Selector

# Create a list of five student names and select one randomly.

import random
li = []
num = int (input ("Enter how many elements you want to enter:- "))

i = 0

while i < num:
    element = input("Enter Names for list :- ")
    li.append(element)

    i = i + 1

print ("List =", li)

print ("Random Student Name = ",random.choice(li))
