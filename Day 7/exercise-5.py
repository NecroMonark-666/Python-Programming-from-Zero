# Add and remove elements
# Create:
# languages = {"Python", "Java", "C++"}

# - Add "JavaScript".
# - Add "HTML" and "CSS" using update().
# - Remove "Java".
# - Print the final set.

languages = {"Python", "Java", "C++"}

print ("Original Set = ", languages)

# Add "JavaScript".
print ("Adding Javascript in Set = ", languages.add('Javascript'))
print(languages)

# Add "HTML" and "CSS" using update().
print ("Updating the Set = ", languages.update({'HTML', 'CSS'}))
print (languages)

# Remove "Java".
print ("Removing Java from the Set = ", languages.remove('Java'))
print (languages)

# Print the final set.
print ("Final Set = ", languages)