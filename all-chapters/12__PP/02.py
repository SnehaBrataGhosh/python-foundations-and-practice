# 2️⃣ Write a Python program to count the number of vowels and consonants in a given string.

# Requirements:

# Input: a string

# Count vowels (a, e, i, o, u)

# Count consonants

# Ignore spaces and digits

a = input("Enter a sentence: ")
b = a.lower()      # convert to lowercase

A = E = I = O = U = 0
N = 0              # consonants

for ch in b:
    if ch == 'a':
        A += 1
    elif ch == 'e':
        E += 1
    elif ch == 'i':
        I += 1
    elif ch == 'o':
        O += 1
    elif ch == 'u':
        U += 1
    elif ch.isalpha():        # only count letters as consonants
        N += 1

print("A:", A)
print("E:", E)
print("I:", I)
print("O:", O)
print("U:", U)
print("Consonants:", N)
