# Count characters
# text = "banana"
# Find:
# - Total number of characters
# - Number of occurrences of "a"
# - Position of "n"

# Total number of characters
text = input ("Enter Text:-\n")
print ("Total number of characters =\n",len(text))

# Number of occurrences of "a"
number = input ("Enter character to count Number of occurrences of text:-\n")
print ("Number of occurrences of a =\n", text.count(number))

pos = input ("Enter Character to finf Position of character:-\n")
print ("Position of ", pos," is = ",text.find(pos))