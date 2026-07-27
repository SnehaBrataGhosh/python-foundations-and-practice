# Function to reverse a string.
def reverse_string(s):
    # Step 1: Receive string parameter
    # 's' holds the string we want to reverse
    print("Original string:", s)

    # Step 2: Initialize empty string to store reversed value
    reversed_str = ""
    # Why: We'll build the reversed string character by character

    # Step 3: Loop through original string from end to start
    for i in range(len(s)-1, -1, -1):
        # len(s)-1 → last index of string
        # -1 → stop before index -1 (so index 0 is included)
        # -1 → decrement by 1 each iteration
        reversed_str += s[i]
        # Add each character to reversed_str
        print(f"Step {len(s)-i}: Adding '{s[i]}' → {reversed_str}")

    # Step 4: Return reversed string
    return reversed_str

# Example run
rev = reverse_string("hello")
print("Reversed string:", rev)

"""
📖 Paragraph Explanation:
1. The function loops backward through the string using indices.
2. Each character is appended to 'reversed_str'.
3. After the loop, 'reversed_str' contains the original string in reverse order.
4. Key learning: Strings are immutable, so we build a new string to reverse it.
"""
