# Student grading system
# Ask the user to enter marks.
# Use these conditions:
# Marks	Grade
# 90–100 ->	A
# 75–89 ->	B
# 60–74 ->	C
# 40–59 ->	D
# Below 40 -> Fail
# Also handle invalid marks below 0 or above 100.
marks = int(input("Enter Marks :- "))
if (marks > 100 or marks < 0):
    print("invalid marks")
else:
    if marks >= 90:
        print ("Grade A")
    elif marks >= 75:
        print ("Grade B")
    elif marks >= 60:
        print ("Grade C")
    elif marks >= 40:
        print ("Grade D")
    else:
        print ("Fail")