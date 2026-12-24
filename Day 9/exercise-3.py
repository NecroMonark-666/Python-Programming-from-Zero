# Even or Odd
# Create a function that accepts a number and returns "Even" or "Odd".

# Example:
# print(check_even_odd(10))
# print(check_even_odd(7))

number  = int (input("Enter a Number to Check whether the Number is EVEN or ODD:- "))
def check (number):
    if number % 2 == 0:
        return "EVEN"
    
    else:
        return "ODD"


print ("Number",number, "is ", check (number))