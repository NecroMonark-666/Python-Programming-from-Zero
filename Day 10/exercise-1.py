# Built-in Functions

# Create:
# numbers = [45, 12, 89, 23, 67, 5]

# Display:
# 1. Total.
# 2. Maximum.
# 3. Minimum.
# 4. Length.
# 5. Sorted list.
# 6. Average.

li1 = []
num = int (input ("Enter how many elements you want to enter:- "))

i = 0

while i < num:
    element = int (input("Enter Elements for list :- "))
    li1.append(element)

    i = i + 1

print ("List =", li1)

print ("\nTotal =", int(sum(li1)))
print ("\nMiximum =", max(li1))
print ("\nMinimum =", min(li1))
print ("\nLength =", len(li1))
print ("\nSorted List =", sorted(li1))
print ("\nAverage =", sum(li1) / len(li1))
