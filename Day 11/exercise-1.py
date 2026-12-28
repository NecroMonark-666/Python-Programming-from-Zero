# class Student:
#     def add(self):
#         self.name = input ("Enter name:- ")
#         return self.name

# s = Student()

# print ("Name = ",s.add())
# ......................................................................
# Create a class

# Create a class named Car with these attributes:
# - Brand
# - Model
# - Year
# Create one object and display its details.

class Car:

    def details(self):
        self.Brand = input ("Enter Car Brand Name = ")
        self.Model = input ("Enter Car Model Name = ")
        self.Year = int (input ("Enter Model Year = "))


    def display(self):
        print ("================================= Details =================================")
        print ("\n Car Brand = ", self.Brand)
        print ("\n Car Model = ", self.Model)
        print ("\n Car Model Year = ", self.Year)


c = Car()
c.details()
c.display()
