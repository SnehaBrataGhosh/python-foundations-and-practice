# 1️⃣ Write a Python program to find the largest and smallest number in a list.

# Requirements:

# Take list input from user

# Print largest and smallest

# Do not use built-in max() or min() functions

a = [1,3,4,5,3.2,65,42,11,22,100,10,1]
aa = sorted(a)
print(aa)
print(aa[0],aa[-1])


# or
a = [1, 3, 4, 5, 3.2, 65, 42, 11, 22, 100, 10, 1]

# Assume first number is both min & max
small = a[0]
large = a[0]

# Traverse the list manually
for num in a:
    if num < small:
        small = num
    if num > large:
        large = num

print("Smallest number:", small)
print("Largest number:", large)


