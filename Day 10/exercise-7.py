# Password Generator

# Create a function that accepts password length and generates a random password.

import random
import string

length = int (input ("Enter Password Length = "))
if length < 1:
    print("Password length must be positive.")

else:
    def generate_password (length):
        element = string.ascii_letters + string.digits +string.punctuation
        password = ""

        for i in range (length):
            password = password + random.choice(element)

        return password


print (generate_password(length))
