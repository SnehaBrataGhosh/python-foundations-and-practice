# Write a function to count vowels in a string.
def count_vowels(s):
    """
    Problem:
    Count number of vowels (a,e,i,o,u) in a string.
    """
    vowels = set("aeiouAEIOU")
    count = 0  # Initialize counter
    print(f"Start counting vowels in: {s}")

    for idx, char in enumerate(s):
        if char in vowels:
            count += 1
            print(f"  '{char}' is a vowel -> count={count}")
        else:
            print(f"  '{char}' is not a vowel -> count={count}")

    print(f"Total vowels in '{s}': {count}")
    return count

# Example
count_vowels("Hello World")

"""
Dry-run:
- 'H' -> not vowel
- 'e' -> vowel -> count=1
- 'l' -> not vowel
- 'l' -> not vowel
- 'o' -> vowel -> count=2
- ... -> Final count=3
"""
