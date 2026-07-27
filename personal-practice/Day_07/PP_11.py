# Function to count vowels in a string.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0

    for ch in s:
        if ch in vowels:
            count += 1
            print(f"Found vowel '{ch}' → count={count}")

    return count

# Example run
num_vowels = count_vowels("Hello World")
print("Number of vowels:", num_vowels)

"""
📖 Paragraph Explanation:
1. Vowels = a,e,i,o,u (both cases).
2. Loop through string, check if character is a vowel.
3. Increment count for each vowel.
4. Key learning: Membership test 'in' is efficient for checking vowels.
"""
