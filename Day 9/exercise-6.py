# Student Pass or Fail
# Create a function check_result(marks).

# Rules:
# - Marks 40 or above = PASS
# - Marks below 40 = FAIL
# Test with 75 and 25.

marks = int (input ("Enter Marks = "))

def check_result(marks):
    if marks >= 40:
        print ("PASS")

    else:
        print ("FAIL")


check_result(marks)
