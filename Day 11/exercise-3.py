# Constructor

# Create a class named Employee.

# Use __init__() to accept:
# - Employee name
# - Employee ID
# - Salary
# Display all employee details.

class Employee:

    def __init__(self):
        self.emp_name = input("Enter Employee Name = ")
        self.emp_id = input("Enter Employee Id = ")
        self.emp_salary = int (input ("Enter Employee Salary = "))
        pass

    def display(self):
        print ("Employee Name = ", self.emp_name)
        print ("Employee ID = ", self.emp_id)
        print ("Employee Salary = ", self.emp_salary)

e = Employee()
e.display()
