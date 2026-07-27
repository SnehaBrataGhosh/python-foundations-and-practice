# Write a function to check if a string is palindrome.
def is_string_palindrome(s):
    """
    Problem:
    A string is a palindrome if it reads the same forwards and backwards.
    Example: 'racecar' -> palindrome
    """
    s_clean = s.lower().replace(" ","")  # Normalize: lowercase & remove spaces
    print(f"Normalized string: {s_clean}")

    reversed_s = s_clean[::-1]  # Reverse string using slicing
    print(f"Reversed string: {reversed_s}")

    if s_clean == reversed_s:
        print(f"'{s}' is a palindrome ✅")
        return True
    else:
        print(f"'{s}' is not a palindrome ❌")
        return False

# Example
is_string_palindrome("Race car")

"""
Explanation:
1. Convert to lowercase and remove spaces to handle cases like "Race car".
2. Reverse the string.
3. Compare original normalized string with reversed.
4. If equal -> palindrome.
Dry-run:
- Input: 'Race car' -> normalize: 'racecar'
- Reversed: 'racecar' -> equal -> palindrome
"""
