# Skip multiples of 3
# Print numbers from 1 to 30, but skip all multiples of 3 using continue.
for i in range (1, 31):
    if i % 3 == 0:
        continue
    print ("Numbers :- ", i)