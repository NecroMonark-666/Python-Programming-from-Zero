# Class and instance attributes

# Create a class named College.

# Class attribute:
# university = "Sandip University"


# Instance attributes:
# - Student name
# - Course
# Create two objects and display their information.

class Collage:
        university = "Sandip University"

        def ins(self):
            self.name = input ("Enter Student Name = ")
            self.course = input("Enter Course Name = ")

        def display (self):
            print ("University = ",self.university)
            print("Student name = ",self.name)
            print ("Course = ",self.course)


col1  = Collage()
col2 = Collage()

col1.ins()
col2.ins()

col1.display()
col2.display()
