# Multiplication table
# Ask the user to enter a number and print its multiplication table from 1 to 10.
table = int (input("Enter a Table Number :- "))
for i in range (1, 11):
    print (table," X", i," =", table * i)