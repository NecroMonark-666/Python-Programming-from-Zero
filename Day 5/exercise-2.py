# String methods
# text = "python programming"
# Print:
# - Uppercase text
# - Title case text
# - Lowercase text
# - Text after replacing "python" with "Java"
# String methods

text = input("Enter the Text:- \n")

print("Uppercase :-", text.upper())
print("Title Case :-", text.title())
print("Lowercase :-", text.lower())

search = input("Enter text to replace:- \n")
replace = input("Enter replacement text:- \n")

print("Replaced Text :-", text.replace(search, replace))