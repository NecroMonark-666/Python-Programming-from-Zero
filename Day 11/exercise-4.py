# Methods

# Create a Calculator class with methods:
# - addition(a, b)
# - subtraction(a, b)
# - multiplication(a, b)
# - division(a, b)
class Calculator:
    a = int (input ("Enter A's Value = "))
    b = int (input ("Enter B's Value = "))

    def addition(self):
        self.add = self.a + self.b

    def subtraction(self):
        self.sub = self.a - self.b

    def multiplication(self):
        self.mul = self.a * self.b

    def division(self):
        self.div = self.a / self.b

    def result(self):
        print("Addition = ",self.add)
        print("Subtraction = ", self.sub)
        print ("Multiplication = ", self.mul)
        print ("Division = ",self.div)


cal = Calculator()
cal.addition()
cal.subtraction()
cal.multiplication()
cal.division()
cal.result()
