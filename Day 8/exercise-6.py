# Dictionary looping
# Create a dictionary of five programming languages and their creators.

# Example:
# languages = {
#     "Python": "Guido van Rossum",
#     "Java": "James Gosling",
#     "C": "Dennis Ritchie"
# }
# Add two more languages and print all pairs using a for loop.

languages = {
    "Python": "Guido van Rossum",
    "Java": "James Gosling",
    "C": "Dennis Ritchie",
    "C++" : "Bjarne Stroustrup",
    "C#" : "Anders Hejlsberg & Microsoft team"
}

print ("Original Dictionary = ", languages)

languages ["Go (Golang)"] = "Robert Griesemer, Rob Pike, Ken Thompson"
languages ["Rust"] = "Graydon Hoare"

for language, creator in languages.items():
    print (language, " :", creator)