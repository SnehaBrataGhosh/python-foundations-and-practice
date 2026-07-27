# 22. Write a function to count vowels in a string.
def count_vowels(s):
    vowels = "aeiouAEIOU"  # List of vowels (both lowercase + uppercase)
    count = 0              # Counter to keep track of vowels
    
    # Go through each character in the string
    for char in s:
        if char in vowels:   # If the character is a vowel
            count += 1       # Increase the counter
    
    return count

# Testing
print(count_vowels("Hello World"))  # 3

"""
Summary:
We loop through the string and count how many characters are vowels.
"""
