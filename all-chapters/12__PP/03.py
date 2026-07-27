# 3️⃣ Write a program to check whether a number is a palindrome or not.

# Example:
# Input → 121
# Output → Palindrome

a = input("Enter a number: ")

if a == a[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")