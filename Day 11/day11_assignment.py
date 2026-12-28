# Employee Management System using OOP

# Your program must include:
# 1. Create an Employee class.
# 2. Use a constructor to accept employee name, ID, department, and salary.
# 3. Create a method to display employee details.
# 4. Create a method to calculate annual salary.
# 5. Create a method to calculate a 10% annual bonus.
# 6. Create a method to display the final annual salary including bonus.
# 7. Create at least three employee objects.
# 8. Display the details and salary calculations for all three employees.

# Expected calculation for employee 1:
# Calculation	Amount
# Monthly salary	₹30,000
# Annual salary	₹3,60,000
# 10% bonus	₹36,000
# Final annual salary	₹3,96,000
# Use your own methods to calculate these values. Don't hardcode the results.

# Create an Employee class.
class Employee:
    # Use a constructor to accept employee name, ID, department, and salary.
    def __init__ (self):
        self.emp_name = input("Enter Employee Name = ")
        self.emp_id = int (input("Enter Employee ID= "))
        self.emp_dept = input("Enter Employee Department = ")
        self.emp_sal = int (input("Enter Employee Salary = "))

    # Create a method to display employee details.
    def display (self):
        print ("Employee Name = ", self.emp_name)
        print ("Employee ID = ", self.emp_id)
        print ("Employee Department = ", self.emp_dept)
        print ("Salary = ",self.emp_sal)

    # Create a method to calculate annual salary.
    def calculate (self):
        self.annual_salary = self.emp_sal * 12
        print ("Ammual Salary = ", self.annual_salary)

    # Create a method to calculate a 10% annual bonus.
    def bonus (self):
        self.annual_bonus = self.annual_salary * 10 / 100
        print ("Bonus = ", self.annual_bonus)

    # Create a method to display the final annual salary including bonus.
    def final_salary (self):
        self.final_salary = self.annual_salary + self.annual_bonus
        print ("Final Salary including Bonus = \n", self.final_salary)


# Create at least three employee objects.
# Display the details and salary calculations for all three employees.
emp1 = Employee()
print("========== Employee 1 ==========")
emp1.display()
emp1.calculate()
emp1.bonus()
emp1.final_salary()

emp2 = Employee()
print("========== Employee 2 ==========")
emp2.display()
emp2.calculate()
emp2.bonus()
emp2.final_salary()

emp3 = Employee()
print("========== Employee 3 ==========")
emp3.display()
emp3.calculate()
emp3.bonus()
emp3.final_salary()