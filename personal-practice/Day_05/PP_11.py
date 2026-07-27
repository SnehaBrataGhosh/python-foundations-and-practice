# Reverse a string without using slicing.
def reverse_string(s):
    """
    Problem:
    Reverse string manually without using s[::-1].
    """
    reversed_s = ""
    print(f"Start reversing '{s}'")

    for idx in range(len(s)-1, -1, -1):
        reversed_s += s[idx]
        print(f"Append s[{idx}]='{s[idx]}' -> reversed_s='{reversed_s}'")

    print(f"Reversed string: {reversed_s}")
    return reversed_s

# Example
reverse_string("hello")

"""
Dry-run:
- Append 'o' -> 'o'
- Append 'l' -> 'ol'
- Append 'l' -> 'oll'
- Append 'e' -> 'olle'
- Append 'h' -> 'olleh'
"""
