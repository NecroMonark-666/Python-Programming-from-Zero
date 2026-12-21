# Student Marks Management System
# Create day6_assignment.py.

# Your program should:
# 1. Store five subject names in a list.
# 2. Store five subject marks in another list.
# 3. Display all subjects and their marks.
# 4. Calculate total marks.
# 5. Calculate average marks.
# 6. Display highest and lowest marks.
# 7. Display the number of subjects.

subjects = ['Object Oriented Analysis and Design', 
            'Information of Cyber Security', 
            'Software Project Management', 
            'Mobile Computing', 
            'Advance Database',
            'Artificial Intelligence']

marks = [45, 12, 89, 23, 5, 67]

print ("========== STUDENT MARKS REPORT ==========")
print ("Subject Marks:")

for i in range (len(marks)):
    print (subjects[i], " : ", marks[i]) 

print ("Total marks :- ", sum(marks))
print ("Average marks :- ", sum(marks) / len(marks))
print ("Highest marks :- ", sum(marks))
print ("Lowest marks :- ", sum(marks))
print ("Total nNmber of Subjects :- ", len(subjects))