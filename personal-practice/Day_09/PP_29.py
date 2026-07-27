# Write a function that accepts two numbers and raises TypeError if not integers.
def add_integers(a, b):
    # Step 1: Check types
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
        # Effect: Stops function if types invalid
    # Step 2: Return sum
    return a + b

add_integers(5, "10")  # triggers TypeError

"""
📖 Paragraph Explanation:

1. isinstance() verifies the types of arguments.
2. Raise TypeError for invalid types enforces correct usage.
3. Key learning: Type checks improve function robustness and clarity.
"""
