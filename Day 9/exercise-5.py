# Maximum of Two Numbers
# Create a function find_max(a, b) that returns the larger number.

a = int (input ("Enter A Value :- "))
b = int (input ("Enter B Value :- "))

def find_max(a, b):
    if a > b:
        return a, "is Greater than", b

    else:
        return b, "is Greater than", a


print (find_max(a, b))