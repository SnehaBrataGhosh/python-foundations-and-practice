# 4️⃣ Write a Python program to generate Fibonacci series up to N terms.

# Example:
# Input: 7
# Output: 0 1 1 2 3 5 8
n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c