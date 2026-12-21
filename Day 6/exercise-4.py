# Removing elements
# Create:
# numbers = [10, 20, 30, 40, 50]
# - Remove 30 using remove().
# - Remove the item at index 1 using pop().
# - Print the final list.
numbers = [10, 20, 30, 40, 50]
print (numbers)

# Remove 30 using remove().
rem = numbers.remove(30)
print ("30 Removed")
print (numbers)

# Remove the item at index 1 using pop().
rem1 = numbers.pop(1)
print ("Remove the item at index 1 = ", rem1)
print (numbers)

print ("============== Final List ==============")
print (numbers)