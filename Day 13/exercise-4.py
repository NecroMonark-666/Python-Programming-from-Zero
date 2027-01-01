# Exercise 4 – File handling exception
# Create exercise-4.py.

# Requirements:
# - Ask for a filename.
# - Open the file in read mode.
# - Display its contents.
# - Handle FileNotFoundError.


import os

os.makedirs("Files", exist_ok=True)

file_check = "F:/samarth/Python-Programming-from-Zero/Day 12/Files/Student.txt"

try:
    if os.path.exists(file_check):
        with open(file_check, "r") as file:
            record = file.read()
            print(record)

    else:
        raise FileNotFoundError("File doesn't exist!")

except FileNotFoundError as e:
    print("Error:", e)
