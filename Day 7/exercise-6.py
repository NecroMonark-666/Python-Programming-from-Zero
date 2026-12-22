# Set operations
# Create:
# A = {10, 20, 30, 40, 50}B = {30, 40, 50, 60, 70}

# Find:
# 1. Union
# 2. Intersection
# 3. Difference A - B
# 4. Difference B - A
# 5. Symmetric difference

a = {10, 20, 30, 40, 50}

b = {30, 40, 50, 60, 70}

print ("Set A = ", a)
print ("Set B = ", b)
print ("Union of A and B = ", a | b)
print ("Intersection of A and B = ", a & b)
print ("Difference Between A and B", a - b)
print ("Difference Between B and A", b - a)
print ("Symmetric Difference between A and B", a ^ b)