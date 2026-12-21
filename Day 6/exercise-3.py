# Adding elements
# Create a list of three fruits.
# - Add one fruit using append().
# - Add another fruit at index 1 using insert().
# - Print the updated list.
fruits = ['Apple', 'Banana', 'Orange', 'Watermelon', 'Pineapple']
print (fruits)

# Add one fruit using append().
add = input("Enter New Fruit in Fruits List :- ")
print (fruits.append(add))

# Add another fruit at index 1 using insert().
new_add = input("Add another fruit at index 1 :- ")
print (fruits.insert(1, new_add))

# Print the updated list.
print (fruits)