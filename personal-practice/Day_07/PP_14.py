# Function to check palindrome using recursion.
def is_palindrome(s):
    # Step 1: Base case
    if len(s) <= 1:
        print(f"Base case reached: '{s}' is palindrome")
        return True

    # Step 2: Compare first and last character
    if s[0] != s[-1]:
        print(f"Mismatch: '{s[0]}' != '{s[-1]}' → Not palindrome")
        return False

    # Step 3: Recursive call on substring
    print(f"Checking substring: {s[1:-1]}")
    return is_palindrome(s[1:-1])

# Example run
print("Is 'racecar' palindrome?", is_palindrome("racecar"))
print("Is 'hello' palindrome?", is_palindrome("hello"))

"""
📖 Paragraph Explanation:
1. Compare first and last character.
2. If match, recursively check substring without first & last char.
3. Base case: string length <=1 → palindrome.
4. Key learning: recursion reduces problem size at each step.
"""
