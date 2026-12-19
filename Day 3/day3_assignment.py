#Your program should:
#1. Ask for the student's name.
#2. Ask for marks in three subjects.
#3. Calculate total marks.
#4. Calculate average marks.
#5. Display pass or fail.
#6. Display the grade.
#7. Check invalid marks.

name = input("Enter Student's Name:- ")
mark1 = int(input('Enter Subject 1 Marks:- '))
mark2 = int(input('Enter Subject 2 Marks:- '))
mark3 = int(input('Enter Subject 3 Marks:- '))

if (mark1 < 0 or mark1 > 100 or
    mark2 < 0 or mark2 > 100 or
    mark3 < 0 or mark3 > 100):
     print("Invalid Marks enter:")
else:
     total = mark1 + mark2 + mark3
     average = total / 3
     if average>35 and average >= 95:
        print ("Pass \n Grade A")
     elif average>35 and average >= 85:
        print ("Pass \n Grade B")
     elif average>35 and average >= 65:
        print ("Pass \n Grade C")
     elif average>35 and average >= 45:
        print ("Pass \n Grade D")
     else:
        print("Fail \n Grade F")