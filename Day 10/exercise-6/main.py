# Custom Module

# Create calculator.py and main.py.
# Implement addition, subtraction, multiplication and division. Import the calculator module into main.py.

# main,py
import calculator as cal

a = int (input ("Enter 1st value = "))
b = int (input ("Enter 2nd Value = "))

print ("Addition = ", cal.addition(a, b))
print ("Subtraction = ", cal.subtraction(a, b))
print ("Multiplication = ", cal.multiplication(a, b))
print ("Division = ", cal.division(a, b))
