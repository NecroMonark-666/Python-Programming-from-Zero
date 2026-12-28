# Multiple objects

# Create a Student class with:
# - Name
# - Age
# - Course
# Create three objects with different student details and display them.

class Student:

    def stud_entry(self):
        self.name = input ("Enter Student Name = ")
        self.age = int (input ("Enter Student Age = "))
        self.course = input ("Enter Student Course = ")

    def stud_details(self):
        print ("================================= Details =================================")
        print ("\n Student Name = ",self.name)
        print ("\n Student Age = ",self.age)
        print ("\n Student Cource = ",self.course)


stud1 = Student()
stud2 = Student()
stud3 = Student()

print ("=========== Student 1 ===========")
stud1.stud_entry()
stud1.stud_details()

print ("=========== Student 2 ===========")
stud2.stud_entry()
stud2.stud_details()

print ("=========== Student 3 ===========")
stud3.stud_entry()
stud3.stud_details()