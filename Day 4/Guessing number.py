secret_no = 12
guess = int(input("Guess the number :- "))

while guess != secret_no:
    print ("Guessed Wrong")

    guess = int(input("Guess Again :- "))

print ("Good")