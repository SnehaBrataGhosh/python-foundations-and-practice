# 5️⃣ Write a Python program to read N numbers and display the even and odd numbers separately.

# Requirements:

# Input N

# Store in a list

# Print list of even numbers

# Print list of odd numbers

# Read N
N = int(input("Enter how many numbers: "))

# Read numbers and store in a list
a = []
for i in range(N):
    num = int(input("Enter number: "))
    a.append(num)

# Separate even and odd numbers
even = []
odd = []

for i in a:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

# Print results
print("Even numbers:", even)
print("Odd numbers:", odd)
