# Inheritance

# Create a parent class Person with a method:
# def display_name(self):
#     print("Person Name:", self.name)

# Create a child class Student that inherits from Person.

# Use the constructor to assign the student's name and display it using the inherited method.

class Person:
    def display_name (self):
        print ("Person Name = ", self.name)

class Student (Person):
    def __init__(self):
        self.name = input ("Enter Student Name = ")
        print ("Student Name = ", self.name)


stud = Student()
stud.display_name()
